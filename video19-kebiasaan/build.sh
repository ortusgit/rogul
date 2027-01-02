set -e
D=video19-kebiasaan; NAME=V19
cd /home/claude/rogul/$D
python3 ../kit/anim_page.py page.html "5 Kebiasaan Kecil yang Merusak Hubunganmu"
ln -sfn ../rec rec
cd .. && rm -rf rec/$NAME rec/$NAME.json && python3 render.py $D/page.html 1920 1090 "#x{}" $NAME
N=$(ls $D/audio/adegan-*.mp3 | wc -l)
AVG=$(python3 -c "import subprocess,json;ds=[float(subprocess.check_output(['python3','calib_mk.py','$NAME',str(i)]).decode()) for i in range(1,$N)];json.dump([ds[0]]+ds,open('$D/deltas.json','w'));print(round(sum(ds)/len(ds),3))")
echo avg $AVG
cd $D && LEAD=0.15 DELTAS=deltas.json CROP=crop=1920:1080:0:10 python3 ../mux.py $NAME adegan vo.mp4 $AVG
ffmpeg -y -loglevel error -i vo.mp4 -vf tpad=stop_mode=clone:stop_duration=8 -af apad=pad_dur=8 -c:v libx264 -crf 18 -preset veryfast -c:a aac -b:a 192k vo_pad.mp4
cd .. && LEAD=0.15 MUSIC=musik-kebiasaan.mp3 python3 mix_sfx.py $NAME $AVG $D/page.html $D/vo_pad.mp4 $D/FINAL.mp4 $D/cues.json
ffmpeg -hide_banner -i $D/FINAL.mp4 -af ebur128=framelog=quiet -f null - 2>&1 | grep -E "^\s+I:" | head -1
echo BUILD_OK
