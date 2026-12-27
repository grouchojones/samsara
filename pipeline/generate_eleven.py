"""Generate takes of one or more units with ElevenLabs. Same units file as generate.py; nothing is retyped here.

    python pipeline/generate_eleven.py O1 --units script/auditions/<file>.json --respell direction/respell-eleven.json \\
        --voice box-eleven --model eleven_v4 --label box-eleven-a --takes 2

Respell file: {"all": {...}, "eleven_v4": {...}, "eleven_multilingual_v2": {...}}; the model's entries win. Applied to the request only.
eleven_v4 takes [audio tags] and /IPA/; it has no style. Its page says no speed either, but the API has the field: --speed is sent only if given. multilingual v2 takes neither tags nor IPA.
Format: wav_44100 (Pro plan), else mp3_44100_192 (Creator), else mp3_44100_128. The service's own file is kept in original/;
the .wav beside the manifest is decoded from it at 44.1 kHz for the other tools.
Needs ELEVENLABS_API_KEY in .env. The voice id is in the request URL, so errors are redacted before they are shown or saved.
"""
import argparse, datetime, hashlib, json, random, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import requests
from generate import ROOT, prepare
from voices import redact, resolve, token

API = "https://api.elevenlabs.io"
MODELS = ("eleven_v4", "eleven_multilingual_v2")
FORMATS = ("wav_44100", "mp3_44100_192", "mp3_44100_128")
USD_PER_1K = 0.08  # both models, pricing page 2026-12-26
FOREIGN = re.compile(r"<[^>]*>|<\||\|>|\[\s*(?:TAKE|SFX|MUSIC)", re.I)


def api_key():
    for line in (ROOT / ".env").read_text(encoding="utf-8-sig").splitlines():
        name, _, value = line.partition("=")
        if name.strip() == "ELEVENLABS_API_KEY" and value.strip():
            return value.strip().strip("\"'")
    sys.exit("ELEVENLABS_API_KEY missing from .env")


def check(sent, model):
    """Refuse markup the model would read aloud or misread."""
    if m := FOREIGN.search(sent): sys.exit(f"refused: Fish or project markup in the request: {m[0]!r}")
    if model != "eleven_v4":
        if "[" in sent: sys.exit(f"refused: {model} may read an audio tag aloud")
        if re.search(r"/[^/\s]+/", sent): sys.exit(f"refused: {model} does not take IPA")


def prepare_paced(uid, u, table):
    """A unit may carry "paced": the text with other punctuation, tags allowed, for pace. Every word must match the script."""
    if "paced" not in u: return prepare(uid, u, table)
    words = lambda t: re.findall(r"[\w'’]+", re.sub(r"\[[^\]]*\]", " ", t))
    if words(u["paced"]) != words(u["text"]): sys.exit(f"paced {uid} changes the words")
    bare = re.sub(r"\[[^\]]*\]\s*", "", u["paced"])
    return {**prepare(uid, {**u, "text": bare, "tagged": u["paced"]}, table), "text": u["text"], "punctuation_changed": bare != u["text"]}


def request(voice, key, body, fmt):
    """One take -> (audio, headers) or (None, error). Never raises with the URL in it."""
    for wait in (3, 8, 20, None):
        try:
            r = requests.post(f"{API}/v1/text-to-speech/{resolve(voice, 'eleven')}", params={"output_format": fmt}, json=body,
                              headers={"xi-api-key": key, "User-Agent": "python-client"}, timeout=300)
        except requests.RequestException as e:
            return None, {"status": None, "body": redact(f"{type(e).__name__}: {e}")[:500]}
        if r.ok: return r.content, dict(r.headers)
        if r.status_code != 429 or wait is None: return None, {"status": r.status_code, "body": redact(r.text)[:500]}
        time.sleep(wait)


def decode(src, dst):
    subprocess.run(["ffmpeg", "-v", "error", "-n", "-i", str(src), "-ac", "1", "-ar", "44100", "-c:a", "pcm_s24le", str(dst)], check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("unit", nargs="+")
    ap.add_argument("--units", type=Path, required=True)
    ap.add_argument("--respell", type=Path)
    ap.add_argument("--voice", required=True)
    ap.add_argument("--model", required=True, choices=MODELS)
    ap.add_argument("--label", required=True)
    ap.add_argument("--takes", type=int, default=1)
    ap.add_argument("--stability", type=float, default=0.5)
    ap.add_argument("--similarity", type=float, default=0.75)
    ap.add_argument("--style", type=float, help="multilingual v2 only; default 0")
    ap.add_argument("--speed", type=float, help="0.7 to 1.2; on v4 sent only if given")
    ap.add_argument("--before", type=Path, help="text file sent as previous_text: sets the mood, is not spoken")
    ap.add_argument("--format", choices=FORMATS, help="use this format only, instead of the best the plan allows")
    a = ap.parse_args()
    settings = {"stability": a.stability, "similarity_boost": a.similarity}
    if a.model == "eleven_v4":
        if a.style is not None: ap.error("eleven_v4 has no style setting")
        if a.speed is not None: settings["speed"] = a.speed
    else:
        settings.update(style=a.style or 0.0, speed=1.0 if a.speed is None else a.speed)
    if not 0.7 <= settings.get("speed", 1) <= 1.2: ap.error("speed is 0.7 to 1.2")
    voice = token(a.voice); resolve(voice, "eleven")
    read = lambda p: json.loads((ROOT / p).read_text(encoding="utf-8"))
    digest = lambda p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest()
    units, R = read(a.units), read(a.respell) if a.respell else {}
    if missing := [u for u in a.unit if u not in units]: sys.exit(f"not in {a.units}: {missing}")
    jobs = [prepare_paced(u, units[u], {**R.get("all", {}), **R.get(a.model, {})}) for u in a.unit]
    for j in jobs: check(j["sent"], a.model)       # all checked before anything is paid for

    before = (ROOT / a.before).read_text(encoding="utf-8").strip() if a.before else None
    if before: check(before, a.model)
    key = api_key()
    out = ROOT / "takes" / f"{datetime.date.today():%Y-%m-%d}-{a.label}"
    (out / "original").mkdir(parents=True, exist_ok=False)
    man = {"run": out.name, "tool": "pipeline/generate_eleven.py", "endpoint": f"POST {API}/v1/text-to-speech/{voice}",
           "units": a.units.as_posix(), "units_sha256": digest(a.units)}
    if a.respell: man.update(respell=a.respell.as_posix(), respell_sha256=digest(a.respell))
    man.update(note="Speech is not reproducible, even with the seed.", formats_refused=[], takes=[])
    save = lambda: (out / "manifest.json").write_text(json.dumps(man, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    seed = random.randrange(2**31)
    plan = [(j, n) for j in jobs for n in range(1, a.takes + 1)]
    formats = [a.format] if a.format else list(FORMATS)

    def one(i):
        j, n = plan[i]; sent = j["sent"]
        body = {"text": sent, "model_id": a.model, "voice_settings": settings, "seed": seed + i, **({"previous_text": before} if before else {})}
        t = {"take": n, **{k: v for k, v in j.items() if k != "sent"}, "model": a.model, "voice_id": voice, "request_body": body,
             "generated_at": datetime.datetime.now(datetime.timezone.utc).isoformat()}
        while True:
            fmt = formats[0]; audio, info = request(voice, key, body, fmt)
            if audio is None and len(formats) > 1 and info["status"] in (400, 401, 402, 403, 422) and re.search("output_format|format|subscri|tier|plan", info["body"], re.I):
                man["formats_refused"].append({"format": fmt, **info}); formats.pop(0); continue
            break
        if audio is None: return {**t, "output_format": fmt, "error": info}
        h = {k.lower(): v for k, v in info.items()}; name = f"{j['unit']}-t{n:02d}"
        src = out / "original" / f"{name}.{fmt[:3]}"; src.write_bytes(audio); dst = out / f"{name}.wav"; decode(src, dst)
        t.update(output_format=fmt, request_id=h.get("request-id"), character_cost_header=h.get("character-cost"), characters=len(sent),
                 cost_usd_estimated=round(len(sent) * USD_PER_1K / 1000, 5), file=dst.name, sha256=hashlib.sha256(dst.read_bytes()).hexdigest(),
                 original=f"original/{src.name}", original_sha256=hashlib.sha256(audio).hexdigest())
        return t

    man["takes"].append(one(0)); save()            # the first take settles the format; the rest follow two at a time
    if "error" not in man["takes"][0]:
        with ThreadPoolExecutor(2) as pool:
            for t in pool.map(one, range(1, len(plan))): man["takes"].append(t); save()
    for t in man["takes"]: print(out.name, t.get("file") or f"{t['unit']} take {t['take']} FAILED {t['error']}", t["output_format"], t.get("characters"), t.get("cost_usd_estimated"))
    if any("error" in t for t in man["takes"]): sys.exit(1)


if __name__ == "__main__":
    main()
