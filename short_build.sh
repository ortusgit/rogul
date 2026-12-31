# pemakaian: bash .short_build.sh <folder> <NAMA> "<h1>" [MUSIC]
set -e
D=$1; NAME=$2; H1=$3; MUS=${4:-musik-cinta.mp3}; H1HTML=${H1HTML:-$H1}  # H1HTML="Baris 1<br>Baris 2" opsional
cd /home/claude/rogul/$D
python3 ../kit/anim_page.py short.html "$H1" --short --src=scenes-short.html "--head=<div id=\"top\"><div class=\"brand\">KAMASASTRA</div><h1>$H1HTML</h1></div>"
cd /home/claude/rogul && rm -rf rec/$NAME rec/$NAME.json && python3 render.py $D/short.html 1080 1930 "#x{}" $NAME
N=$(ls $D/audio/short-*.mp3 | wc -l)
python3 -c "import subprocess,json;ds=[float(subprocess.check_output(['python3','calib_mk.py','$NAME',str(i)]).decode()) for i in range(1,$N)];json.dump([ds[0]]+ds,open('$D/deltas.json','w'));print(round(sum(ds)/len(ds),3))" > /tmp/claude-0/avg_$NAME
AVG=$(cat /tmp/claude-0/avg_$NAME); echo avg $AVG
cd $D && ln -sfn ../rec rec && LEAD=0.05 DELTAS=deltas.json CROP=crop=1080:1920:0:10 python3 ../mux.py $NAME short vo.mp4 $AVG
cd .. && LEAD=0.05 MUSIC=$MUS python3 mix_sfx.py $NAME $AVG $D/short.html $D/vo.mp4 $D/FINAL.mp4 $D/cues.json
ffmpeg -hide_banner -i $D/FINAL.mp4 -af ebur128=framelog=quiet -f null - 2>&1 | grep -E "^\s+I:" | head -1
