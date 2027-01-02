"""The running subtitles of a chapter in progress: the script's words, timed from the latest mix. Run again after each lock; it replaces the file.
    python pipeline/running_srt.py script/episodes/ch3-script-v1.md takes/<mix run> script/work/ch3-running.srt
The run needs its asr.json (pipeline/transcribe.py) and one wav. Cast lines carry the speaker's name; Box has none, as in the published files."""
import difflib, json, re, sys
from pathlib import Path
sp, run, dst = map(Path, sys.argv[1:4]); LONG = 84
norm = lambda w: re.sub(r"[^a-z0-9.]", "", w.lower()).strip(".")
def split(s):   # a long sentence breaks at the comma nearest its middle, else at a space
    if len(s) <= LONG: return [s]
    k = min([m.end() for m in re.finditer(r"[,;:—] ", s)] or [m.end() for m in re.finditer(" ", s)], key=lambda p: abs(p - len(s) / 2)); return split(s[:k].strip()) + split(s[k:].strip())
who, cues = None, []
for l in sp.read_text(encoding="utf-8").split("## Notes on the audio edition")[0].split("---", 1)[1].splitlines():
    l = l.strip(); m = re.fullmatch(r"\*\*([A-Z0-9 ]+)\*\*", l)
    if m: who = m[1]
    elif l and not re.match(r"[\[*#]|---", l):
        cues += [("" if who == "BOX" else who + ": ", c) for s in re.split(r"(?<=[.?!…]) ", l) for c in split(s)]
res = json.load(open(run / "asr.json", encoding="utf-8"))["results"]; assert len(res) == 1, "the run should hold one mix"
seg = [(norm(s["text"]), s["start"], s["end"]) for s in next(iter(res.values()))["segments"] if norm(s["text"])]
W = [(norm(w), i) for i, (_, c) in enumerate(cues) for w in c.replace("-", " ").split() if norm(w)]; at, diff = {}, []
for op, a, b, c, d in difflib.SequenceMatcher(None, [w for w, _ in W], [s[0] for s in seg], autojunk=False).get_opcodes():
    if op != "equal": diff.append((" ".join(w for w, _ in W[a:b]), "heard", " ".join(s[0] for s in seg[c:d])))
    for k in range(a, b):
        if d > c: lo = c + (k - a) * (d - c) // (b - a); at[k] = (seg[lo][1], seg[max(lo, min(d - 1, c + (k - a + 1) * (d - c) // (b - a) - 1))][2])
span = []
for i, (_, c) in enumerate(cues):
    k = [at[j] for j, (_, q) in enumerate(W) if q == i and j in at]; assert k, f"not found in the audio: {c}"; span.append([k[0][0], k[-1][1]])
for i, (a, b) in enumerate(span): span[i][1] = min(max(b + .25, a + 1.2), span[i + 1][0] - .04 if i + 1 < len(span) else 1e9)
assert all(a < b for a, b in span)
def wrap(c):
    if len(c) <= 42: return c
    k = min((m.start() for m in re.finditer(" ", c)), key=lambda p: abs(p - len(c) / 2) - (4 if c[p - 1] in ",." else 0)); return c[:k] + "\n" + c[k + 1:]
f = lambda t: (lambda m: f"{m//3600000:02d}:{m//60000%60:02d}:{m//1000%60:02d},{m%1000:03d}")(round(t * 1000))
dst.write_text("\n".join(f"{i}\n{f(a)} --> {f(b)}\n{wrap(w + c)}\n" for i, ((a, b), (w, c)) in enumerate(zip(span, cues), 1)), encoding="utf-8", newline="\n")
print(len(cues), "captions to", f(span[-1][1]), "| differs from what was heard:", *diff, sep="\n  ")
