"""Word-check takes with Fish ASR; writes asr.json beside each manifest.
    python pipeline/transcribe.py takes/<run> [...]
"""
import json, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import requests
from generate import API, api_key, asr_bytes
key = api_key()
for d in map(Path, sys.argv[1:]):
    out = {"endpoint": f"POST {API}/v1/asr", "model": "transcribe-1-pro",
           "params": {"language": "en", "ignore_timestamps": "false", "diarize": "false"}, "results": {}}
    def check(p):
        r = requests.post(f"{API}/v1/asr", data=out["params"], timeout=180,
                          headers={"Authorization": f"Bearer {key}", "model": out["model"],
                                   "User-Agent": "python-client"},
                          files={"audio": (p.name, asr_bytes(p), "audio/wav")})
        if r.status_code != 200:
            sys.exit(f"{p.name}: {r.status_code} {r.text[:300]}")
        return p.name, r.json()
    with ThreadPoolExecutor(3) as pool:  # three at once: seven gave 429s
        for name, j in pool.map(check, sorted(x for x in d.glob("*.wav") if not x.name.startswith("stem-"))):  # stems cost money and tell us nothing
            out["results"][name] = j
            print(name, j["text"])
    (d / "asr.json").write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
