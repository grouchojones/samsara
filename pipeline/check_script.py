"""Check that a script in script/episodes says exactly what its published subtitles say: same words, same order, same speaker.
    python pipeline/check_script.py script/episodes/ch1-script-v4.md takes/<run>/<name>.srt"""
import difflib, re, sys
from pathlib import Path
norm = lambda s: [w for w in (re.sub(r"[^a-z0-9.å]", "", x.lower()).strip(".") for x in s.replace("-", " ").split()) if w]
def script(p):
    who, out = None, []
    for l in Path(p).read_text(encoding="utf-8").split("## Notes on the audio edition")[0].split("---", 1)[1].splitlines():
        l = l.strip(); m = re.fullmatch(r"\*\*([A-Z ]+)\*\*", l)
        if m: who = m[1]
        elif l and not re.match(r"[\[*#]|---", l): out += [(w, who) for w in norm(l)]
    return out
def srt(p):
    out = []
    for c in re.split(r"\n\s*\n", Path(p).read_text(encoding="utf-8").replace("\r", "").strip()):
        t = " ".join(c.split("\n")[2:]); m = re.match(r"([A-Z]+): ", t)
        out += [(w, m[1] if m else "BOX") for w in norm(t[m.end():] if m else t)]
    return out
a, b = script(sys.argv[1]), srt(sys.argv[2]); bad = [(a[i:j], b[k:l]) for t, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if t != "equal"]
print(f"{len(a)} words in the script, {len(b)} in the subtitles, {len(bad)} differences"); [print("  script:", x, " subtitles:", y) for x, y in bad]
sys.exit(bool(bad))
