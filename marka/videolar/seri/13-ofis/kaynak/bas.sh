S=/tmp/claude-0/s/864549638012/scratchpad; cd /home/user/Public/marka/videolar/seri; I=$S/ses6; V=${1:--}
GECICI=$S node ortak/render.js 13-ofis ses $I/ses.json
for i in 0 1 2 3; do GECICI=$S node ortak/render.js 13-ofis video $I/$i.mp4 $i 4 & done; wait
python3 ortak/miks.py $I/ses.json $S/mz_Funkorama.mp3 $I/m.wav $V 0
printf "file '%s'\n" $I/{0,1,2,3}.mp4 > $I/l.txt
ffmpeg -v error -y -f concat -safe 0 -i $I/l.txt -i $I/m.wav -map 0:v -map 1:a -c:v libx264 -preset fast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart $S/ofis-taslak.mp4; echo BITTI
