"""Design candidate voices. Each brief is one request per setting, with a fixed seed; the audio is a preview, nothing is saved as a voice.
    python pipeline/design.py casting/box-briefs.json --label box-design-a
Briefs file: {"line": preview text, "briefs": [{"name", "seed", "instruction"}, ...]}
Optional, at the top level or in one brief (the brief wins): "n" (1 to 4 candidates a request), "guidance_scale", "instruct_guidance_scale", "language".
Optional "settings": [{"name": "p", "guidance_scale": 2, ...}, ...] runs every brief once per setting; a setting wins over the brief.
Candidates are named <brief>[-<setting>][-<number>]; the number appears when n is over 1. Fish bills the request, not the candidate,
so the cost is in the manifest's "requests"; each candidate names its request and repeats the body sent.
"""
import argparse, base64, datetime, hashlib, json, sys, urllib.error
from pathlib import Path
from generate import ROOT, API, api_key, call
KNOBS = ("n", "guidance_scale", "instruct_guidance_scale", "language"); USD_PER_REQUEST = 0.01  # docs 2026-12-25: per successful request, whatever n is
ap = argparse.ArgumentParser(); ap.add_argument("briefs", type=Path); ap.add_argument("--label", required=True); a = ap.parse_args()
spec = json.loads(a.briefs.read_text(encoding="utf-8"))
jobs = []
for b in spec["briefs"]:
    for s in spec.get("settings", [{}]):
        body = {"instruction": b["instruction"], "reference_text": spec["line"], "language": "en", "n": 1, "seed": b["seed"]}
        body.update({k: d[k] for d in (spec, b, s) for k in KNOBS if k in d})
        jobs.append(("-".join(x for x in (b["name"], s.get("name")) if x), body))
if len({n for n, _ in jobs}) < len(jobs): sys.exit("brief and setting names must be unique")
if len(spec["line"]) > 150: sys.exit("the preview line is over Fish's 150 characters")
key = api_key()
out = ROOT / "takes" / f"{datetime.date.today():%Y-%m-%d}-{a.label}"; out.mkdir(parents=True, exist_ok=False)
man = {"run": out.name, "tool": "pipeline/design.py", "briefs": a.briefs.as_posix(), "briefs_sha256": hashlib.sha256(a.briefs.read_bytes()).hexdigest(), "endpoint": f"POST {API}/v1/voice-design", "model": "voice-design-1",
       "line": spec["line"], "settings": spec.get("settings", []), "cost_usd": 0, "requests": [], "candidates": []}
save = lambda: (out / "manifest.json").write_text(json.dumps(man, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")  # after every request, so a crash loses no record
for name, body in jobs:
    req = {"name": name, "request": body, "sent_at": datetime.datetime.now(datetime.timezone.utc).isoformat()}; man["requests"].append(req)
    try:
        r = json.loads(call("POST", "/v1/voice-design", key, body, {"model": "voice-design-1"}))
    except urllib.error.HTTPError as e:
        req.update(error=[e.code, e.read().decode("utf-8", "replace")[:400]], cost_usd=0); save(); print(name, req["error"]); continue
    req.update(returned=len(r["candidates"]), cost_usd=USD_PER_REQUEST); man["cost_usd"] = round(man["cost_usd"] + USD_PER_REQUEST, 4)
    for i, c in enumerate(r["candidates"], 1):
        audio = base64.b64decode(c.pop("audio_base64")); cn = f"{name}-{i}" if body["n"] > 1 else name
        ext = "mp3" if audio[:3] == b"ID3" or audio[:2] == b"\xff\xfb" else "wav"
        (out / f"{cn}.{ext}").write_bytes(audio)
        man["candidates"].append({"name": cn, "file": f"{cn}.{ext}", "sha256": hashlib.sha256(audio).hexdigest(), "from_request": name, "request": body, "response_fields": c})
        print(cn, ext, len(audio), c.get("duration_ms"), "|", (c.get("instruct") or "").replace("\n", " / "))
    save()
print(f"{len(man['candidates'])} candidates, {len(man['requests'])} requests, ${man['cost_usd']:.2f}")
