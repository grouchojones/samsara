"""Pace and pauses of a passage, measured against its text; and copies with the rests set to approved lengths. Never time-stretches.
    python pipeline/pace.py takes/<run>/O1-t01.wav [...] --units <file> --unit O1
    ... --rests "1.39 0.87 ..." --label box-x-rests      one length per boundary (sentence end or semicolon), in order; "-" leaves one alone
Needs asr.json beside each take (transcribe.py): its word times find the pauses, and the audio itself sets their edges.
Prints words that differ from the text, words a second with rests and without, each boundary's rest, and pauses the text does not mark.
"""
import argparse, datetime, difflib, hashlib, json, re, sys
from pathlib import Path
import numpy as np, soundfile as sf
ROOT = Path(__file__).resolve().parent.parent; HOP = .01
norm = lambda s: re.sub(r"[^\w']", "", s.lower().replace("’", "'"))


def silences(x, sr):
    """Quiet stretches of 0.12 s and over: 30 dB under the loud parts, the threshold measure.py uses."""
    n = round(sr * HOP); e = 20 * np.log10(np.sqrt((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(1)) + 1e-7)
    e = 20 * np.log10(np.convolve(10 ** (e / 20), np.ones(2) / 2, "same") + 1e-9)
    s = np.flatnonzero(e > np.percentile(e, 95) - 30)
    return s[0] * HOP, (s[-1] + 1) * HOP, [((u + 1) * HOP, v * HOP) for u, v in zip(s, s[1:]) if (v - u - 1) * HOP >= .12]


def analyse(p, text):
    x, sr = sf.read(p); x = x if x.ndim == 1 else x.mean(1)
    asr = json.loads((p.parent / "asr.json").read_text(encoding="utf-8"))["results"][p.name]
    seg = [w for w in asr["segments"] if norm(w["text"])]; heard = [norm(w["text"]) for w in seg]
    words, ends = [], {}
    for tok in re.sub(r"[—–]", ", ", text).split():
        if not norm(tok): continue
        words.append(norm(tok))
        if tok[-1] in ".;,!?": ends[len(words) - 1] = tok[-1]
    m = difflib.SequenceMatcher(None, words, heard, autojunk=False); at, diff = {}, []
    for op, a, b, c, d in m.get_opcodes():
        if op == "equal": at.update({a + i: c + i for i in range(b - a)})
        else:
            diff.append((" ".join(words[a:b]), " ".join(heard[c:d])))
            if b > a and d > c: at[a], at[b - 1] = at.get(a, c), d - 1
    on, off, sil = silences(x, sr); rests, used = [], set()
    for i, mark in sorted(ends.items()):
        if i == len(words) - 1: break
        if i not in at: rests.append((mark, words[i], None)); continue
        lo = seg[at[i]]["end"] - .35; hi = seg[min(at[i] + 1, len(seg) - 1)]["start"] + .35
        near = [s for s in sil if s[1] > lo and s[0] < hi and s not in used]
        best = max(near, key=lambda s: s[1] - s[0], default=None)
        if best: used.add(best)
        elif mark != ",":                                # no pause at all: the quietest 40 ms between the two words
            i0, i1 = round((lo + .25) * sr), round((hi - .25) * sr); k = round(.04 * sr); c = np.concatenate([[0], np.cumsum(x[i0:max(i1, i0 + 2 * k)] ** 2)])
            j = i0 + int(np.argmin(c[k:] - c[:-k])); best = (j / sr, (j + k) / sr)
        rests.append((mark, words[i], best))
    quiet = sum(b - a for a, b in sil if b - a > .16)
    extra = [(round(float(a), 2), round(float(b - a), 2)) for a, b in sil if (a, b) not in used and b - a >= .3]
    return {"x": x, "sr": sr, "words": len(words), "diff": diff, "with_rests": len(words) / (off - on), "without": len(words) / (off - on - quiet),
            "span_s": off - on, "rests": rests, "unmarked": extra, "tags_heard": re.findall(r"\[[^\]]*\]", asr["text"])}


def set_rests(r, want):
    """Shorten from the quietest stretch of the pause, or fill it with the take's own quietest 0.25 s. 10 ms joins; the voice is untouched."""
    x, sr = r["x"], r["sr"]; f = round(.01 * sr); up = np.linspace(0, 1, f); log = []; marks = [t for t in r["rests"] if t[0] != ","]
    if len(marks) != len(want): sys.exit(f"{len(want)} rests given, {len(marks)} boundaries in the text")
    k = round(.25 * sr); c = np.concatenate([[0], np.cumsum(x[round(.2 * sr):-round(.3 * sr)] ** 2)]); i = round(.2 * sr) + int(np.argmin(c[k:] - c[:-k])); tone = x[i:i + k]   # the take's own room tone
    join = lambda a, b: np.concatenate([a[:-f], a[-f:] * up[::-1] + b[:f] * up, b[f:]])
    for (mark, word, span), w in reversed(list(zip(marks, want))):
        if span is None or w is None: log.append({"after": word, "was_s": None if span is None else round(span[1] - span[0], 2), "set_s": None}); continue
        a, b = (round(t * sr) for t in span); d = round(w * sr) - (b - a); lvl = np.concatenate([[0], np.cumsum(x[a:b] ** 2)])
        if d < -2 * f:
            k = -d; i = a + int(np.argmin(lvl[k:] - lvl[:-k])) if k < b - a else a
            x = join(x[:i + f], x[i + k:])
        elif d > 2 * f:
            k = min(b - a, round(.04 * sr)); i = a + int(np.argmin(lvl[k:] - lvl[:-k])); fill = tone; flip = True
            while len(fill) < d + 2 * f: fill = join(fill, tone[::-1] if flip else tone); flip = not flip
            c = i + k // 2; x = join(join(x[:c], fill[:d + 2 * f]), x[c:])
        log.append({"after": word, "at_s": round(span[0], 2), "was_s": round((b - a) / sr, 2), "set_s": w})
    return x, log[::-1]


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("files", nargs="+", type=Path); ap.add_argument("--units", type=Path, required=True); ap.add_argument("--unit", required=True)
    ap.add_argument("--rests"); ap.add_argument("--label"); a = ap.parse_args()
    text = json.loads(a.units.read_text(encoding="utf-8"))[a.unit]["text"]; man = []
    if a.rests:
        if not a.label: ap.error("--rests needs --label")
        want = [None if v == "-" else float(v) for v in a.rests.split()]
        out = ROOT / "takes" / f"{datetime.date.today():%Y-%m-%d}-{a.label}"; out.mkdir(parents=True, exist_ok=False)
    for p in a.files:
        r = analyse(p, text)
        print(f"{p.parent.name}/{p.name}: {r['words']} words, {r['span_s']:.1f} s, {r['with_rests']:.2f} w/s with rests, {r['without']:.2f} without")
        print("   differs:", r["diff"] or "nothing", "| tags heard:", r["tags_heard"] or "none", "| unmarked pauses (at, length):", r["unmarked"] or "none")
        print("   rests:", " ".join(f"{w}{m}{'?' if s is None else format(s[1] - s[0], '.2f')}" for m, w, s in r["rests"]))
        if a.rests:
            y, log = set_rests(r, want); q = out / f"{p.parent.name[11:]}-{p.name}"; sf.write(q, y, r["sr"], subtype="PCM_24")
            man.append({"file": q.name, "source": p.as_posix(), "source_sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "rests": log, "length_s": round(len(y) / r["sr"], 2)})
    if a.rests: (out / "manifest.json").write_text(json.dumps({"run": out.name, "tool": "pipeline/pace.py", "edits": man}, indent=2) + "\n", encoding="utf-8")
