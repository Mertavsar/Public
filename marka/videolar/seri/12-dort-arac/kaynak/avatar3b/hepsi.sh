S=/tmp/claude-0/s/864549638012/scratchpad; A=/home/user/Public/marka/videolar/seri; cd $S/bas
p=();for i in 0 1 2 3; do OPENBLAS_NUM_THREADS=1 v/bin/python birles.py $A/12-dort-arac/zaman.json $A/12-dort-arac/agiz.json 1195 $((i*299)) $((i==3?1195:(i+1)*299)) $S/ses5/a$i.mkv & p+=($!); done; for x in "${p[@]}";do wait $x||echo HATA;done; echo AVATAR
cd $A; p=();for i in 0 1 2 3; do GECICI=$S node ortak/render.js 12-dort-arac video $S/ses5/$i.mp4 $i 4 & p+=($!); done; for x in "${p[@]}";do wait $x||echo HATA;done; echo BITTI
