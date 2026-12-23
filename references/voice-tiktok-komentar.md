# Preset suara: komentar TikTok

Tingkat keyakinan: **[K]** kuat, **[S]** sedang, **[T]** tipis. Setelah pendalaman
korpusnya 3.192 butir dan sudah dihitung per kata. Tanda [S] yang tersisa berarti bentuknya
teramati berulang tetapi tidak dihitung.

## 0. Korpus dan dasar bukti

- Tanggal amatan: 24 Desember 2026. Rincian di `riset/catatan-tiktok-komentar.md`.
- Sembilan video dari beranda For You tanpa login: 523 komentar dan 44 balasan atas
  komentar. Video dan caption tidak dihitung.
- Pendalaman (sesi kedua): 27 video lagi, tetap tanpa login supaya berandanya memuat yang
  sedang ramai di Indonesia dan bukan selera satu akun. 2.110 komentar, 515 balasan,
  18.891 kata.
- Topik: hubungan, film lokal, film pahlawan super, bola Eropa, kreator hiburan.
  Pendalaman menambah kampus, makanan, nasihat, politik, afiliasi, gim, horor, teknik.
- Sekitar 3 persen komentar berbahasa lain karena videonya ditonton lintas negara.
- Hitungan per kata ada sejak pendalaman, jadi ambang per 100 kata di `metrik_sosmed.py`
  untuk platform ini sekarang ukuran langsung.

## 1. Metrik sasaran

| Ciri | Komentar | Balasan | Video berpola (K1) | Komentar (pendalaman) | Balasan (pendalaman) |
|---|---|---|---|---|---|
| Jumlah butir | 351 | 44 | 172 | 2.110 | 515 |
| Median kata | 4 | 5 | 10 | 6 | 4 |
| Tiga kata ke bawah | 39 persen | 30 persen | 9 persen | 25 | 43 |
| Awal huruf kecil | 71 persen | 77 persen | 46 persen | 75 | 77 |
| Awal huruf kapital | 16 persen | 11 persen | 8 persen | 19 | 15 |
| Berakhir titik | 1 persen | 0 | 1 persen | 1 | 2 |
| Berakhir tanpa tanda baca | 61 persen | 70 persen | 31 persen | 56 | 64 |
| Berakhir emoji | 27 persen | - | - | 32 | 26 |
| Memuat emoji | 30 persen | 20 persen | 48 persen | 35 | 28 |
| Emoji per 100 kata | - | - | - | 8,1 | 5,2 |
| Memuat tawa tertulis | 5 persen | 0 | 3 persen | 4 | 7 |
| Kata dipanjangkan per 100 kata | - | - | - | 1,65 | 0,92 |
| Tagar | 0 | 0 | 0 | 0 | 0 |

Pendalaman lain: partikel 4,1 per 100 kata; rasio singkatan (enam pasangan) 31 persen;
umpatan 6,4 per 1.000 kata, yang keras 1,3.

"Video berpola" adalah video yang memancing satu bentuk komentar. Pada K1 hampir semua
komentar menirukan ucapan pasangan dalam tanda petik lalu ditutup satu emoji.

## 2. Penanda suara

### 2.1 Pendek, balasan lebih pendek lagi **[K]**
Komentar median 4 sampai 6 kata; tiga perempatnya delapan kata ke bawah. Balasan atas
komentar median 4 kata dan 43 persennya tiga kata ke bawah. Video yang mengajak bercerita
menarik komentar satu kalimat penuh. Satu komentar adalah satu giliran bicara, bukan
ringkasan.

### 2.2 Huruf kecil, tanpa titik **[K]**
71 sampai 75 persen berawal huruf kecil; titik di akhir 1 sampai 2 persen.

### 2.3 Mengikuti format video **[K]**
Bila video memancing satu pola, komentar mengisi pola itu dengan versinya sendiri. Tanyakan
ke pengguna videonya tentang apa sebelum menulis.

### 2.4 Ejaan singkat beragam, tetapi tidak lebih padat **[K]**
*bngt*, *bnget*, *lgi*, *tpi*, *jdi*, *skrng*, *jga*, *nntn*, *g* dan *gk* untuk negasi,
*b aj*, *y*, *ap*. Ragam ejaannya lebih banyak daripada platform lain, tetapi kepadatannya
tidak: rasio singkatan 31 persen, setara Facebook, dan *tapi* (104) jauh di atas *tp* dan
*tpi* (31). Satu atau dua kata disingkat per komentar sudah cukup.

### 2.5 Satu emoji menempel di ujung **[S]**
😭 jauh di depan (hampir sepertiga dari seluruh emoji), lalu 🗿 😂 🤣 😹. Sering tanpa spasi
sebelum emoji. Sepertiga komentar ditutup emoji; 5 persen balasan berisi emoji saja.

### 2.6 Pemanjangan huruf **[S]**
*lohhh*, *tapii*, *bgtt*, *keselekk*, dan teriak kapital pendek (4 persen komentar). 1,65
kata per 100 kata di komentar, 0,92 di balasan.

### 2.7 Bentuk komentar **[S]**
Reaksi satu sampai tiga kata, sebut teman lalu satu kalimat, kutipan tiruan dalam tanda
petik, koreksi fakta untuk video, pelesetan nama, pembuka *malah ...* dan *ternyata ...*.

### 2.8 Kata ganti menurut topik **[S]**
Hubungan: *aku*, *kamu*, *dia*. Film dan bola: *gw*, *gua*, *w*. Di korpus pendalaman
keluarga *gw/gua/gue* (390) tiga kali *aku* (132). Sapaan ke kreator: *kak*, di akhir
kalimat.

### 2.9 Campur Inggris satu dua kata **[S]**
*fr*, *og*, *btw*, *sorry*, *flawless*, *ekspek*, *lebih better*.

### 2.10 Umpatan ringan dan disamarkan **[S]**
*jir*, *anjir*, *bjir*, *njir* paling sering (6,4 umpatan per 1.000 kata; yang keras 1,3). Penulisnya sendiri
menyensor dengan bintang. Di video hubungan hampir tidak ada. Hanya berlaku di mode lepas,
dan skill ini tidak membuat ejaan pengelak.

### 2.11 Balasan meluruskan atau menyambung **[K]**
Dari 515 butir pendalaman: balasan lebih pendek (43 persen tiga kata ke bawah), lebih jarang beremoji
(28 persen banding 35), lebih sering memuat tawa tertulis (7 persen banding 4), dan jarang
membuka topik baru (*ya maksudnya ...*). Balasan satu kata berkapital (*WKWKWKWK*) wajar.

### 2.12 Bentuk baru dari pendalaman **[S]**
- *izin ...* lalu 🙏 (izin ambil, izin simpan) di konten yang bisa dipakai ulang.
- *tertampar* dan *pas lagi di fase ini* di video nasihat.
- Pembanding *X>>>Y*; tebakan *... gak sih?*; andai-andai *when ya ...*.
- Kata ulang dengan tanda petik ganda (*orang"*) atau angka dua kecil (*abu²*).
- 🗿 untuk nada datar, sekarang emoji kedua terbanyak.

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

Komentar di video jualan dan siaran langsung. Rentang antarvideo: pendalaman menyimpan
angka gabungan saja. Beranda yang dipersonalisasi sengaja tidak dipakai.
