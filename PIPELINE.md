# Runbook produksi harian Kamasastra

Channel YouTube **Kamasastra** (@kamasastra, UC_3tCCl9uWB8O5Ed1YnOtow): edukasi seks, relasi, budaya dan sains, berbahasa Indonesia.
Tagline: "Tabu dibahas, bukan dibuka." Narator/maskot: **Si Lontar** (daun lontar).
Kesepakatan (diperbarui 30 Nov 2026): **2 Short setiap hari** (±40–55 detik, 9:16) dan **video panjang Selasa, Kamis, Sabtu** (±5 menit, boleh 6–7 menit untuk topik besar, 16:9).

## 0. Persiapan sesi
```bash
git clone --depth 1 https://github.com/ortusgit/rogul /home/claude/rogul
ln -sfn /home/claude/rogul /home/claude/kamasastra      # skrip lama memakai path ini
cd /home/claude/rogul && mkdir -p rec
```
Baca `CALENDAR.md` (topik hari ini) dan `claude/panduan-produksi-kamasastra.md` di project "Konten Youtube".

## 1. Riset & naskah
- Cari web dulu untuk setiap angka/klaim; utamakan jurnal, lembaga resmi. Tulis "studi lanjutan", "diklaim", dsb. bila perlu.
- Video panjang: 22–28 adegan, narasi 100–220 karakter per adegan; ada adegan kartu sumber, subscribe (tanpa ikon mata), catatan jujur, daftar pustaka, pertanyaan komentar, penutup + teaser.
- Short: 5–6 adegan, total < 55 detik, adegan terakhir CTA.
- Tahun ditulis dengan kata di prompt TTS ("dua ribu dua puluh").
- Nada judul/caption provokatif tapi akurat; tidak vulgar; tanpa foto orang sungguhan.

## 2. Adegan (folder topik, mis. `topik-06/`)
- Salin pola dari `examples/setia/gen_scenes.py` (video) dan `examples/short5/gen.py` (Short). Helper di `kit/kit.py`.
- Area grafis **800×380** (subtitle punya pita sendiri di bawah). Untuk Short isi penting di x 75–725.
- Si Lontar cameo di ±1/3 adegan: `lontar(x, y, skala, pose, masuk, delay)`; pose none|wave|lup|point|sign.
- Transisi per adegan lewat `tr=` (pan|zoom|rise|iris|travel).
- Cek visual: `python3 ../kit/anim_page.py test.html "t" --noaudio` (+ `--short --src=...` untuk Short) lalu screenshot.

## 3. Suara (ElevenLabs)
- `creative_generate_speech`: voice_id `zjmMdjff4JG35O3EQJBV` (Mona), model `eleven_multilingual_v2`, `generations_count` 1. **Jangan pernah mengulang panggilan** (tiap panggilan = kredit).
- Ambil URL lewat `creative_get_generations`, unduh dengan curl ke `audio/adegan-NN.mp3` / `audio/short-NN.mp3`.
- Kebutuhan kredit: video ±4.800, Short ±600. Cek `account_get_usage` dulu; kalau tidak cukup, buat lebih pendek dan kabari pemilik.

## 4. Render (satu render pada satu waktu)
```bash
# video
python3 ../kit/anim_page.py page.html "Judul" ; ln -sfn ../rec rec
cd .. && python3 render.py topik/page.html 1920 1090 "#x{}" NAMA
# Short
python3 ../kit/anim_page.py short.html "Judul" --short --src=scenes-short.html '--head=<div id="top"><div class="brand">KAMASASTRA</div><h1>Judul Short</h1></div>'
cd .. && python3 render.py topik/short.html 1080 1930 "#x{}" NAMA
# kalibrasi per adegan -> deltas.json, lalu mux + SFX
python3 -c "import subprocess,json;ds=[float(subprocess.check_output(['python3','calib_mk.py','NAMA',str(i)]).decode()) for i in range(1,N)];json.dump([ds[0]]+ds,open('topik/deltas.json','w'));print(sum(ds)/len(ds))"
cd topik && DELTAS=deltas.json CROP=crop=1920:1080:0:10 python3 ../mux.py NAMA adegan vo.mp4 RATA2   # Short: LEAD=0.05 CROP=crop=1080:1920:0:10, prefix short
cd .. && python3 mix_sfx.py NAMA RATA2 topik/page.html topik/vo.mp4 topik/FINAL.mp4 topik/cues.json
```
Target −14 s/d −15 LUFS. Cek beberapa frame sebelum lanjut.

## 5. Thumbnail (video panjang saja)
`python3 kit/thumb.py thumb.jpg "ANGKA/KATA" "baris atas" "label bawah" "#b5523b" "?"`

## 6. Upload (vidIQ, gratis, maks 3 upload YouTube/hari)
1. Taruh file di branch **media** (orphan, di-force-push; hanya berisi file hari itu):
   ```bash
   cd /tmp && rm -rf m && git clone --depth 1 -b media https://github.com/ortusgit/rogul m || (mkdir m && cd m && git init -q && git checkout -q --orphan media)
   # salin MP4/JPG ke /tmp/m/, lalu:
   cd /tmp/m && git checkout -q --orphan tmp && git add -A && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "media $(date +%F)" && git branch -D media 2>/dev/null; git branch -m media && git push -f origin media
   ```
   URL: `https://raw.githubusercontent.com/ortusgit/rogul/media/<file>`
2. `vidiq_video_upload {url}` → uploadId; thumbnail: `vidiq_upload_image` → imageId.
3. `vidiq_social_post_draft_create`: platformAccountId `UC_3tCCl9uWB8O5Ed1YnOtow`, privacyStatus `public`, categoryId 27, title, text (deskripsi), tags, thumbnailImageId (video), publishAt.
4. **Tunjukkan semua draf ke pemilik dan tunggu "ya"** sebelum `vidiq_social_post_publish`. Jangan publish tanpa persetujuan di sesi itu.
5. Cek `vidiq_social_post_status`, bagikan link. Ingatkan: "Dibuat untuk anak-anak = Tidak", "konten sintetis = Tidak" (default upload di Studio).

## Kuota upload vidIQ
Kuota 3 upload YouTube/hari dihitung per hari **Pacific** (reset 15.00 WIB). Upload jadwal kemarin sore/malam WIB bisa memakan kuota pagi ini. Jika kuota habis, publish draf setelah 15.00 WIB (tetap bisa dijadwalkan 20.00).

## Pelajaran laporan mingguan
- 7 Des (30 Nov–6 Des): tema cinta & otak paling kuat (Short teratas, retensi video #1 69%); video #6 ciuman retensi 19% → hook langsung di detik pertama, adegan ≤10 dtk; trafik video terkait hampir nol → pemilik diingatkan memasang Video terkait di setiap Short. 59% views dari iklan.
- Pengunduhan audio ElevenLabs (10 Des): `credit_costs` di hasil generate = generation_id; `preview_url` dari `creative_get_generations` (tanpa response-content-disposition) bisa langsung di-curl. Bila panggilan generate terputus ("connection closed"), JANGAN panggil ulang: cari flow-nya lewat `creative_list_flows` → `creative_get_flow` → `creative_get_flow_node` (generations).
- Mona membaca lambat: 7 kalimat × ±140 karakter ≈ 72 dtk mentah. Untuk Short ≤55 dtk, batasi total narasi ±700–750 karakter (lalu percepat 1,1×).

- Kuota vidIQ (11 Des): dua Short dipublikasikan 07.05 WIB → masuk hari Pacific 10 Des (sisa 1 sampai 15.00 WIB). Jangan unggah apa pun setelah 15.00 WIB pada hari sebelum hari video, agar 3 upload pagi berikutnya muat.

- Biaya ElevenLabs nyata (12 Des): narasi `eleven_multilingual_v2` ≈ 0,5 kredit/karakter (video 28 adegan ±2.150, Short ±280). Kebutuhan dasar lama (video 4.800, Short 600) terlalu tinggi → hitung anggaran bebas dengan video ±2.200, Short ±300, maraton ±700 (≈ ±2.500/hari bebas per 12 Des). Musik `eleven_music_v2_5` 90 dtk = tagihan 450.
- vidIQ draft_update (12 Des): mengubah `text` bersama (tanpa destinations) MENGHAPUS publishAt destinasi YouTube → selalu kirim ulang publishAt + privacyStatus (+ thumbnailImageId) di destinations, atau ubah teks lewat destinations[].text.
- Limiter: setelah menaikkan volume, pakai `alimiter=limit=0.79:level=false` (0,89 masih menghasilkan true peak +0,2 dBFS pada video panjang).
- Efek baru (12 Des): sizzle (desis panas), bounce (bola memantul), pageflip (kalender dibalik), applause (tepuk tangan kecil), balloon (balon mengembang). Helper grafis patah hati: `video10-patah-hati/ph_kit.py` (broken_heart, chest_person, arm_heat, venn, heart_organ(balloon), octopot, pillbottle, calendar, ecg).
- Maraton (13 Des): `maraton01/build.py` = pola rakit (narasi baru dirender sebagai satu halaman 11 adegan → dipotong per adegan memakai `starts.json`; arsip dipotong sebelum adegan pustaka/komentar/teaser; titik potong dicari dengan `select='gt(scene,0.05)',showinfo` — lembar kontak `fps=1/4` dengan `-ss` meleset beberapa detik, jangan dipakai untuk titik potong). Hasil 33 menit = 250 MB > batas 100 MB GitHub, dan `vidiq_video_upload localFile` diblokir proxy (storage.googleapis.com), rilis GitHub juga ditolak → encode ulang 1-pass `-b:v 280k -maxrate 600k -tune animation` (+ AAC 96k) agar < 100 MB, lalu lewat branch media. Two-pass x264 33 menit terlalu lama untuk batas 10 menit per perintah: jalankan dengan `nohup … &`.
- Efek baru (13 Des): sniff (mengendus kartun), coins (koin emas, untuk mahar), drumroll (drum roll + simbal). Prompt "perfume spray" menghasilkan audio hampir hening (dibuang). **Musik latar khusus (13 Des): `sfx/norm/musik-tertarik.mp3`** (90 dtk, kalimba + pizzicato + flute, main-main-genit; tagihan 450) untuk video #12 daya tarik/feromon; node "Instrumental: Off" → dengarkan sekilas sebelum dipakai.
- Laporan mingguan 14 Des (7–13 Des): Short teratas "Cinta atau Cuma Nafsu?" 957 views (59%), "Dia Cuma Ramah atau Suka Kamu?" 754 (105%, ditonton ulang), "Peluk 20 Detik" 82%; terlemah ciuman budaya 35%, Mosuo 31%. Kurva retensi video #8: 42% pergi di 15 dtk pertama (performa relatif 4–5%), tengah & akhir di atas rata-rata → **video panjang: adegan 1 = pertanyaan langsung ke penonton + visual bergerak, adegan 1–3 ≤ 6 dtk masing-masing, tanpa kartu judul**. Short: utamakan format "tes dirimu / kamu mungkin salah tebak". Video panjang #9/#10 hampir tanpa trafik → pemilik diminta memasang Video terkait dari Short teratas.
- Efek baru (14 Des, ±8 kredit, semua ±1 dtk walau prompt minta lebih panjang): ring (cincin berdenting), quill (tanda tangan pena bulu), gong (gong gamelan), poof (kontak menghilang — ghosting), vibrate (ponsel bergetar), door (pintu ditutup), crowd (keramaian pesta pernikahan), hmm (boing tanda tanya). Prompt "soap bubble pop" dan "thumb scrolling feed" menghasilkan audio hampir hening (dibuang).
- **Musik latar khusus (14 Des, masing-masing 90 dtk, tagihan 450; node "Instrumental: Off" → dengarkan sekilas sebelum dipakai):** `musik-kalem.mp3` (piano + gitar + string hangat; video #13 mitos keperawanan & tema kesehatan), `musik-ghosting.mp3` (lo-fi minimal misterius; video #14 ghosting), `musik-pasangan.mp3` (pizzicato + marimba tanya-jawab → Rhodes penuh harapan; Short/video konflik & komunikasi pasangan), `musik-kuis.mp3` (ukulele + glockenspiel ceria; Short format "tes dirimu").

- Efek baru (15 Des, ±8 kredit/efek): kaching (mesin kasir, 1,8 dtk), organ (akor organ gereja), scroll (gulungan perkamen, sudah di-boost), weddingbells (lonceng pernikahan, 4 dtk). **Musik latar khusus (15 Des): `musik-hangat.mp3`** (90 dtk, gitar nilon + cello + glockenspiel, hangat-intim; tagihan 450; belum didengar — cek sekilas sebelum dipakai) untuk Short/video "kamu & pasanganmu". Helper grafis tema pernikahan: `video11-menikah/nikah_kit.py` (hand+cincin, ring, pyramid, tablet, church, money, arrow). Pratinjau adegan tanpa render: `node kit/shot.js page.html /tmp/prefix W H [ms]` (pakai halaman `--noaudio`).
- **Musik latar khusus (16 Des, masing-masing 90 dtk, tagihan 450; belum didengar — cek sekilas sebelum dipakai):** `musik-penasaran.mp3` (pizzicato + woodblock tik-tok + celesta, penasaran-main-main; Short sains/eksperimen & "tes dirimu"), `musik-lofi.mp3` (Rhodes lo-fi + kontrabas + brush, romantis-sendu-berharap; Short/video chat, rindu, komunikasi pasangan), `musik-funk.mp3` (gitar funk + slap bass + brass, energik; kuis/daftar cepat), `musik-nusantara.mp3` (bonang/saron + suling + kendang lo-fi; Serat Centhini, Maraton #2 budaya & sejarah).
- Efek baru (16 Des, ±8 kredit/efek, sudah dinormalisasi puncak −2 dBFS & terdaftar di `mix_sfx.py`): scratch (piringan hitam berhenti — "salah tebak!", 3 dtk), shutter (kamera), clink (gelas bersulang, di-boost 21 dB), trombone (wah-wah gagal — mitos), knock (ketukan pintu ×3), typebell (ding mesin tik — fakta), match (korek api menyala — percikan ketertarikan), reveal (kilau ajaib naik), schoolbell (bel sekolah), unlock (ponsel dibuka), candle (lilin ditiup), footsteps (langkah menjauh — ghosting, 2 dtk).
- Short 16 Des: keyakinan "pasangan harus bisa membaca pikiran" TIDAK konsisten memprediksi ketidakpuasan (Zagefka & Bahul 2021); yang konsisten justru "beda pendapat itu merusak" — jangan pakai klaim mindreading. Dua Short disetujui 07.0x WIB → kuota vidIQ hari Pacific 15 Des (sisa 1 sampai 15.00 WIB), aman untuk hari video berikutnya.
- Kredit vidIQ 15 Des: saldo 20 (sisa 15 setelah riset #11) hanya cukup untuk riset kata kunci video 17, 19, 22 Des → laporan Senin 21 Des, ide topik Kamis 17 Des, dan riset video 24 Des ditiadakan sampai reset 26 Des (kecuali pemilik menambah kredit).
- Kredit vidIQ 17 Des: saldo 0 (20 kredit habis 16 Des 09.36–09.39 WIB untuk analitik/Get Videos by IDs) → riset kata kunci #12 & ide topik Kamis dilewati; riset #13/#14 juga tidak mungkin sampai reset 26 Des 14.44 WIB.
- Musik `eleven_music_v2_5` (17 Des): parameter yang benar `model_parameters={"duration_seconds": 90, "instrumental": true}` (bukan duration_secs; panggilan dengan parameter salah ditolak tanpa biaya). Node kini "Instrumental: On" → aman tanpa didengar. Tagihan 675/90 dtk. **Musik baru:** `musik-malam.mp3` (lo-fi malam: felt piano, kontrabas, brush, vibrafon; capek-lembut lalu berharap; untuk video #15 stres/tidur) dan `musik-mitos.mp3` (groove detektif: pizzicato, trumpet mute, walking bass, jentik jari; Short pematah mitos). Keduanya dinormalisasi −15 LUFS.
- Efek baru (17 Des, 8 kredit/efek, dinormalisasi puncak −2 dBFS, terdaftar di `mix_sfx.py`): oink (babi), pickup (gagang telepon diangkat), doorbell, lecture (riuh ruang kuliah, 2 dtk), whistle (peluit wasit), morph (kilau berubah bentuk — wajah digabung), spray (semprotan parfum — ganti prompt perfume yang dulu hening), phonering (telepon putar berdering, 3 dtk). Helper grafis tema daya tarik: `video12-tertarik/tarik_kit.py` (handset, soundwave, mom, girl, nose, shirt, waves, gene, spray, pig, mugface variatif, door, seat, speeddate).
- `vidiq_update_video` (ubah deskripsi video yang sudah diunggah) = 5 kredit vidIQ; dengan saldo 0 deskripsi Short 20.00 17 Des tidak bisa diberi link #12 → pemilik mengedit manual. Ke depan: buat draf Short sore setelah video hari itu punya ID, atau tulis link channel saja.
- Pengunduhan massal audio: `join gens.txt sigs.txt` gagal karena urutan sort → pakai skrip python (lihat riwayat 17 Des) atau dict per nomor.
- Short pada CTA: kotak teks maksimal x 245–675; Si Lontar x ≤ 600 (lebih kanan terpotong di 9:16). Kartu sumber jangan di pojok kiri atas (bertabrakan dengan label tahun).
- 18 Des: kredit vidIQ 0 sampai reset 26 Des 14.44 WIB (tidak ada analitik/riset). ElevenLabs: sisa 38.045 pagi ini, reset 24 Des 11.35 WIB; anggaran bebas ±4.200/hari → sisa yang tak terpakai menumpuk ke hari berikutnya, pakai untuk video #13–#15 (musik/efek/adegan lebih kaya). **Musik baru (675/90 dtk, Instrumental On, −15 LUFS):** `musik-cemburu.mp3` (pizzicato mengendap + klarinet mute + vibrafon + woodblock, tango ringan; tema cemburu/curiga), `musik-arsip.mp3` (harpa + drone cello + oud/kanun, misterius-hormat → jernih berharap; video #13 bagian sejarah mitos, Maraton #2), `musik-ceria.mp3` (gitar akustik + tepuk tangan + ukulele + glockenspiel, 110 BPM; tips pasangan). **Efek baru (8 kredit/efek, puncak −2 dBFS, terdaftar di `mix_sfx.py`):** padlock (gembok terkunci, 1,5 dtk), stretch (karet melar-boing, 3 dtk), grumble (geram cemburu kartun, 2,2 dtk), sneak (pizzicato mengendap), spin (pusaran berputar — lingkaran setan), seal (segel lilin pecah), chime (marimba 3 nada — fakta/lega), magnify (kaca pembesar zoom + kilau, 2 dtk).
- Kuota vidIQ 18 Des: dua Short disetujui 07.22 WIB → hari Pacific 17 Des (reset 15.00 WIB), aman untuk 3 upload hari video 19 Des.
- `short_build.sh` menulis ke /tmp/claude-0 (buat foldernya dulu bila belum ada).
- 19 Des: `ln -sfn /home/claude/rogul /home/claude/kamasastra` WAJIB (render.py membuka path lama; tanpa itu ERR_FILE_NOT_FOUND). `dl.py <folder> <prefix> <tempo>` mengunduh narasi dari `sigs.txt` ("NN session gen sig", sig dari preview_url `creative_get_generations`) lalu mempercepat. Video: `/tmp/claude-0/vbuild.sh`-pola (render → kalibrasi → mux LEAD 0,15 → tpad 8 dtk → mix_sfx) ~7 menit untuk 4 menit video. `creative_generate_in_flow` sfx tanpa `generations_count` = 4 variasi (4×8 kredit) → selalu isi generations_count 1. Helper grafis tema keperawanan/sejarah: `video13-keperawanan/perawan_kit.py` (sheet/seprai, drop, doctor, soldier, flag_id, castle, crown, oldbook, fish, rooster, scalpel, clipboard, ringshape/crescent/fringe, padlock, bigx, check, couple). **Musik baru:** `musik-phubbing.mp3` (lo-fi marimba + synth petik + ketukan ala layar ponsel, sepi lalu hangat; untuk video #16 phubbing; 675, Instrumental On, −15 LUFS). **Efek baru (puncak −2 dBFS, terdaftar):** sheetflap (seprai dikibas), stetho (stetoskop/detak), fanfare (terompet istana 1 dtk), drip (tetes air; aslinya sangat pelan, di-boost 31 dB).
- Data perdarahan malam pertama: angka "63% tak berdarah" (Paterson-Brown 1998) hanya survei informal kutipan sekunder; pakai "sekitar separuh" (Healthify NZ, rujukan Whitley 1978). TNI: AD hapus tes keperawanan Jun 2021 (KSAD Andika), semua matra "efektif berhenti" per HRW Apr 2022; Polri sudah lebih dulu.
- 20 Des: URL preview ElevenLabs kini ber-Expires lain (1797897600) → `sigs.txt` boleh berkolom ke-5 = Expires (dl.py sudah mendukung). ElevenLabs sisa ±27.700 setelah hari ini (reset 24 Des 11.35 WIB). **Musik baru (675/90 dtk, Instrumental On, −15 LUFS):** `musik-crush.mp3` (ukulele + celesta + kick "deg-degan", malu-malu → berharap; crush/naksir), `musik-maaf.mp3` (felt piano + cello → string & gitar; permintaan maaf/rekonsiliasi, Short 25 Des), `musik-tegang.mp3` (string staccato + detak jam, tegang lalu tenang di 25 dtk akhir; bertengkar/stres, video #15), `musik-buta.mp3` (harpa + pad + kotak musik, misterius → romantis; "jatuh cinta tanpa melihat"), `musik-pda.mp3` (bossa nova genit, gitar nilon + trumpet mute; PDA/budaya), `musik-bias.mp3` (bassoon + tuba + pizzicato jenaka; bias egosentris/pembagian kerja). Dua Short disetujui 06.55 WIB → kuota vidIQ hari Pacific 19 Des (sisa 1 sampai 15.00 WIB).

- **21 Des: vidIQ memberi 20 kredit GRATIS per hari UTC** lewat `vidiq_daily_credits_claim` (0 kredit, boleh tanpa tanya; reset 00.00 UTC = 07.00 WIB). Klaim setiap pagi sebelum riset; run 06.41 WIB bisa klaim jatah hari UTC sebelumnya lalu klaim lagi setelah 07.00 WIB. Kurva retensi (`audience_retention`) video berumur < 3 hari kosong (data belum ada) tapi tetap ditagih 5 → minta retensi minimal 3 hari setelah tayang. Laporan 14–20 Des: 6.312 views dari feed Shorts, pencarian 277, video terkait 51, tanpa iklan; Short teratas bau dia 984, terserah 966, cincin 912, selaput dara 804 (75%); persentase tonton tertinggi profil mantan 150%, mahar 95%; terendah feromon 41%, cincin 42%; video panjang #11/#12 ±35 views (20%), maraton 5% → bingkai Short "kamu mungkin salah kaprah/salah jawab", usulkan Maraton #2 jadi kompilasi 12–15 menit. Riset kata kunci "ghosting" (ID ±4.800/bulan, kompetisi 62; "psychology of ghosting" +110%). **Musik baru (675/90 dtk, Instrumental On, −15 LUFS, belum didengar):** `musik-hantu.mp3` (theremin + pizzicato jenaka, hangat di akhir; Short/video ghosting), `musik-sendu.mp3` (felt piano + cello → string berharap; ditolak/di-ghosting sakit), `musik-dengar.mp3` (lo-fi Rhodes + kalimba; tes pendengar 23 Des), `musik-jodoh.mp3` (saron/bonang + gitar; tema jodoh/takdir), `musik-kencan.mp3` (jazz ringan kencan pertama). **Efek baru (puncak −2 dBFS, terdaftar):** boo (hantu kartun), deflate (hati kempis), vanish (kilau menghilang, dipotong 3 dtk), painzap (sengatan saraf), why (ketuk + siul tanya). Prompt "chat sent swoosh + room tone" hampir hening (dibuang). Short > 40 dtk dipercepat 1,04× (setpts/atempo) → 39,5 dtk. Dua Short disetujui 07.05 WIB → kuota vidIQ hari Pacific 20 Des (sisa 1 sampai 15.00 WIB), aman untuk 3 upload hari video 22 Des.

- 22 Des: ElevenLabs 5.160 terpakai (sisa 18.573; reset 24 Des 11.35 WIB). **Musik baru (675/90 dtk, Instrumental On, −15 LUFS, belum didengar):** `musik-jujur.mp3` (gitar akustik + piano + cello, tulus → berharap; percakapan jujur/putus baik-baik), `musik-pulih.mp3` (felt piano + pad + kalimba, sendu → percaya diri; pulih/harga diri), `musik-pingit.mp3` (gamelan gender/saron + suling + string; tradisi pingitan 27 Des, budaya Jawa), `musik-manis.mp3` (ukulele + glockenspiel + pizzicato; kuis pasangan/bahasa cinta). **Efek baru (puncak −2 dBFS, terdaftar):** snore (dengkur kartun 2 dtk), backspace (mengetik lalu menghapus), heal (kilau hati pulih), static (radio statis memudar), coffee & flop (aslinya sangat pelan, di-boost 32/26 dB — dengarkan dulu). Helper grafis ghosting: `video14-ghosting/ghost_kit.py` (ghost, wall "DITOLAK", fog tanda tanya, daybar grafik harian skematis; menumpuk tarik_kit/perawan_kit/ciuman_kit/kama_kit/ph_kit/lim_kit). Kurva retensi #13 (19–21 Des, ±27 penonton): 78% di 5%, 59% di 10%, 30% di 25%, 15% di 40% → kehilangan terbesar di menit pertama; pertahankan hook temuan + adegan awal ≤ 8 dtk. Riset kata kunci "kenapa orang ghosting" (ID < 750; "ghosting" ±4.800, kompetisi 62; "psikologi ghosting" kompetisi 16). Push ke branch media kini memberi peringatan "push negotiation failed" tapi tetap berhasil (cek dengan curl -I).

- 23 Des: Bias egosentris Ross & Sicoly (1979) Eks. 1 = 37 pasangan, 20 kegiatan, 27/37 melebih-lebihkan (skala garis 150 mm, bukan persen; overestimasi juga pada "memicu pertengkaran") — grafik "60%+60%" hanya ilustrasi, jangan diberi angka. Respons aktif-konstruktif: Gable dkk. 2006 (79 pasangan, tindak lanjut 2 bulan). **CDN raw.githubusercontent menyimpan cache ±5 menit**: file revisi dengan nama sama tetap tersaji versi lama ke vidIQ → beri nama baru (mis. `-v2.mp4`) dan cek `content-length`. `draft_update` dengan `media` saja juga MENGHAPUS publishAt → kirim ulang publishAt + privacyStatus di destinations. Loop `while read` + ffmpeg memakan stdin → pakai `ffmpeg -nostdin`. vidIQ klaim harian kini tepat 07.00 WIB; riset kata kunci "pola hubungan yang sama"/"tipe pasangan" (ID) volume < 750 tanpa kata terkait → jangan diulang. ElevenLabs ±5.950 terpakai. **Musik baru (675/90 dtk, Instrumental On, −15 LUFS, belum didengar):** `musik-pola.mp3` (marimba ostinato berputar → resolusi hangat; video #17 pola hubungan), `musik-resolusi.mp3` (ukulele + tepuk + glockenspiel, menanjak ala hitung mundur; tahun baru), `musik-pendam.mp3` (felt piano tertahan → cello hangat; "aku baik-baik saja"), `musik-mata.mp3` (celesta + harpa + jentik jari, dreamy; tutup mata saat berciuman), `musik-bahaya.mp3` (string staccato + detak, tegang ringan → tenang; tanda bahaya/red flag), `musik-romansa.mp3` (piano + kuartet gesek + gitar, intim), `musik-sains.mp3` (synth petik + kalimba + klik lab; Short sains), `musik-tes.mp3` (game-show ringan: e-piano, walking bass, brass; "tes dirimu"). **Efek baru (puncak −2 dBFS, terdaftar di `mix_sfx.py`):** scale (timbangan berayun 4 dtk), broom (sapu, di-boost 15 dB), dishes (piring di bak cuci), fireworks (kembang api + sorak), popper (party popper), tugrope (tarik tambang), blink (kedip berkilau 2 dtk), midnight (jam dinding berdentang; di-boost 12 dB), quizmic (tap mikrofon + bunyi benar), rewind (pita diputar balik 2 dtk). Dua Short disetujui 07.14 WIB → kuota vidIQ hari Pacific 22 Des (sisa 1 sampai 15.00 WIB), aman untuk 3 upload hari video 24 Des.

- 24 Des: ElevenLabs reset 24 Des 11.35 WIB → sisa 12.503 sebelum reset dihabiskan (10.498 terpakai, sisa ±2.000 penyangga): narasi 3 konten ±2.300, 12 musik (675/90 dtk, Instrumental On, −15 LUFS, belum didengar), 10 efek. **Musik baru:** `musik-capek.mp3` (felt piano + pad + detak pelan → gitar & string berharap; video #15 stres/tidur), `musik-petualang.mp3` (indie-pop ceria; #18 gairah & hal baru bersama), `musik-diam.mp3` (piano tertahan → cello lega; self-silencing 30 Des), `musik-centhini.mp3` (gamelan gender/saron + suling + string; Serat Centhini/Maraton #2), `musik-tahunbaru.mp3` (celesta + brass swing; hitung mundur tahun baru 30–31 Des), `musik-kuno.mp3` (lyre + frame drum + ney; sejarah kuno/kontrasepsi kuno), `musik-rindu.mp3` (gitar petik + Rhodes; LDR/rindu), `musik-dokumenter.mp3` (orkestra hangat + perkusi Asia; Maraton #2), `musik-pagi.mp3` (gitar strum + flute; tips praktis), `musik-intim.mp3` (neo-soul Rhodes; keintiman emosional), `musik-ragu.mp3` (pizzicato/marimba bimbang → resolusi; format "salah kaprah"), `musik-kenangan.mp3` (kotak musik + akordeon; tradisi/foto lama). **Efek baru (puncak −2 dBFS, terdaftar di `mix_sfx.py`):** radar (radar ATC), growl (perut keroncongan), charge (baterai terisi + ding), pins (jarum ke boneka), lowbatt (baterai lemah), keys (kunci & pintu pulang kerja), pillow (bantal ditepuk), office (riuh kantor), snooze (alarm digital + klik), thief (pencuri mengendap). Helper grafis: `video15-capek/capek_kit.py` (battery, charging, zzz, tired, angry, doll, tower, plane, laptop, plate, glucose; menumpuk ghost_kit). Kartu sumber: cek nama jurnal (Falconier 2015 = Clinical Psychology Review, bukan Family Process — sempat salah, render ulang). Antrean render `while pgrep -f "..."` di dalam `bash -c` mencocokkan dirinya sendiri → macet; pakai `wait`/PID. vidIQ: klaim harian +20 (07.00 WIB) → saldo 40; riset kata kunci "kurang tidur" (ID semua < 750, "efek kurang tidur"/"dampak kurang tidur" kompetisi 43–49); ide Kamis = outliers (lihat CALENDAR cadangan). Tiga draf disetujui 07.25 WIB → kuota vidIQ hari Pacific 23 Des (reset 15.00 WIB), aman untuk Jumat 25 Des. Urutan publish di hari video: video dulu (dapat ID) → `draft_update` Short dengan link video → publish Short. Short 12.00/20.00 di hari video: deskripsi memakai link channel dulu, lalu link video diganti lewat `draft_update` (gratis) setelah video dipublikasikan bila sempat.

- 25 Des (Jumat, 2 Short): ElevenLabs reset 24 Des → saldo 123.005, reset berikutnya 24 Jan 2027 11.35 WIB; anggaran bebas ±2.400/hari (Short ±300, video ±2.200). Narasi 2 Short = 547. **Musik baru (675/90 dtk, Instrumental On, −15 LUFS, belum didengar):** `musik-menjauh.mp3` (felt piano + gitar mute, tarik-ulur ragu → string berharap; attachment menghindar, Januari), `musik-kebiasaan.mp3` (pizzicato + marimba + jentik jari, jenaka stop-and-go; "5 kebiasaan kecil yang merusak hubungan"), `musik-batas.mp3` (gitar petik + Rhodes + kontrabas, menenangkan; membicarakan batas/kenyamanan). **Efek baru (8 kredit, puncak −2 dBFS, terdaftar di `mix_sfx.py`):** jail (pintu sel penjara), wrench (kunci ratchet — "perbaikan"), cough (batuk canggung), gift (kado dibuka; aslinya sangat pelan, di-boost 24,5 dB — dengarkan dulu), street (riuh jalan 1 dtk), blush (siul malu + kilau). Short pada CTA: kartu sumber di x ≥ 500 terpotong di 9:16 (lebar kartu 210) → kartu maksimal x ≤ 480. Riset apologi: Lewicki, Polin & Lount 2016 (NCMR 9(2):177–196, doi 10.1111/ncmr.12073; 755 peserta, skenario tertulis): mengakui tanggung jawab > tawaran perbaikan > (menyesal = menjelaskan = bertobat) > minta dimaafkan. PDA: Dubai 2010 (Najafi & Adams, 1 bulan, dikuatkan banding 4 Apr 2010); Qanun Aceh 6/2014 ikhtilath maks 30 cambuk/300 g emas/30 bulan.
 vidIQ 25 Des: klaim harian +20 → saldo 50 (semua add-on, renewable 0; reset renewable 26 Des 14.43 WIB → 150); pakai 10: top_videos 18–24 Des = selaput dara 1.633 views (73%), tes keperawanan 1.565 (64%), darah malam 1.285 (58%), cemburu mantan 925 (46%), kode crush 793 (**89%** — format "kamu kira… belum tentu" tetap terkuat); video panjang #13 44 views (23%), #14 12 views (26%). Retensi #14 (sampel ±12 views): turun 90%→50% di detik 3–13, lalu stabil; di 40–90% durasi performa relatif ≥ median (0,50–0,86) → masalah hanya di 15 dtk pertama: video #16 dst. buka dengan kalimat Short terkuat setema (≤ 8 dtk) dan visual bergerak sejak frame 1.
 Dua Short disetujui 07.41 WIB → kuota vidIQ hari Pacific 24 Des (sisa 1 sampai 15.00 WIB), aman untuk 3 upload hari video 26 Des.

- 26 Des (Sabtu, 2 Short + video #16): ElevenLabs 2.422 terpakai (sisa 117.963, reset 24 Jan 2027 11.35 WIB; anggaran bebas ±2.500/hari). vidIQ: klaim harian sudah terpakai sebelum 07.00 WIB (bisa klaim lagi setelah 07.00), saldo 35 → riset "phubbing" (5): ±9.000/bln global, kompetisi 55; "phubbing psychology" kompetisi 16; data ID tidak ada. Helper grafis phubbing: `video16-phubbing/phub_kit.py` (phubber, ignored, table, flatphone, plate_food, chain, bigpct, nophone, virus; menumpuk capek_kit). Riset: Roberts & David 2016 (453 orang; 46,3% di-phubbing, 22,6% konflik); Pew 2015 (89%/82%); Vanden Abeele dkk. 2019 (100 diad, 62 obrolan, 3,38×, peserta jarang ingat); Dwyer dkk. 2018 (±0,5 dari skala 7); efek "mere presence" Przybylski & Weinstein GAGAL direplikasi (Linares & Sellier 2021) — jangan klaim ponsel diam merusak kedekatan; meta-analisis Ni dkk. 2025 (52 studi, N 19.698; kepuasan rz −0,22). Short > 40 dtk tidak perlu dipercepat bila total narasi ≤ 560 karakter (Short 26 Des 35 dtk). Tiga draf disetujui 07.46 WIB → kuota vidIQ hari Pacific 25 Des habis (reset 15.00 WIB); aman untuk Minggu 27 Des. `draft_update` lewat destinations[].text + publishAt + privacyStatus mempertahankan jadwal (terbukti 26 Des).

- 27 Des (Minggu, 2 Short): ElevenLabs 2.607 terpakai (narasi 550 + 3 musik 2.025 + 4 efek 32; sisa ±115.356, reset 24 Jan 2027 11.35 WIB; anggaran bebas ±2.570/hari). **Musik baru (675/90 dtk, Instrumental On, −15 LUFS, belum didengar):** `musik-vintage.mp3` (big band swing 1940-an ala iklan radio; De Beers/cincin berlian 2 Jan, sejarah iklan), `musik-perhatian.mp3` (vibrafon + gitar tanya-jawab, jentik jari; "bids" Gottman 2 Jan, tertawa bersama), `musik-gairah.mp3` (Rhodes pelan → groove latin gitar nilon + conga; #18 gairah memudar 31 Des). **Efek baru (puncak −2 dBFS, terdaftar di `mix_sfx.py`):** gem (kilau berlian 1 dtk), flame (api menyala 2 dtk), radiotune (radio tua dicari gelombangnya 1 dtk), tap (tepukan bahu; aslinya sangat pelan, di-boost 25 dB — dengarkan dulu). vidIQ: klaim harian +20 (06.48 WIB, jatah hari UTC 26 Des) → saldo 200 (renewable reset 26 Jan 2027 14.43 WIB); retensi #15 (24 Des) masih kosong setelah 3 hari dan TIDAK ditagih; shorts_vs_longform 29 Nov–26 Des: Shorts 33.566 views (12.765 engaged, rata-rata 28 dtk), video panjang 1.565 views (1.601 menit ≈ 26,7 jam, rata-rata 94 dtk) — jam tayang video panjang turun dari 31 jam (21 Des). Head h1 Short maksimal 2 baris (±32 karakter); 3 baris menutupi grafis atas → pendekkan h1, grafis atas mulai y ≥ 55. Riset: Butler dkk. 2003 (Emotion 3(1):48–67; pasangan perempuan asing, film perang; studi 1 tekanan darah lawan bicara naik, studi 2 keduanya naik + rasa akrab turun); Srivastava dkk. 2009 (JPSP 96(4):883–897). Pingitan: dulu ±1–2 bulan, kini 1–2 minggu/hari (Orami); Kartini dipingit 1891–1895 (sejak ±12 tahun). Dua Short disetujui 06.56 WIB → kuota vidIQ hari Pacific 26 Des (sisa 1 sampai 15.00 WIB); aman untuk Senin 28 Des.

## Jadwal tayang (WIB)
- Short **12.00** & **20.00** (setiap hari) · Video **17.00** (Selasa, Kamis, Sabtu). Hari video = 3 upload (batas harian vidIQ gratis). Siapkan kedua Short sekaligus agar pengguna cukup menyetujui sekali. Sesuaikan bila data vidIQ menunjukkan jam lain lebih baik.

## Anggaran kualitas (sisa kredit ElevenLabs DIHABISKAN untuk kualitas — keputusan pemilik 30 Nov 2026)
Setiap pagi hitung: **anggaran bebas = sisa kredit − kebutuhan dasar sampai tanggal reset − penyangga 2.000**.
Kebutuhan dasar: video ±4.800, Short ±600 (3 video + 14 Short per minggu). Penyangga 2.000 hanya untuk menutup kelebihan pemakaian, bukan cadangan.
Bagi anggaran bebas secara merata ke sisa hari sampai reset, lalu habiskan bagian hari itu, urut prioritas:
1. **Musik latar khusus untuk setiap video panjang** (±900; instrumental, sesuai suasana topik). Simpan yang bagus di `sfx/norm/` untuk dipakai ulang di Short.
2. **Efek suara baru** yang pas dengan adegan (±17/efek): ambience lokasi, aksi tokoh, aksen data. Normalisasi lalu simpan di `sfx/norm/` dan commit.
3. **Video lebih kaya**: 6–7 menit dengan lebih banyak adegan dan contoh; Short sampai 55 detik dengan 6–7 adegan.
4. **Jingle/intro pendek Kamasastra** (sekali saja, ±900) bila belum ada di `sfx/norm/`.
   Catatan harga (cek 2 Des 2026): efek suara `eleven_text_to_sound_v2` = ±17 kredit/efek (estimate_only menampilkan 55, tagihan nyata 17). Musik `eleven_music_v1`/`v2_5` = estimasi 1.650 kredit per generasi; pakai `estimate_only` dulu dan jadwalkan di hari dengan anggaran bebas cukup.
   Efek di `sfx/norm/` (2 Des): + buzzer (salah), tick (jam), bricks (tumpukan bata).
   Efek baru (3 Des): kiss (cium kartun), ape (simpanse), ew (penonton jijik), clay (menulis di tanah liat), harp (glissando romantis), germ (mikroba lucu). Gain sudah terdaftar di `mix_sfx.py`.
   Efek baru (4 Des): oud (petikan oud Timur Tengah), gasp (penonton terkejut), counter (angka berputar + ding, 2,6 dtk), slurp (minum pakai sedotan), squish (mikroba lucu berlipat), sparkle (kilau penemuan).
   Efek baru (6 Des): parrot (beo), sword (pedang beradu), press (mesin cetak tua), whisper (bisik-bisik), gavel (palu hakim).
   Efek baru (7 Des): bell (lonceng kuil), splash (cipratan air), mri (scanner MRI), zap (neuron menyala).
   Efek baru (8 Des): notif (ping chat), heartfast (jantung berdebar cepat), creak (jembatan gantung), flutter (kepak kupu-kupu), yawn (menguap).
   Efek baru (9 Des): hug (gesekan kain berpelukan), sigh (hembusan napas lega), sheets (gelisah di kasur).
   Efek baru (10 Des): typing (mengetik di ponsel), swipe (geser layar), crack (hati retak kartun, 3 dtk — cocok untuk video #10 patah hati).
   Efek baru (11 Des, ±8 kredit/efek — lebih murah dari catatan lama): pills (botol obat dikocok), monitor (bip monitor jantung), rain (hujan di jendela), tear (foto dirobek), ouch (sengatan kartun "aduh"). Semua ±1 dtk kecuali ouch 3 dtk; untuk video #10 patah hati.
   **Musik latar khusus (12 Des): `sfx/norm/musik-sejarah.mp3`** (90 dtk, gamelan bonang/saron + gitar akustik + string, hangat-ingin tahu; `eleven_music_v2_5`, tagihan 450). Untuk video #11 sejarah pernikahan, Maraton #1/#2 dan tema budaya/sejarah. Node "Instrumental: Off" → dengarkan sekilas sebelum dipakai.
   **Musik latar khusus (11 Des): `sfx/norm/musik-patah-hati.mp3`** (90 dtk, piano + cello + denyut pelan, bangkit penuh harapan di 30 dtk akhir; `eleven_music_v2_5`, estimasi 825, tagihan nyata 450). Untuk video #10 patah hati & Short move on. Node menunjukkan "Instrumental: Off" → dengarkan sekilas sebelum dipakai.
   **Musik latar khusus (10 Des): `sfx/norm/musik-limerence.mp3`** (90 dtk, piano + pizzicato + denyut, gelisah-lembut; tagihan 900). Untuk tema obsesi/crush/rindu. Pakai `MUSIC=musik-limerence.mp3`. Catatan: node musik ElevenLabs menunjukkan "Instrumental: Off, Lyrics: auto" walau prompt "no vocals" — dengarkan sebelum dipakai ulang.
   **Musik latar khusus (9 Des): `sfx/norm/musik-tenang.mp3`** (60 dtk, piano lembut + kotak musik + pad, instrumental — sudah dicek transkripsi: tanpa lirik; tagihan 900). Untuk tema pelukan, tidur, keintiman tenang. Pakai `MUSIC=musik-tenang.mp3`.
   **Peringatan (9 Des):** `creative_transcribe_audio` (scribe) estimasi 20 tapi tagihan nyata 330 kredit untuk 60 dtk musik. Jangan dipakai untuk cek lirik; cukup tulis "no vocals, instrumental" di prompt.
   **Musik latar khusus (8 Des): `sfx/norm/musik-kimia.mp3`** (90 dtk, piano + pizzicato + celesta, untuk video #8 Kimia Jatuh Cinta & tema sains-cinta; tagihan nyata 900, estimasi 1.650). Pakai `MUSIC=musik-kimia.mp3`.
   **Musik latar khusus (7 Des): `sfx/norm/musik-cinta.mp3`** (90 dtk, pizzicato + marimba + denyut, untuk video #8 Kimia Jatuh Cinta & Short tema cinta-otak; tagihan nyata 900). Pakai dengan `MUSIC=musik-cinta.mp3 python3 mix_sfx.py …` (bawaan: musik-loop.mp3).
   **Jingle sudah ada (6 Des): `sfx/norm/jingle.wav`** (6 dtk, gamelan + sitar, instrumental; `eleven_music_v2_5`, estimasi 1.650 tapi tagihan nyata ±900). Pakai sebagai cue `jingle` di adegan hook/judul (gain −19, di bawah narasi). Jangan buat jingle lagi.
   Catatan harga musik (6 Des): estimasi `eleven_music_v2_5` 1.650, tagihan nyata ±900 untuk 6 dtk → musik latar video panjang kemungkinan lebih murah dari estimasi.
   Tips: `creative_get_generations` memberi URL unduhan lebih ringkas daripada `creative_get_flow_run_status`.
Menjelang tanggal reset, anggaran bebas tersisa boleh dipakai seluruhnya. Jangan membuat ulang suara yang sudah ada; jangan memakai foto/AI realistis (kartun saja).

## Perbaikan teknis render (8 Des 2026)
- Tombol "▶ Putar dengan suara" sempat terekam di frame awal (terlihat di Short dengan LEAD=0,05). `render.py` kini menyembunyikannya segera setelah halaman dimuat. Tetap cek frame t=0 setiap kali: `ffmpeg -ss 0 -i FINAL.mp4 -frames:v 1 cek.png`; bila masih tampak, potong 0,1 dtk awal (`ffmpeg -ss 0.1 …`, video+audio ikut terpotong sehingga tetap sinkron).
- `mux.py`: jeda negatif dijepit ke 0 (adegan 1 bisa bernilai −10 ms saat delta ≠ rata-rata).
- Video panjang: pakai LEAD=0.15 di mux & mix_sfx (suara hampir langsung, sesuai aturan hook 15 dtk).
- Ruang layar akhir: tambah 8 dtk dengan `ffmpeg -i vo.mp4 -vf tpad=stop_mode=clone:stop_duration=8 -af apad=pad_dur=8 … vo_pad.mp4`, lalu jalankan mix_sfx pada vo_pad.mp4 (musik ikut menutup).
- `short_build.sh <folder> <NAMA> "<h1>" [musik]`: render + kalibrasi + mux + mix Short sekali jalan (LEAD 0,05).
- Short > 40 dtk setelah mix (625 karakter ≈ 43 dtk): percepat FINAL 1,08× (`setpts=PTS/1.08`, `atempo=1.08`, libx264 CRF 20) → ±40 dtk. Lebih baik: batasi narasi ±570 karakter.
- Pratinjau adegan cepat tanpa render: `node shot.js` dengan `__player.go(k)` (hash `#xN` tidak bekerja di halaman --noaudio). `card(x,y)` = pojok kiri-atas, lebar 210 × tinggi 54; jaga y ≤ 320.
- Narasi dipercepat dengan `ffmpeg -af atempo=1.1` (Short) / `1.08` (video) dari `raw/` ke `audio/` (raw/ tidak di-commit).

## Perbaikan hook & topik (keputusan pemilik 7 Des 2026 — berdasarkan data 24 Nov–6 Des)
Data: ±60% views dari iklan; dari 100 orang yang melihat Short hanya ±35 benar-benar menonton (banyak geser di detik awal). Short topik "kamu & pasanganmu" (kritik vs keluhan 74%, kalimat penyelamat 59%, 69% pertengkaran 59%, contempt 57%) jauh mengalahkan trivia/sejarah (ciuman bakteri 34%, bahasa cinta 32%, ciuman tertua 43%). Video panjang: #5 konflik 35%, #4 setia 29%, #6 ciuman 19%.

**Short — hook di detik nol:**
- Suara mulai di frame pertama: render Short lalu mux DAN mix_sfx dengan `LEAD=0.05` (bukan 0,6; nilai harus sama di kedua perintah).
- Kalimat pertama = tantangan/pertanyaan langsung ke penonton ("Kalau pasanganmu sering bilang ini, hati-hati…", "Kamu pernah…?"). Dilarang membuka dengan salam, perkenalan, atau "tahukah kamu".
- Judul di kepala layar (`--head` h1) = kalimat hook (bukan label topik); adegan 1 sudah berisi visual paling mencolok (angka besar/konflik), tanpa jeda.
- Durasi 30–40 detik (4–5 adegan); payoff di adegan terakhir sebelum CTA; CTA ≤ 4 detik.

**Komposisi topik (Short & video):** ±60% "kamu & pasanganmu" (konflik, cemburu, komunikasi, tanda bahaya, kebiasaan, keintiman emosional) dan ±40% budaya/sejarah/sains — yang terakhir WAJIB dibingkai relevan ke penonton ("Kenapa KAMU…", "Ternyata kebiasaanmu…"), bukan trivia murni.

**Video panjang:** 15 detik pertama = cuplikan temuan paling mengejutkan + janji isi; tanpa perkenalan panjang; durasi 4–5 menit, tempo cepat (adegan ≤ 10 detik); pertanyaan menggantung di ±40% & ±70%.

**Judul:** sapa penonton ("kamu/pasanganmu"), angka/kontras, ≤ 60 karakter; hindari judul yang terdengar seperti pelajaran sejarah.

## Strategi pertumbuhan (wajib sejak 1 Des 2026)
Data 1 Okt–30 Nov: video panjang ±17 views/hari, rata-rata ditonton 1:40, total jam tayang memenuhi syarat ±5,7 jam. Target monetisasi (mulai 1 Feb 2027): 1.000 subscriber + 8.000 jam tayang video panjang/365 hari ≈ ±800 views video panjang/hari. Jam tayang video panjang adalah prioritas utama.

1. **Retensi (lama tonton)**
   - 30 detik pertama = hook: buka dengan klaim/angka paling mengejutkan + pertanyaan yang baru dijawab di akhir. Tanpa salam panjang; perkenalan Si Lontar maksimal 1 kalimat.
   - Janji isi di adegan 2 ("di akhir video kamu akan tahu …").
   - "Pertanyaan menggantung" di sekitar 40% dan 70% durasi (mis. "tapi ada satu temuan yang lebih aneh…").
   - Adegan rata-rata ≤ 12 detik; tiap adegan punya gerakan/perubahan visual; hindari dua adegan teks berturut-turut.
   - Ajakan subscribe di pertengahan, singkat; adegan pustaka & komentar di akhir dipadatkan.
2. **Judul & thumbnail berbasis riset kata kunci**
   - Untuk setiap video panjang: `vidiq_keyword_research` (mode research, bahasa Indonesia; 5 kredit) dengan 1 frasa inti topik. Pilih kata kunci dengan volume terbaik dan kompetisi wajar; masukkan ke 40 karakter pertama judul, kalimat pertama deskripsi, dan tag.
   - Judul tetap provokatif tapi akurat; thumbnail maksimal 3–4 kata, berbeda dari judul (saling melengkapi).
   - Anggaran vidIQ: maks ±70 kredit/bulan untuk riset kata kunci; sisakan sisanya untuk analitik.
3. **Short mengarah ke video panjang**
   - Setiap Short menyebut dan memancing video panjang terkait (adegan CTA: "versi lengkapnya: <judul video>").
   - Deskripsi Short: baris pertama berisi link video panjang terkait.
   - **Video terkait (Related video)** di Short tidak bisa diatur lewat vidIQ: di ringkasan harian, tulis instruksi untuk pemilik: "YouTube Studio → Short <judul> → Detail → Video terkait → pilih <judul video panjang>".
4. **Rantai tontonan (sesi)**
   - Narasi penutup video panjang menyebut video berikutnya/terkait secara spesifik.
   - Deskripsi video panjang memuat link 2 video terkait + playlist.
   - Playlist bertema (dibuat pemilik sekali di Studio): *Budaya & Kesetiaan*, *Cinta & Otak*, *Rahasia Pasangan Awet*, *Naskah & Sejarah Asmara*, *Kamasastra Shorts*. Sebutkan di ringkasan harian ke playlist mana video baru masuk.
   - **Layar akhir (end screen)** tidak bisa diatur lewat vidIQ: video panjang menyisakan 15–20 detik penutup dengan area kosong untuk layar akhir; di ringkasan harian, tulis instruksi untuk pemilik: "Studio → Editor → Layar akhir → Impor dari video → (video sebelumnya)" atau pilih 1 video + tombol subscribe.

## Arsip & video maraton bulanan (disepakati 30 Nov 2026)
**Arsip:** setiap video panjang final juga disimpan di branch **arsip** (tidak pernah di-force-push; tambah commit biasa):
```bash
cd /tmp && rm -rf ar && git clone --depth 1 -b arsip https://github.com/ortusgit/rogul ar
cp <FINAL.mp4> /tmp/ar/videoNN-<slug>.mp4 && cd /tmp/ar && git add -A && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "Arsip video #NN" && git -c push.negotiate=true push origin arsip
```
(Batas GitHub 100 MB per file: bila lebih, encode ulang CRF 23 sebelum diarsipkan.)

**Maraton bulanan (30–45 menit, hampir tanpa kredit):** gabungan 5–7 video panjang setema dari branch arsip.
- Tambahkan nilai baru agar bukan sekadar daur ulang: adegan pembuka baru (±30 detik, alur cerita maraton), jembatan pendek antarbagian (±10–15 detik: "tadi kita tahu…, sekarang…"), dan penutup ringkasan + pertanyaan komentar. Narasi baru saja yang memakai kredit (±1.000–1.500 total).
- Buang adegan subscribe/pustaka/komentar dari tiap bagian bila perlu (potong dengan ffmpeg), satukan daftar pustaka di deskripsi.
- Samakan resolusi 1920×1080, 30 fps, loudness −14 LUFS; gabung dengan ffmpeg concat (encode ulang).
- Deskripsi wajib berisi bab (timestamp tiap bagian) + link video aslinya; thumbnail khusus "MARATON".
- Tayang di hari tanpa video panjang (hari itu = 2 Short + 1 maraton = 3 upload), jam 17.00 WIB.

## Anggaran vidIQ (keputusan pemilik 30 Nov 2026: kredit vidIQ dimaksimalkan untuk analitik & riset)
Saldo 150 kredit/bulan (reset ±tanggal 26, 14.44 WIB). Upload & draf gratis. Cek `vidiq_balance` tiap pagi. Hitung: **anggaran bebas = saldo − (5 × sisa video panjang sampai reset) − penyangga 5**, lalu pakai sesuai jadwal berikut (5 kredit per panggilan kecuali disebut lain; cek biaya di deskripsi tool sebelum memakai tool baru; hindari laporan yang butuh ekstensi browser):
- **Setiap video panjang:** `vidiq_keyword_research` (wajib, 5).
- **Setiap Senin — Laporan mingguan ke pemilik (maks ±10, dipangkas atas persetujuan pemilik 4 Des 2026):** `vidiq_channel_analytics` report `top_videos` (7 hari) + satu laporan bergantian: Senin 7 Des, 21 Des, … = `traffic_sources` (7 hari); Senin 14 Des, 28 Des, … = `audience_retention` untuk video panjang terbaik minggu lalu (kurva retensi tiap 2 minggu). Kirim ringkasan + 3 rekomendasi konkret di ringkasan harian, dan terapkan pelajarannya (titik penonton pergi → perbaiki pola naskah) di PIPELINE/kalender.
- **Setiap Kamis — Ide topik (±5–10):** `vidiq_keyword_research` mode `rising` (niche: hubungan, psikologi cinta, sejarah seksualitas) atau `vidiq_outliers` di niche edukasi relasi; masukkan 2–3 topik terbaik ke cadangan CALENDAR.
- **Sisa anggaran (hari lain):** kurva retensi (`audience_retention`) video panjang terbaru atau `shorts_vs_longform_split`, untuk memantau dampak strategi retensi.
- 3 hari sebelum reset: habiskan sisa saldo untuk analitik tambahan yang paling berguna (mis. retensi beberapa video sekaligus, riset kata kunci topik bulan depan).

## 7. Setelah selesai
- Video panjang: arsipkan file final ke branch `arsip` (lihat bagian Arsip).
- Centang topik di `CALENDAR.md`, isi link YouTube, commit & push ke `main`.
- Simpan naskah ke project "Konten Youtube": `claude/naskah-voice-over-<topik>.md`.
