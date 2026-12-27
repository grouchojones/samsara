"""Voice ids are kept out of the repo. Tracked files name a voice as <fish-voice:NAME> or <eleven-voice:NAME>; the real ids
live in casting/voices.local.json (gitignored: {"box": "<id>", ...}). The API call resolves names at send time, so manifests
record the name, never the id. The service is read from the id's shape: Fish ids are 32 hex digits, ElevenLabs ids are not.

    resolve("<fish-voice:box>") / resolve("box") -> the id      token(id or name) -> "<fish-voice:box>"
    resolve("box-eleven", "eleven") -> the id. Each service refuses the other's voices; Fish is the default.
"""
import json, re
from pathlib import Path

LOCAL = Path(__file__).resolve().parent.parent / "casting" / "voices.local.json"
TOK = re.compile(r"<fish-voice:([A-Za-z0-9_-]+)>")
ANY = re.compile(r"<(fish|eleven)-voice:([A-Za-z0-9_-]+)>")


def ids():
    return json.loads(LOCAL.read_text(encoding="utf-8")) if LOCAL.exists() else {}


def service(voice_id):
    if re.fullmatch(r"[0-9a-f]{32}", voice_id): return "fish"
    if re.fullmatch(r"[A-Za-z0-9]{20}", voice_id): return "eleven"


def resolve(v, want="fish"):
    m = ANY.fullmatch(v.strip()) if isinstance(v, str) else None
    name = m[2] if m else v
    I = ids(); vid = I.get(name)
    if vid is None and (m or want != "fish"): raise SystemExit(f"voice {redact(v)} is not in {LOCAL.name}: add its id there")
    got = service(vid or v) if isinstance(vid or v, str) else None
    if (got and got != want) or (m and m[1] != want) or (want != "fish" and got != want):
        raise SystemExit(f"{token(name)} is not a voice for the {want} service")
    return vid or v


def remember(name, voice_id):
    """Add a new voice to voices.local.json. Refuses to replace a name."""
    I = ids()
    if name in I: raise SystemExit(f"voice {name} is already in {LOCAL.name}")
    LOCAL.write_text(json.dumps({**I, name: voice_id}, indent=2) + "\n", encoding="utf-8")


def token(v):
    I = ids(); rev = {i: n for n, i in I.items()}
    name = rev.get(v, v)
    return f"<{service(I[name]) or 'fish'}-voice:{name}>" if name in I else v


def redact(text):
    for i, n in {i: n for n, i in ids().items()}.items(): text = text.replace(i, token(n))
    return text
