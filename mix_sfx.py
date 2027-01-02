"""Tambah efek suara + musik latar ke MP4 Kamasastra yang sudah bersuara.
Pemakaian: python3 mix_sfx.py rec_name delta page.html in.mp4 out.mp4
Waktu adegan diambil dari log render (rec/<name>.json), sama seperti mux.py.
"""
import json, re, subprocess, sys

name, delta, page, src, out = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
import os
SFX = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sfx', 'norm') + '/'
GAIN = {'bird': -15, 'listpop': -14, 'icecrack': -15, 'meh': -15, 'spotlight': -15, 'heartglow': -14,  # 2 Jan
        'run': -14, 'laugh': -15, 'sadviolin': -15, 'sent': -14, 'angrytype': -15, 'ear': -14, 'shatter': -15, 'timer': -14,  # 1 Jan
        'velcro': -14, 'suitcase': -14, 'wave': -15, 'chomp': -14, 'candy': -13,  # 31 Des
        'zipper': -14, 'gulp': -14, 'kettle': -16, 'cork': -14, 'newspaper': -13, 'projector': -16, 'countdown': -16, 'shh': -14,  # 30 Des
        'puzzle': -14, 'magnet': -15, 'dejavu': -15, 'mirror': -15, 'checkmark': -14, 'highfive': -14,  # 29 Des
        'spy': -14, 'jealous': -15, 'buzz': -13,  # 28 Des
        'gem': -14, 'flame': -14, 'radiotune': -16, 'tap': -12,  # 27 Des
        'jail': -14, 'wrench': -13, 'cough': -14, 'gift': -15, 'street': -16, 'blush': -14,  # 25 Des
        'radar': -11, 'growl': -14, 'charge': -19, 'pins': -11, 'lowbatt': -13, 'keys': -9, 'pillow': -9, 'office': -11, 'snooze': -17, 'thief': -13,  # 24 Des
        'scale': -14, 'broom': -13, 'dishes': -15, 'fireworks': -16, 'popper': -14, 'tugrope': -14, 'blink': -15, 'midnight': -15, 'quizmic': -15, 'rewind': -15,  # 23 Des
        'snore': -15, 'backspace': -14, 'coffee': -16, 'flop': -15, 'heal': -15, 'static': -17,  # 22 Des
        'boo': -14, 'deflate': -14, 'vanish': -15, 'painzap': -14, 'why': -14,  # 21 Des
        'sheetflap': -15, 'stetho': -14, 'fanfare': -16, 'drip': -14,  # 19 Des
        'padlock': -13, 'stretch': -15, 'grumble': -15, 'sneak': -14, 'spin': -18, 'seal': -12, 'chime': -13, 'magnify': -15,  # 18 Des
        'oink': -14, 'pickup': -13, 'doorbell': -14, 'lecture': -15, 'whistle': -17, 'morph': -15, 'spray': -13, 'phonering': -15,  # 17 Des
        'whoosh': -15, 'pop': -15, 'stamp': -11, 'click': -13, 'heartbeat': -12, 'alarm': -17,
        'phone': -13, 'ding': -15, 'paper': -12, 'crickets': -14, 'rooster': -13,
        'buzzer': -17, 'tick': -14, 'bricks': -12,
        'kiss': -14, 'ape': -16, 'ew': -15, 'clay': -13, 'harp': -15, 'germ': -14,
        'oud': -14, 'gasp': -15, 'counter': -15, 'slurp': -14, 'squish': -15, 'sparkle': -15,
        'sitar': -15, 'tabla': -15, 'leaf': -12,
        'parrot': -13, 'sword': -15, 'press': -12, 'whisper': -12, 'gavel': -13, 'jingle': -19,
        'hug': -11, 'sigh': -12, 'sheets': -11,
        'bell': -15, 'splash': -14, 'mri': -18, 'zap': -16,
        'notif': -14, 'heartfast': -13, 'creak': -14, 'flutter': -15, 'yawn': -14,
        'typing': -14, 'swipe': -14, 'crack': -12,
        'pills': -14, 'monitor': -16, 'rain': -16, 'tear': -13, 'ouch': -15,
        'sizzle': -15, 'bounce': -14, 'pageflip': -13, 'applause': -16, 'balloon': -15,
        'sniff': -13, 'coins': -14, 'drumroll': -15,
        'ring': -14, 'quill': -13, 'gong': -16, 'poof': -14, 'vibrate': -15, 'door': -13, 'crowd': -17, 'hmm': -14,
        'kaching': -15, 'organ': -17, 'scroll': -14, 'weddingbells': -17,
        'scratch': -15, 'shutter': -14, 'clink': -14, 'trombone': -16, 'knock': -13, 'typebell': -14,
        'match': -15, 'reveal': -14, 'schoolbell': -16, 'unlock': -14, 'candle': -14, 'footsteps': -14}
# isyarat per adegan: (detik setelah adegan mulai, efek)
CUES = {
    'judul': [(0.3, 'ding')],
    'monyet': [(0.15, 'paper'), (0.8, 'heartbeat'), (2.0, 'paper')],
    'dimas': [(0.15, 'paper'), (0.8, 'phone'), (3.2, 'heartbeat')],
    'peta': [(0.4, 'pop'), (1.2, 'pop'), (2.0, 'pop')],
    'definisi': [(1.2, 'pop')],
    'othello': [(0.15, 'paper')],
    'buss': [(0.15, 'paper'), (2.0, 'paper')],
    'hasil': [(0.1, 'pop'), (1.3, 'pop')],
    'jantung': [(0.3, 'heartbeat')],
    'evolusi': [(1.2, 'pop')],
    'subscribe': [(1.1, 'click'), (1.3, 'ding')],
    'bantahan': [(1.9, 'stamp'), (2.2, 'paper')],
    'kuis': [(0.4, 'pop'), (1.2, 'pop')],
    'takahashi': [(0.15, 'paper'), (2.0, 'paper')],
    'otakbeda': [(0.5, 'ding')],
    'titi': [(0.15, 'paper'), (0.8, 'heartbeat'), (2.0, 'paper')],
    'hormon': [(0.1, 'pop'), (1.3, 'pop')],
    'alarm': [(0.15, 'paper'), (0.6, 'alarm')],
    'kemungkinan': [(0.15, 'paper'), (0.6, 'phone')],
    'sehat': [(0.4, 'ding'), (1.2, 'click'), (2.0, 'click'), (2.8, 'click')],
    'bahaya': [(0.1, 'pop')],
    'dimas2': [(0.15, 'paper'), (1.0, 'ding')],
    'jawaban': [(1.3, 'stamp')],
    'catatan': [(0.2, 'paper')],
    'pustaka': [(0.4, 'paper'), (1.2, 'paper'), (2.0, 'paper'), (2.8, 'paper'), (3.6, 'paper')],
    'komentar': [(0.4, 'pop'), (1.2, 'pop')],
    'penutup': [(0.3, 'ding')],
    'CTA': [(0.3, 'ding')],
}

if len(sys.argv) > 6:
    CUES.update({k: [tuple(x) for x in v] for k, v in json.load(open(sys.argv[6])).items()})
d = json.load(open(f'rec/{name}.json'))
origin = d['click_wall'] - d['nav'] / 1000 + delta
starts = {}
for x in d['log']:
    if x['e'] == 'playing' and x['i'] not in starts:
        starts[x['i']] = origin + x['t'] / 1000
cut0 = max(0, starts[0] - float(os.environ.get('LEAD', '0.6')))  # harus sama dengan LEAD di mux.py
ids = re.findall(r'class="scene[^"]*"[^>]*?data-id="([^"]+)"', open(page).read())
assert len(ids) == len(starts), (len(ids), len(starts))
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src]))

events = []
for i, sid in enumerate(ids):
    t0 = starts[i] - cut0 - 0.05          # adegan aktif sesaat sebelum suara mulai
    if i > 0:
        events.append((t0 - 0.35, 'whoosh'))
    for off, s in CUES.get(sid, []):
        events.append((t0 + off, s))
events = [(t, s) for t, s in events if 0 <= t < dur - 0.5]

inputs = ['-i', src, '-i', SFX + os.environ.get('MUSIC', 'musik-loop.mp3')]  # MUSIC=musik-cinta.mp3 dst.
filt = ['[0:a]aformat=channel_layouts=stereo,aresample=44100,asplit=2[voice][sc]',
        f'[1:a]atrim=0:{dur:.2f},volume=-21dB,afade=t=in:d=2,afade=t=out:st={dur-3:.2f}:d=3[mus]',
        '[mus][sc]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=400[duck]']
labels = []
for k, (t, s) in enumerate(events):
    inputs += ['-i', SFX + s + '.wav']
    ms = int(t * 1000)
    filt.append(f'[{k+2}:a]volume={GAIN[s]}dB,adelay={ms}|{ms}[e{k}]')
    labels.append(f'[e{k}]')
filt.append(''.join(labels) + f'amix=inputs={len(labels)}:normalize=0[sfx]')
filt.append('[voice][sfx][duck]amix=inputs=3:normalize=0,volume=8dB,alimiter=limit=0.89:level=disabled[aout]')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *inputs, '-filter_complex', ';'.join(filt),
                '-map', '0:v', '-map', '[aout]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
                '-t', f'{dur:.3f}', '-movflags', '+faststart', out], check=True)
print(out, len(events), 'efek suara')
