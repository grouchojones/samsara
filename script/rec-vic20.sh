cd /c/Dev/samsara
g(){ L=$1; shift; python pipeline/generate.py "$@" --units script/auditions/prelude-vic20.json --respell script/auditions/respell-new-box.json --voice box-vic20 --label vic20-prelude-$L --takes 5 --speed 1.0; }
g story TI S2P3 S2P4 P7 P8 P9 & g enda T1 T2 T3 T5 T7 & g endb T4 T6 C & wait
T=takes/$(date +%F)-vic20-prelude
for r in story enda endb; do python pipeline/transcribe.py $T-$r; done
