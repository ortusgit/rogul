"""Rakit Maraton #1 dari NEW.mp4 (narasi baru) + 6 video arsip (/tmp/ar)."""
import json, subprocess
st = json.load(open('starts.json'))
dur = [float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'audio/adegan-{k+1:02d}.mp3']).decode()) for k in range(11)]
mid = lambda k: (st[k] + dur[k] + st[k+1]) / 2      # titik potong di antara adegan k dan k+1
total = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','NEW.mp4']).decode())
NEW = [(0, mid(2)), (mid(2), mid(3)), (mid(3), mid(4)), (mid(4), mid(5)), (mid(5), mid(6)), (mid(6), mid(7)), (mid(7), total)]
AR = [('video1-cinta-3-tahun', 307.8), ('video08-kimia-cinta', 268.6), ('video2-kenapa-cemburu', 323.7),
      ('video3-kenapa-selingkuh', 302.0), ('video4-setia-itu-budaya', 327.4), ('video5-konflik-rumah-tangga', 317.0)]
segs = []
def enc(src, a, b, out, fin=0.15, fout=0.4):
    d = b - a
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-ss',f'{a:.3f}','-i',src,'-t',f'{d:.3f}',
        '-vf',f'scale=1920:1080,fps=30,format=yuv420p,fade=t=in:st=0:d={fin},fade=t=out:st={d-fout:.3f}:d={fout}',
        '-af',f'aresample=48000,afade=t=in:st=0:d={fin},afade=t=out:st={d-fout:.3f}:d={fout}',
        '-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','192k','-ac','2',out], check=True)
    segs.append(out)
chap = []; t = 0
for i in range(7):
    a, b = NEW[i]
    enc('NEW.mp4', a, b, f'/tmp/mar/n{i}.mp4', fin=0.05 if i == 0 else 0.2)
    t_new = t; t += b - a
    if i < 6:
        chap.append(round(t_new if i else 0, 1))
        name, cut = AR[i]
        enc(f'/tmp/ar/{name}.mp4', 0, cut, f'/tmp/mar/a{i}.mp4')
        t += cut
chap_close = round(t - (NEW[6][1] - NEW[6][0]), 1)
open('/tmp/mar/list.txt', 'w').write(''.join(f"file '{s}'\n" for s in segs))
json.dump({'chap': chap, 'close': chap_close, 'total': t}, open('chapters.json', 'w'))
print(chap, chap_close, t)
