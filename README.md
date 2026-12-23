# Warganetizer

Skill untuk menulis ulang teks apa pun menjadi bahasa warganet Indonesia yang sebenarnya.
Tinggal panggil dan tempel teksnya: tanpa menyebut platform, hasilnya gaya campuran yang
wajar di mana pun. Bisa juga khusus balasan Threads, balasan X, komentar grup Facebook,
atau komentar TikTok. Isi dan faktanya tidak berubah; yang berubah cara bicaranya.

| Perintah | Hasil |
|---|---|
| `/warganetizer` | Gaya campuran, tanpa umpatan. Platform dan mode boleh disebut |
| `/warganetizer-filter` | Langsung proses: gaya campuran, tanpa umpatan |
| `/warganetizer-unfiltered` | Langsung proses: gaya campuran, umpatan umum boleh |

```
Sumber   : Mulai 1 Februari, tarif parkir motor di stasiun naik dari Rp2.000 menjadi
           Rp5.000 per hari. Pembayaran hanya dapat dilakukan secara nontunai.
Sikap    : kesal (disebut pengguna; tanpa itu hasilnya netral)

Campuran : Parkir motor di stasiun mulai 1 Feb jadi 5rb sehari, tadinya 2rb. Bayarnya
           cuma bisa nontunai pula 😭

Threads  : Parkir motor di stasiun mulai 1 Feb jadi 5rb sehari, tadinya 2rb. Bayarnya
           cuma bisa nontunai pula 😭

X        : parkir motor di stasiun mulai 1 feb jadi 5rb per hari, dari 2rb. mana bayarnya
           cuma bisa nontunai

Facebook : Per 1 Februari parkir motor di stasiun jadi 5rb sehari, sebelumnya 2rb.
           Bayarnya juga cuma bisa nontunai 😂

TikTok   : parkir motor stasiun jd 5rb sehari mulai 1 feb😭
           tadinya 2rb, trs bayarnya cuma bisa nontunai
```

## Dua mode

| Mode | Isi |
|---|---|
| **disaring** (bawaan) | Tanpa umpatan dan kata kasar, termasuk *jir* dan *anjir*. Tetap boleh kesal, kaget, dan menyindir |
| **lepas** | Umpatan umum boleh, sesuai frekuensi yang teramati: paling banyak satu per post, dan kebanyakan post tetap tanpa umpatan |

Di kedua mode tidak ada hinaan atas suku, agama, ras, golongan, disabilitas, gender, atau
orientasi, dan tidak ada makian yang diarahkan ke orang. Rinciannya di
[`references/saringan.md`](references/saringan.md).

## Penting: ini bukan alat pendengung

Skill ini membantu satu orang menulis dengan suaranya sendiri. Ia tidak dipakai untuk
membuat banyak komentar seolah-olah dari orang yang berbeda, ulasan atau testimoni palsu,
atau teks yang menirukan orang tertentu. Ia juga tidak dibuat untuk lolos detektor AI atau
saringan platform, dan tidak menjanjikannya.

## Dari mana angkanya

Semua preset dan ambang berasal dari amatan langsung lewat peramban pada 24 Desember 2026:

| Platform | Yang dibaca | Jumlah |
|---|---|---|
| X | balasan di 26 utas ramai dan 13 pencarian, lalu pencarian bertanggal 2026 | sekitar 3.200 post, ditambah 679 post bertanggal |
| Threads | balasan di 56 utas dan halaman, 12 klaster topik | sekitar 4.610 butir |
| Facebook Groups | 25 grup publik | 3.847 komentar dan 1.871 balasan |
| TikTok | komentar dan balasan di 36 video dari beranda tanpa login | 3.192 butir |

Risetnya dua putaran. Putaran kedua (versi 0.2.0) membaca korpus yang sama sekali baru:
grup Facebook lain yang ditemukan lewat deret "Related groups", video TikTok lain, utas
Threads di topik lain, dan post X yang tanggalnya diperiksa satu per satu. Angka bentuk
(panjang, huruf awal, titik, emoji) terulang dengan selisih beberapa poin saja, dan itu
dasar keyakinan presetnya. Yang tidak terulang dikoreksi, misalnya dugaan bahwa komentar
TikTok paling banyak singkatan.

Yang disimpan di repo hanya angka agregat, daftar penanda, dan contoh yang disusun sendiri
mengikuti pola. Tidak ada nama akun, tautan, atau salinan post orang. Cara ambil sampel,
tabel angka, dan keterbatasannya ada di folder [`riset/`](riset/).

Tiga temuan yang paling mengubah cara skill ini menulis:

1. **Huruf kecil semua bukan ciri umum.** Dua pertiga balasan Threads dan lebih dari
   separuh balasan X diawali huruf kapital, karena papan ketik ponsel mengkapitalkan
   otomatis. Yang dominan huruf kecil hanya komentar TikTok dan balasan atas komentar di
   Facebook.
2. **Bentuk lengkap masih menang.** *udah*, *tapi*, *jadi*, *kalo*, dan *orang* lebih
   sering daripada *udh*, *tp*, *jd*, *klo*, dan *org* di semua platform. Satu-satunya
   singkatan yang mengalahkan bentuk lengkapnya adalah *yg*.
3. **Tiap platform punya emoji dan sapaannya sendiri.** 😭 dan *kak* di Threads, 😭 dan
   *lu* di X, 😂 🗿 dan *bang* di Facebook.

## Isi repo

| Jalur | Isi |
|---|---|
| `SKILL.md` | Aturan dan alur kerja delapan langkah |
| `references/voice-*.md` | Preset suara: umum (campuran), empat platform, dan kerangka preset pribadi |
| `skills/` | Dua perintah langsung: `warganetizer-filter` dan `warganetizer-unfiltered` |
| `references/kamus-gaul.md` | Leksikon dengan hitungan per platform |
| `references/id-sosmed-tells.md` | Katalog pola teks yang pura-pura warganet, plus daftar yang bukan tanda mesin |
| `references/saringan.md` | Dua mode dan daftar terlarang |
| `scripts/metrik_sosmed.py` | Pengukur gaya, hanya pustaka standar Python |
| `riset/` | Catatan amatan per platform |
| `portable/` | Versi portabel untuk ChatGPT dan Gemini |

## Pemasangan

Skill ini dibuat untuk Claude lebih dulu, lalu dikemas ulang untuk agen dan chatbot lain.

**Cara tercepat:** unduh paket yang sudah jadi dari
[halaman rilis](https://github.com/dipqi/warganetizer/releases/latest), lalu ikuti
bagian untuk AI yang kamu pakai di bawah.

Untuk membangun sendiri, semua paket dibangkitkan dari sumber yang sama dengan satu
perintah dari akar repo:

```bash
python portable/buat_paket.py
```

Hasilnya ada di `portable/dist/`:

| Dipakai di | Paket | Skrip metrik |
|---|---|---|
| **Claude** (web, desktop, HP) | `warganetizer.skill` | Jalan bila eksekusi kode aktif |
| **Claude**, perintah langsung | `warganetizer-filter.skill` dan `warganetizer-unfiltered.skill` | Jalan bila eksekusi kode aktif |
| **Claude Code** dan Claude Agent SDK | folder `skill/warganetizer/`, `skill/warganetizer-filter/`, `skill/warganetizer-unfiltered/` | Jalan |
| Agen lain berformat Agent Skills | folder `skill/warganetizer/` | Bergantung agennya |
| ChatGPT (Project, Custom GPT) dan Gem | `warganetizer-portable.zip` | Jalan bila alat Python tersedia |
| Aplikasi Gemini (skill) | `warganetizer-gemini-skill.zip` | Tidak disertakan |
| AI lain apa pun | `warganetizer-satu-berkas.md` | Tidak disertakan |

### Claude (utama)

**Claude di web, desktop, dan HP.** Unggah `warganetizer.skill` lewat pengaturan
Skills. Berkas itu arsip ZIP dengan folder `warganetizer/` di akarnya; bila
pengunggah menolak ekstensi `.skill`, ganti namanya menjadi `.zip` tanpa mengubah isinya.

**Claude Code, lewat plugin.** Repo ini juga berlaku sebagai marketplace plugin. Jalankan
dua perintah ini di dalam Claude Code:

```
/plugin marketplace add dipqi/warganetizer
/plugin install warganetizer@dipqi
```

Di Claude Code 2.1.275 atau lebih baru, cukup satu perintah:

```
/plugin install warganetizer --marketplace dipqi/warganetizer
```

Plugin ini memuat tiga skill: `warganetizer:warganetizer`,
`warganetizer:warganetizer-filter`, dan `warganetizer:warganetizer-unfiltered`. Lewat
plugin, nama perintahnya memakai awalan itu. Supaya bisa mengetik `/warganetizer-filter`
dan `/warganetizer-unfiltered` persis begitu, pasang keduanya sebagai skill pribadi
(bagian "Dua perintah langsung" di bawah).

Manifesnya ada di `.claude-plugin/` dan sudah lolos `claude plugin validate`. Pemasangan
dari folder lokal sudah dicoba dan ketiga skill terdaftar; pemasangan dari GitHub belum
diuji.

**Claude Code, tanpa plugin.** Repo ini sendiri sudah berbentuk folder skill, jadi cukup
di-clone ke direktori skill pribadi:

```bash
git clone https://github.com/dipqi/warganetizer.git ~/.claude/skills/warganetizer
```

Di Windows (PowerShell):

```powershell
git clone https://github.com/dipqi/warganetizer.git "$env:USERPROFILE\.claude\skills\warganetizer"
```

Untuk memperbarui, jalankan `git pull` di folder itu. Supaya hanya berlaku di satu
proyek, clone ke `.claude/skills/warganetizer` di dalam proyek tersebut. Bila
ingin folder yang lebih ramping, salin `portable/dist/skill/warganetizer/`
hasil `buat_paket.py`, atau ekstrak berkas `.skill` dari halaman rilis.

**Dua perintah langsung.** `/warganetizer-filter` dan `/warganetizer-unfiltered` adalah
skill tersendiri yang masing-masing sudah memuat aturan lengkap, jadi bisa dipasang tanpa
skill utama. Ekstrak `warganetizer-filter.skill` dan `warganetizer-unfiltered.skill` dari
halaman rilis (keduanya arsip ZIP) ke direktori skill pribadi, sehingga menjadi:

```
~/.claude/skills/warganetizer-filter/SKILL.md
~/.claude/skills/warganetizer-unfiltered/SKILL.md
```

Atau salin dua folder itu dari `portable/dist/skill/` sesudah menjalankan `buat_paket.py`.
Di Claude web, desktop, dan HP, unggah kedua berkas `.skill` itu lewat pengaturan Skills
seperti skill utama.

Folder skill hasil `buat_paket.py` hanya memuat yang dibaca saat bekerja: `SKILL.md`,
`references/`, `scripts/`, dan `LICENSE`. Catatan riset dan folder `portable/` tidak ikut.

Status uji per 24 Desember 2026: folder skill dijalankan dua kali oleh agen Claude yang
hanya diberi folder itu (balasan Threads mode disaring dan balasan X mode lepas). Keduanya
membaca rujukan yang benar, menjalankan skrip, dan mempertahankan semua fakta. Unggah
`.skill` ke Claude web, desktop, dan HP belum diuji.

### Agen lain yang membaca format Agent Skills

Folder yang sama bisa dipakai tanpa perubahan oleh agen yang membaca `SKILL.md`. Lokasi
yang tertulis di dokumentasi resmi masing-masing per 24 Desember 2026:

| Agen | Lokasi pribadi | Lokasi per proyek |
|---|---|---|
| Gemini CLI | `~/.gemini/skills/` atau `~/.agents/skills/` | `.gemini/skills/` atau `.agents/skills/` |
| GitHub Copilot | `~/.copilot/skills/` atau `~/.agents/skills/` | `.github/skills/`, `.claude/skills/`, atau `.agents/skills/` |

Untuk agen lain (Codex, Cursor, Antigravity, dan sebagainya), salin folder itu ke
direktori skill yang disebut dokumentasinya. Lokasi untuk agen-agen itu belum diperiksa,
dan skill ini belum diuji jalan di agen selain Claude.

### ChatGPT dan Gemini

Lihat [`portable/README.md`](portable/README.md). Kedua paket itu belum diuji pasang.

### AI lain apa pun

`warganetizer-satu-berkas.md` memuat instruksi dan semua rujukan dalam satu
berkas Markdown (sekitar 92 KB). Pakai salah satu cara:

- **Chatbot** (DeepSeek, Grok, Copilot, Meta AI, Qwen, dan lainnya): lampirkan berkas itu
  ke percakapan, lalu tulis "ikuti berkas ini" diikuti teksnya. Pesan yang diawali
  `/warganetizer-filter` atau `/warganetizer-unfiltered` langsung diproses dengan mode
  itu.
- **API atau model lokal:** jadikan isi berkas itu prompt sistem.

Di jalur ini skrip metrik tidak ikut, jadi langkah mengukur ditulis *tidak diukur*.
Model yang lebih kecil cenderung lebih sering jatuh ke kegaulan berlebihan; untuk angka
yang sebenarnya, jalankan `scripts/metrik_sosmed.py` di komputer.

## Cara memakai

Paling singkat: panggil skill dan tempel teksnya. Tidak ada yang ditanyakan balik.

```
/warganetizer Mulai 1 Februari, tarif parkir motor di stasiun naik dari Rp2.000
menjadi Rp5.000 per hari.
```

Tanpa keterangan apa pun, hasilnya gaya campuran dalam mode disaring. Gaya campuran
mengambil yang sama di keempat platform: kalimat pendek tanpa titik di akhir, bentuk
lengkap yang dominan, paling banyak satu emoji, tanpa sapaan *kak* atau *bang*. Rinciannya
di [`references/voice-umum.md`](references/voice-umum.md).

Keterangan boleh ditambahkan dalam bahasa biasa:

- "jadiin balasan Threads"
- "bikin versi X, mode lepas"
- "ini buat komentar di grup FB, balas komentar orang"
- "sikapnya kesal"
- "cek draf ini, masih kayak AI ga"

### Dua perintah langsung

| Perintah | Platform | Mode | Bertanya balik |
|---|---|---|---|
| `/warganetizer-filter` | campuran | disaring | tidak |
| `/warganetizer-unfiltered` | campuran | lepas | tidak |

Ketik perintahnya, tempel teksnya, selesai. Kalau teksnya sudah ada di percakapan, cukup
perintahnya saja. Keterangan tetap boleh diselipkan (`/warganetizer-unfiltered sikapnya
kesal: ...`), tetapi mode tidak bisa ditukar dari dalam perintah: yang satu selalu
disaring, yang satu selalu lepas.

Di ChatGPT, Gemini, dan AI lain yang tidak punya perintah garis miring, ketik saja nama
perintahnya di awal pesan; instruksi portabel mengenalinya.

### Memakai mode lepas (tanpa saringan)

Mode lepas tidak pernah aktif sendiri. Sebut di permintaan:

- "bikin versi X, mode lepas"
- "jadiin komentar grup FB, ga usah disaring, sikapnya kesal"
- "versi tanpa saringan dong"
- `/warganetizer` lalu "mode lepas, buat balasan Threads"
- `/warganetizer-unfiltered` lalu teksnya, tanpa keterangan lain

Kata yang dikenali: *mode lepas*, *tanpa saringan*, *ga usah disaring*, *unfiltered*,
*boleh kasar*. Minta "lebih gaul" atau "lebih santai" tidak mengaktifkannya; itu soal
register dan tetap dikerjakan di mode disaring. Pilihan mode berlaku untuk permintaan itu
dan revisinya, tidak terbawa ke teks berikutnya.

Yang berubah:

| | Disaring | Lepas |
|---|---|---|
| *jir*, *njir*, *anjir*, *bjir*, *anjay* | tidak | boleh |
| *anjing/ajg*, *tolol*, *goblok*, *bangsat*, dan sejenisnya | tidak | boleh, paling banyak satu per post |
| Hinaan SARA, disabilitas, gender, orientasi; makian ke orang tertentu; ancaman | tidak | tetap tidak |

Contoh dengan teks sumber di atas, platform X, sikap kesal:

```
disaring : parkir motor di stasiun mulai 1 feb jadi 5rb per hari, dari 2rb. mana bayarnya
           cuma bisa nontunai

lepas    : anjir parkir motor di stasiun mulai 1 feb jadi 5rb per hari, dari 2rb. mana
           bayarnya cuma bisa nontunai
```

Tiga hal yang perlu diketahui sebelum memakainya:

1. **Lepas artinya boleh, bukan wajib.** Di korpus kebanyakan post tidak mengumpat: 8
   persen post X dan 2,5 persen balasan Threads memuat umpatan. Jadi hasil mode lepas
   sering sama persis dengan mode disaring. Kalau memang mau ada umpatan, sebut sikapnya
   (*kesal*, *meledek*), karena teks sumber yang netral ditulis netral.
2. **Satu umpatan per post, di awal atau di akhir.** Teks yang mengumpat di tiap kalimat
   tidak terbaca sebagai warganet, melainkan sebagai orang yang berusaha terdengar kasar.
3. **Platform menentukan seberapa keras.** X paling keras: 4,9 sampai 8,0 umpatan per
   1.000 kata, dan umpatan keras di sana lebih banyak daripada keluarga *jir*. Facebook
   dan TikTok 6,3 sampai 6,5, kebanyakan keluarga *jir*. Threads 1,3 sampai 2,2, jadi mode
   lepas di Threads hampir tidak berbeda dari mode disaring.

Kalau teks sumbernya sendiri sudah kasar: mode lepas mempertahankan kata itu tanpa
menambah, mode disaring membuang katanya dan mempertahankan emosinya. Mode lepas tidak
menulis ejaan pengelak saringan platform (*njink*, sensor bintang).

Pengukur juga punya mode ini. Di mode disaring satu umpatan saja sudah membuat barisnya
PERIKSA; di mode lepas jumlahnya dibandingkan dengan plafon platform:

```bash
python scripts/metrik_sosmed.py draf.txt --platform x --mode lepas
```

### Menjalankan pengukur secara langsung

```bash
python scripts/metrik_sosmed.py draf.txt --platform threads --mode disaring
```

Pilihan `--platform`: `umum` (bawaan), `threads`, `x`, `fbgroup`, `tiktok`. Pilihan
`--mode`: `disaring`, `lepas`. Satu butir satu paragraf, dipisah baris kosong. Lulus semua baris tidak
membuktikan teksnya terdengar asli; skrip ini menangkap kegagalan yang bisa dihitung.

## Memakai suara sendiri

Preset platform menggambarkan rata-rata warganet. Untuk suara pribadi, salin
[`references/voice-template-sosmed.md`](references/voice-template-sosmed.md), isi dari 50
sampai 100 post Anda sendiri, dan simpan sebagai `references/voice-namaanda-platform.md`.
Preset pribadi menang atas preset platform.

## Batasan

- **Bahasa gaul cepat basi.** Angka bertanggal 24 Desember 2026, dan post X yang terbaca
  bertanggal Oktober 2026. Ulangi riset setelah sekitar enam bulan.
- **Korpusnya condong.** Percakapan publik, anak muda, topik ramai. Grup tertutup, grup
  ibu-ibu, grup jual beli, dan komunitas daerah belum terwakili. Grup Facebook yang
  terbaca masih condong ke laki-laki muda, walau putaran kedua menambah grup curhat,
  pemrograman, dan hobi.
- **TikTok dibaca tanpa login.** Beranda yang tidak dipersonalisasi memuat apa yang sedang
  ramai di Indonesia, bukan selera satu akun. Komentar di video jualan dan siaran langsung
  belum terwakili.
- **X membatasi pencarian.** Balasan bertanggal 2026 hanya 679 post, dan post terbaru yang
  bisa dibaca bertanggal pertengahan Oktober 2026.
- **Gaya campuran itu turunan.** Preset umum disusun dari irisan empat preset platform,
  bukan dari korpus tersendiri, dan belum dinilai penutur lain. Untuk satu platform
  tertentu, sebut platformnya.
- **Daftar slang "dugaan basi" belum ditinjau penutur asli.** Dasarnya hanya tidak
  tercatat di korpus.

## Asal-usul

Turunan dari [humanizer-indonesia](https://github.com/adhiprib/humanizer-indonesia) versi
1.7.3 karya Pribadi Mumpuni Adhi, berlisensi MIT. Yang diwarisi: kerangka delapan langkah,
gagasan preset suara dengan tingkat keyakinan, katalog yang punya bagian positif palsu,
cara mengkalibrasi ambang dari korpus, dan susunan paket portabel. Yang ditulis baru:
seluruh isi rujukan, preset, kamus, dan pengukurnya.

Arah kedua skill berlawanan. Humanizer mengembalikan teks ke register baku penulisnya dan
menghitung bentuk tidak baku sebagai hal yang perlu diperiksa. Warganetizer membawa teks ke
bahasa obrolan dan menghitung bentuk baku sebagai hal yang perlu diperiksa. Untuk tulisan
akademik, bahan ajar, dan esai, pakai humanizer.

## Lisensi

[MIT](LICENSE). Bebas dipakai, diubah, dan disebarkan, termasuk untuk keperluan komersial,
selama berkas `LICENSE` ikut disertakan. Berkas itu memuat dua baris hak cipta: Pribadi
Mumpuni Adhi untuk humanizer-indonesia sebagai karya asal, dan dipqi untuk
warganetizer.
