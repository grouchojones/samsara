"""Generate takes of one or more units of a units file. The text is read from that file; nothing is retyped here.

    python pipeline/generate.py B1 B2 --units direction/box-beats.json --respell direction/respell.json --voice box --label box-audition-a --takes 3

Units file: {"B1": {"text": "...", "direction": "...", "tagged": "..."}, ...}. Only "text" is required.
    direction   sent as the leading [...]; left out, nothing is added
    tagged      the same words with inline tags; refused if it changes the words
Respell file: {"as written": "as sent", ...}. Applied to the request only, whole words, never inside a tag.
The manifest records both the text and what was sent.
"""
import argparse, datetime, hashlib, json, re, sys, urllib.error, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://api.fish.audio"
MODEL = "drama-3"  # a missing or misspelled model header silently falls back to s3-pro
USD_PER_MB = 50.0  # list price, docs 2026-12-12
PROMO_USD_PER_MB = 10.0
PROMO_ENDS = datetime.datetime(2026, 12, 15, 8, tzinfo=datetime.timezone.utc)
TAG = r"\[[^\]]*\]|</?[a-z]+>"


def asr_bytes(p):
    """The upload for Fish ASR: a 16 kHz mono WAV made in memory (the audio on disk is untouched).
    From 2026-12-04 the service answered 502 to uploads of about 4 MB and over (44.1 kHz takes past ~45 s); 16 kHz keeps a minute near 1.9 MB.
    Timestamps come back in seconds, so nothing downstream changes."""
    import io, soundfile as sf
    from scipy.signal import resample_poly
    x, sr = sf.read(p); x = x if x.ndim == 1 else x.mean(1)
    if sr != 16000: x = resample_poly(x, 16000, sr)
    b = io.BytesIO(); sf.write(b, x, 16000, subtype="PCM_16", format="WAV"); return b.getvalue()


def api_key():
    for line in (ROOT / ".env").read_text(encoding="utf-8-sig").splitlines():
        name, _, value = line.partition("=")
        if name.strip() == "FISH_API_KEY":
            return value.strip().strip("\"'")
    sys.exit("FISH_API_KEY missing from .env")


def call(method, path, key, body=None, headers=None):
    if body and "reference_id" in body:          # voice names -> ids only here, at send time (pipeline/voices.py)
        from voices import resolve
        r = body["reference_id"]; body = {**body, "reference_id": [resolve(x) for x in r] if isinstance(r, list) else resolve(r)}
    req = urllib.request.Request(
        API + path, method=method,
        data=None if body is None else json.dumps(body, ensure_ascii=False).encode("utf-8"),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json",
                 "User-Agent": "python-client", **(headers or {})})
    with urllib.request.urlopen(req, timeout=180) as r:
        return r.read()


def wallet(key):
    credit = json.loads(call("GET", "/wallet/self/api-credit", key)).get("credit")
    package = json.loads(call("GET", "/wallet/self/package", key)).get("balance")
    return {"api_credit": credit, "package_balance": package}


def respell(text, table):
    """Returns the text as sent and the respellings used. One pass, longest first, so no respelling is respelled."""
    if not table: return text, {}
    straight = lambda s: s.replace("’", "'"); T = {straight(k): v for k, v in table.items()}; used = {}
    keys = "|".join(re.escape(k).replace("'", "['’]") for k in sorted(T, key=len, reverse=True))
    def swap(m):
        k = straight(m[0]); used[k] = T[k]; return T[k]
    # not after a letter or an apostrophe: "d" is a name particle, the d of "she'd" is not
    parts = re.split(f"({TAG})", text)
    return "".join(p if i % 2 else re.sub(rf"(?<![\w'’])(?:{keys})(?!\w)", swap, p) for i, p in enumerate(parts)), used


def prepare(uid, u, table):
    """One unit -> what is recorded and what is sent."""
    text, direction = u["text"], u.get("direction", "")
    tagged = u.get("tagged", text)
    if re.sub(TAG, "", tagged).split() != text.split():
        sys.exit(f"tagged {uid} changes the text")
    body, used = respell(tagged, table)
    return {"unit": uid, "text": text, "direction": direction, "respelled": used,
            "sent": f"[{direction}] {body}" if direction else body}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("unit", nargs="+")
    ap.add_argument("--voice", required=True, help="a voice name from casting/voices.local.json (or its <fish-voice:name> token)")
    ap.add_argument("--voice-name", default=None)
    ap.add_argument("--label", required=True)
    ap.add_argument("--units", type=Path, help="JSON file of {id: {text, direction, tagged}}")
    ap.add_argument("--respell", type=Path, help="JSON file of {as written: as sent}")
    ap.add_argument("--cue", help="send this text verbatim: a sound cue, not script text; give one unit name for the file")
    ap.add_argument("--takes", type=int, default=1)
    ap.add_argument("--speed", type=float, default=1.0, help="Fish speaking rate, 0.5 to 2.0")
    a = ap.parse_args()
    if bool(a.units) == bool(a.cue):
        ap.error("give --units or --cue")
    if a.cue and (len(a.unit) > 1 or a.respell):
        ap.error("--cue takes one unit name and no --respell")
    from voices import token
    a.voice = token(a.voice)                       # recorded as <fish-voice:name>; resolved to the id in call()

    read = lambda p: json.loads((ROOT / p).read_text(encoding="utf-8"))
    digest = lambda p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest()
    if a.cue:
        jobs = [{"unit": a.unit[0], "text": "", "direction": "", "respelled": {}, "sent": a.cue}]
    else:
        units, table = read(a.units), read(a.respell) if a.respell else {}
        missing = [x for x in a.unit if x not in units]
        if missing:
            sys.exit(f"not in {a.units}: {missing}")
        jobs = [prepare(x, units[x], table) for x in a.unit]   # all checked before anything is paid for

    key = api_key()
    out = ROOT / "takes" / f"{datetime.date.today():%Y-%m-%d}-{a.label}"
    out.mkdir(parents=True, exist_ok=False)
    manifest = {"run": out.name, "tool": "pipeline/generate.py", "endpoint": f"POST {API}/v1/tts"}
    for name in ("units", "respell"):
        p = getattr(a, name)
        if p: manifest.update({name: p.as_posix(), f"{name}_sha256": digest(p)})
    manifest.update({
        "note": "The API exposes no seed: rerunning reproduces the request, not the samples.",
        "wallet_before": wallet(key), "takes": [],
    })
    path = out / "manifest.json"
    save = lambda: path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
                                   encoding="utf-8")
    for job in jobs:
        sent = job["sent"]
        body = {
            "text": sent, "reference_id": a.voice,
            "temperature": 0.7, "top_p": 0.7, "repetition_penalty": 1.2,
            "max_new_tokens": 4096,  # the default, 1024, cut slow takes off at about 47.5 s (2026-12-12)
            "chunk_length": 300, "normalize": True, "latency": "normal",
            "format": "wav", "sample_rate": 44100,
            "prosody": {"speed": a.speed, "volume": 0, "normalize_loudness": False},
        }
        for n in range(1, a.takes + 1):
            now = datetime.datetime.now(datetime.timezone.utc)
            rate = PROMO_USD_PER_MB if now < PROMO_ENDS else USD_PER_MB
            take = {
                "take": n, **{k: v for k, v in job.items() if k != "sent"},
                "model": MODEL, "voice_id": a.voice, "voice_name": a.voice_name,
                "request_headers": {"model": MODEL}, "request_body": body,
                "generated_at": now.isoformat(),
            }
            manifest["takes"].append(take)
            try:
                audio = call("POST", "/v1/tts", key, body, {"model": MODEL})
            except urllib.error.HTTPError as e:
                take["error"] = {"status": e.code, "body": e.read().decode("utf-8", "replace")[:500]}
                save()
                sys.exit(f"{job['unit']} take {n} failed: {take['error']}")
            name = f"{job['unit']}-t{n:02d}.wav"
            (out / name).write_bytes(audio)
            size = len(sent.encode("utf-8"))
            take.update(file=name, sha256=hashlib.sha256(audio).hexdigest(), input_bytes=size,
                        cost_usd_estimated=round(size * rate / 1e6, 6), usd_per_million_bytes=rate)
            save()
            print(out / name)
    manifest["wallet_after"] = wallet(key)
    save()


if __name__ == "__main__":
    main()
