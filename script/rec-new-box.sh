cd /c/Dev/samsara
RT="In the shadows of Jura on Fluxor, in the Orion Molecular Cloud, the girl unpacked her machines. It was a brisk day. Clouds chased each other over a milky horizon. A stiff wind was blowing down from the Freezer. Her machines were called strandbeests, meaning beach creatures, although she called them her Walkers. Their legs rose and fell like spindles and bobbins in sewing machines."
g(){ L=$1; shift; python pipeline/generate_ref.py "$@" --units script/auditions/prelude-new-box.json --respell script/auditions/respell-new-box.json --ref takes/2026-12-27-box-eleven-refs/plain.wav --ref-text "$RT" --label new-box-prelude-$L --takes 5 --speed 1.0; }
g story TI S2P1 S2P3 S2P4 P7 P8 P9 & g end T1 T2 T3 T4 T5 T6 T7 C CX & wait
T=takes/$(date +%F)-new-box-prelude
python pipeline/transcribe.py $T-story; python pipeline/transcribe.py $T-end
