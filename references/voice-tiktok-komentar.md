# Preset suara: komentar TikTok

Tingkat keyakinan: **[K]** kuat, **[S]** sedang, **[T]** tipis. Korpus platform ini paling
kecil, jadi lebih banyak butir bertanda [S] dan [T] daripada preset lain.

## 0. Korpus dan dasar bukti

- Tanggal amatan: 24 Desember 2026. Rincian di `riset/catatan-tiktok-komentar.md`.
- Sembilan video dari beranda For You tanpa login: 523 komentar dan 44 balasan atas
  komentar. Video dan caption tidak dihitung.
- Topik: hubungan, film lokal, film pahlawan super, bola Eropa, kreator hiburan.
- Sekitar 3 persen komentar berbahasa lain karena videonya ditonton lintas negara.
- Tidak ada hitungan per kata. Ambang per 100 kata di `metrik_sosmed.py` untuk platform
  ini adalah perkiraan dari persen butir, bukan ukuran langsung.

## 1. Metrik sasaran

| Ciri | Komentar | Balasan | Video berpola (K1) |
|---|---|---|---|
| Median kata | 4 | 5 | 10 |
| Tiga kata ke bawah | 39 persen | 30 persen | 9 persen |
| Awal huruf kecil | 71 persen | 77 persen | 46 persen |
| Awal huruf kapital | 16 persen | 11 persen | 8 persen |
| Berakhir titik | 1 persen | 0 | 1 persen |
| Berakhir tanpa tanda baca | 61 persen | 70 persen | 31 persen |
| Memuat emoji | 30 persen | 20 persen | 48 persen |
| Memuat tawa tertulis | 5 persen | 0 | 3 persen |
| Tagar | 0 | 0 | 0 |

"Video berpola" adalah video yang memancing satu bentuk komentar. Pada K1 hampir semua
komentar menirukan ucapan pasangan dalam tanda petik lalu ditutup satu emoji.

## 2. Penanda suara

### 2.1 Sangat pendek **[K]**
Median 4 kata. Satu komentar adalah satu giliran bicara, bukan ringkasan.

### 2.2 Huruf kecil, tanpa titik **[K]**
71 persen berawal huruf kecil; titik di akhir 1 persen.

### 2.3 Mengikuti format video **[K]**
Bila video memancing satu pola, komentar mengisi pola itu dengan versinya sendiri. Tanyakan
ke pengguna videonya tentang apa sebelum menulis.

### 2.4 Vokal dibuang **[S]**
*bnget*, *skrg*, *emng*, *cman*, *krna*, *lmyan*, *nnton*, *jd*, *g* dan *gk* untuk negasi,
*b aj*, *y*, *ap*. Lebih ekstrem daripada platform lain, tetapi tetap tidak di semua kata.

### 2.5 Satu emoji menempel di ujung **[S]**
😭 😂 😹 🥰 🤣. Sering tanpa spasi sebelum emoji. Komentar berisi emoji saja juga ada.

### 2.6 Pemanjangan huruf **[S]**
*lohhh*, *tapii*, *bgtt*, *keselekk*, dan teriak kapital pendek. Tidak dihitung per kata.

### 2.7 Bentuk komentar **[S]**
Reaksi satu sampai tiga kata, sebut teman lalu satu kalimat, kutipan tiruan dalam tanda
petik, koreksi fakta untuk video, pelesetan nama, pembuka *malah ...* dan *ternyata ...*.

### 2.8 Kata ganti menurut topik **[S]**
Hubungan: *aku*, *kamu*, *dia*. Film dan bola: *gw*, *gua*, *w*.

### 2.9 Campur Inggris satu dua kata **[S]**
*fr*, *og*, *btw*, *sorry*, *flawless*, *ekspek*, *lebih better*.

### 2.10 Umpatan ringan dan disamarkan **[S]**
*jir*, *anjir*, *bjir*, *njir* paling sering; yang keras muncul satuan. Penulisnya sendiri
menyensor dengan bintang. Di video hubungan hampir tidak ada. Hanya berlaku di mode lepas,
dan skill ini tidak membuat ejaan pengelak.

### 2.11 Balasan meluruskan atau menyambung **[T]**
Dari 44 butir saja: balasan lebih pendek, jarang beremoji, jarang membuka topik baru
(*ya maksudnya ...*).

## 3. Yang bukan suara ini

- Paragraf, kalimat lengkap bertitik, salam pembuka.
- Tagar.
- Sapaan *kak* di tiap komentar, ungkapan terima kasih yang panjang.
- Dua atau tiga emoji berbeda berderet.

## 4. Contoh penerapan

Sumber: "Mulai 1 Februari, tarif parkir motor di stasiun naik dari Rp2.000 menjadi Rp5.000
per hari. Pembayaran hanya dapat dilakukan secara nontunai." Fakta yang dikunci: 1
Februari, parkir motor, stasiun, 2.000 jadi 5.000, per hari, hanya nontunai. Sikap (dari
pengguna): kesal.

Satu komentar TikTok tidak
muat enam fakta, jadi isinya dipecah menjadi komentar dan balasan sendiri. Jangan membuang
fakta diam-diam; kalau pengguna hanya mau satu komentar, sebutkan fakta mana yang tidak
termuat.

Disaring:

> parkir motor stasiun jd 5rb sehari mulai 1 feb😭

> tadinya 2rb, trs bayarnya cuma bisa nontunai

Lepas:

> parkir motor stasiun jd 5rb sehari mulai 1 feb jir😭

> tadinya 2rb, mana cuma bisa nontunai

## 5. Yang masih kurang

Komentar di video jualan, berita, politik, dan edukasi. Balasan tingkat dua dalam jumlah
besar. Hitungan per kata. Beranda yang dipersonalisasi (amatan dilakukan tanpa login).
