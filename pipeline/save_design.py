"""Save one designed candidate as a private Fish voice. The id goes to casting/voices.local.json (gitignored) under
the title; the casting file, which is tracked, gets only <fish-voice:title>. Neither the id nor the wallet is printed.
    python pipeline/save_design.py takes/<design run> <candidate> --title box --role "Ophelia Box" --record casting/box.json
"""
import argparse, datetime, hashlib, json, sys
from pathlib import Path
import requests
from generate import API, api_key
from voices import LOCAL, TOK, ids, remember
ap = argparse.ArgumentParser(); ap.add_argument("run", type=Path); ap.add_argument("name")
ap.add_argument("--title", required=True); ap.add_argument("--role", required=True); ap.add_argument("--record", type=Path, required=True); ap.add_argument("--status", default="director's choice"); a = ap.parse_args()
if a.record.exists(): sys.exit(f"{a.record} exists")
if not TOK.fullmatch(f"<fish-voice:{a.title}>"): sys.exit("title: letters, digits, - and _ only")
if a.title in ids(): sys.exit(f"voice {a.title} is already in {LOCAL.name}")
man = json.loads((a.run / "manifest.json").read_text(encoding="utf-8"))
c = next(x for x in man["candidates"] if x["name"] == a.name)
audio = (a.run / c["file"]).read_bytes()
if hashlib.sha256(audio).hexdigest() != c["sha256"]: sys.exit("audio does not match manifest")
key = api_key()
data = [("type", "tts"), ("title", a.title), ("train_mode", "fast"), ("visibility", "private"), ("enhance_audio_quality", "false"),
        ("texts", man["line"]), ("voice_design_signatures", c["response_fields"]["signature"])]
r = requests.post(f"{API}/model", data=data, files={"voices": ("w.wav", audio, "audio/wav")}, timeout=180,
                  headers={"Authorization": f"Bearer {key}", "User-Agent": "python-client"})
if r.status_code != 201: sys.exit(f"{r.status_code} {r.text[:400]}")
m = r.json(); remember(a.title, m["_id"])   # first, so the id survives anything that fails below
rec = {"role": a.role, "status": a.status, "design": {"run": man["run"], "candidate": a.name, "seed": c["request"]["seed"], "audio_sha256": c["sha256"]},
       "voice": {"id": f"<fish-voice:{a.title}>", "title": m["title"], "state": m["state"], "visibility": m["visibility"], "request": [d for d in data if d[0] != "voice_design_signatures"] + [("voice_design_signatures", "see design manifest")],
                 "created_at": datetime.datetime.now(datetime.timezone.utc).isoformat()}}
a.record.write_text(json.dumps(rec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(json.dumps(rec["voice"], indent=2))
