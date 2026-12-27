S=/tmp/claude-0/s/864549638012/scratchpad; C=/home/user/Public/.claude/skills/cizim-canlandir/canlandir.py
g(){ python3 $C $S/sk/$1.png $S/$2 --hareket $3 --sure $4 --fps 30 --saydam $S/n/$1_$3 $5; }; export -f g; export S C
export OMP_NUM_THREADS=1
printf '%s\n' "seker sk/seker.json zipla 3" "seker sk/seker.json dans 3" "seker sk/seker.json salla 4" "seker sk/seker.json yuru 3" "adam sk/adam.json dans 2" "adam sk/adam.json zipla 2" "kiz test1/eklem.json salla 4 --kol=sol" "kiz test1/eklem.json dans 2" "adam sk/adam.json yuru 3" | xargs -P 4 -I{} bash -c 'g {}'
