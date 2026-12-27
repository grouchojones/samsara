"""Save the reference clip behind a chosen generate_ref.py take as a private Fish voice, so the take's recipe can be used by name.
Only for synthetic clips that generate_ref.py accepted. The id goes to casting/voices.local.json (gitignored) and is not printed.
    python pipeline/save_ref.py takes/<ref run> W3-t03.wav --title psych-a --role "Psych" --record casting/psych-a.json
"""
import argparse, datetime, hashlib, json, sys
from pathlib import Path
import requests
from generate import API, ROOT, api_key
from voices import LOCAL, TOK, ids, remember
ap = argparse.ArgumentParser(); ap.add_argument("run", type=Path); ap.add_argument("take")
for k in ("title", "role"): ap.add_argument("--" + k, required=True)
ap.add_argument("--record", type=Path, required=True); a = ap.parse_args()
if a.record.exists() or a.title in ids(): sys.exit("that record or voice name exists already")
if not TOK.fullmatch(f"<fish-voice:{a.title}>"): sys.exit("title: letters, digits, - and _ only")
man = json.loads((a.run / "manifest.json").read_text(encoding="utf-8")); t = next(x for x in man["takes"] if x.get("file") == a.take)
if man["tool"] != "pipeline/generate_ref.py" or len(man["references"]) != 1: sys.exit("expected a generate_ref.py run with one reference clip")
ref = man["references"][0]; audio = (ROOT / ref["file"]).read_bytes()
if hashlib.sha256(audio).hexdigest() != ref["sha256"]: sys.exit("the clip does not match the manifest")
data = [("type", "tts"), ("title", a.title), ("train_mode", "fast"), ("visibility", "private"), ("enhance_audio_quality", "false"), ("texts", ref["text"])]
r = requests.post(f"{API}/model", data=data, files={"voices": ("w.wav", audio, "audio/wav")}, timeout=180, headers={"Authorization": f"Bearer {api_key()}", "User-Agent": "python-client"})
if r.status_code != 201: sys.exit(f"{r.status_code} {r.text[:400]}")
m = r.json(); remember(a.title, m["_id"])   # first, so the id survives anything that fails below
rec = {"role": a.role, "status": "director's choice, on trial", "voice": {"id": f"<fish-voice:{a.title}>", "state": m["state"], "visibility": m["visibility"], "clip": ref["file"], "clip_sha256": ref["sha256"], "created_at": datetime.datetime.now(datetime.timezone.utc).isoformat()},
       "chosen_take": {"file": f"takes/{man['run']}/{a.take}", "sha256": t["sha256"]}, "recipe": {"model": t["model"], "direction": t["direction"], "speed": t["request_body"]["prosody"]["speed"]}}
a.record.write_text(json.dumps(rec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"); print(json.dumps(rec, indent=1))
