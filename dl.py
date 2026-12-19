# pemakaian: python3 dl.py <folder> <prefix> <tempo>  (baca <folder>/sigs.txt: "NN session gen sig [expires]")
import sys, subprocess, os
d, pre, tempo = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(f"{d}/raw", exist_ok=True); os.makedirs(f"{d}/audio", exist_ok=True)
W = "a8f1fa75f4b24fe0b1d75000f77368a8"
for line in open(f"{d}/sigs.txt"):
    f = line.split(); n, ses, gen, sig = f[:4]; exp = f[4] if len(f) > 4 else "1797811200"
    url = f"https://elevenlabsusercontent.com/database/workspace/{W}/content_generation/{ses}/{gen}/content.mp3?Expires={exp}&KeyName=assets-cdn-key-1&Signature={sig}"
    raw = f"{d}/raw/{pre}-{n}.mp3"
    subprocess.run(["curl", "-sfL", "-o", raw, url], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", f"atempo={tempo}", "-b:a", "192k", f"{d}/audio/{pre}-{n}.mp3"], check=True)
    dur = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{d}/audio/{pre}-{n}.mp3"]).decode().strip()
    print(n, dur)
