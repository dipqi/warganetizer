# Warganetizer Indonesia

Skill untuk menulis ulang teks apa pun menjadi bahasa warganet Indonesia yang sebenarnya:
balasan Threads, balasan X, komentar grup Facebook, atau komentar TikTok. Isi dan faktanya
tidak berubah; yang berubah cara bicaranya.

```
Sumber   : Mulai 1 Februari, tarif parkir motor di stasiun naik dari Rp2.000 menjadi
           Rp5.000 per hari. Pembayaran hanya dapat dilakukan secara nontunai.
Sikap    : kesal (disebut pengguna; tanpa itu hasilnya netral)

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
| X | balasan di 26 utas ramai dan 13 pencarian | sekitar 3.200 post |
| Threads | balasan di 31 utas dan halaman | sekitar 2.560 butir |
| Facebook Groups | lima grup publik | 1.168 komentar dan 745 balasan |
| TikTok | komentar di sembilan video dari beranda | 567 komentar |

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
| `references/voice-*.md` | Preset suara per platform dan kerangka preset pribadi |
| `references/kamus-gaul.md` | Leksikon dengan hitungan per platform |
| `references/id-sosmed-tells.md` | Katalog pola teks yang pura-pura warganet, plus daftar yang bukan tanda mesin |
| `references/saringan.md` | Dua mode dan daftar terlarang |
| `scripts/metrik_sosmed.py` | Pengukur gaya, hanya pustaka standar Python |
| `riset/` | Catatan amatan per platform |
| `portable/` | Versi portabel untuk ChatGPT dan Gemini |

## Pemasangan

Skill ini dibuat untuk Claude lebih dulu, lalu dikemas ulang untuk agen dan chatbot lain.

**Cara tercepat:** unduh paket yang sudah jadi dari
[halaman rilis](https://github.com/dipqi/warganetizer-indonesia/releases/latest), lalu ikuti
bagian untuk AI yang kamu pakai di bawah.

Untuk membangun sendiri, semua paket dibangkitkan dari sumber yang sama dengan satu
perintah dari akar repo:

```bash
python portable/buat_paket.py
```

Hasilnya ada di `portable/dist/`:

| Dipakai di | Paket | Skrip metrik |
|---|---|---|
| **Claude** (web, desktop, HP) | `warganetizer-indonesia.skill` | Jalan bila eksekusi kode aktif |
| **Claude Code** dan Claude Agent SDK | folder `skill/warganetizer-indonesia/` | Jalan |
| Agen lain berformat Agent Skills | folder `skill/warganetizer-indonesia/` | Bergantung agennya |
| ChatGPT (Project, Custom GPT) dan Gem | `warganetizer-indonesia-portable.zip` | Jalan bila alat Python tersedia |
| Aplikasi Gemini (skill) | `warganetizer-indonesia-gemini-skill.zip` | Tidak disertakan |
| AI lain apa pun | `warganetizer-indonesia-satu-berkas.md` | Tidak disertakan |

### Claude (utama)

**Claude di web, desktop, dan HP.** Unggah `warganetizer-indonesia.skill` lewat pengaturan
Skills. Berkas itu arsip ZIP dengan folder `warganetizer-indonesia/` di akarnya; bila
pengunggah menolak ekstensi `.skill`, ganti namanya menjadi `.zip` tanpa mengubah isinya.

**Claude Code, lewat plugin.** Repo ini juga berlaku sebagai marketplace plugin. Jalankan
dua perintah ini di dalam Claude Code:

```
/plugin marketplace add dipqi/warganetizer-indonesia
/plugin install warganetizer-indonesia@dipqi
```

Di Claude Code 2.1.275 atau lebih baru, cukup satu perintah:

```
/plugin install warganetizer-indonesia --marketplace dipqi/warganetizer-indonesia
```

Skill-nya lalu muncul sebagai `warganetizer-indonesia:warganetizer-indonesia`. Manifesnya
ada di `.claude-plugin/` dan sudah lolos `claude plugin validate`; pemasangan dari GitHub
belum diuji.

**Claude Code, tanpa plugin.** Repo ini sendiri sudah berbentuk folder skill, jadi cukup
di-clone ke direktori skill pribadi:

```bash
git clone https://github.com/dipqi/warganetizer-indonesia.git ~/.claude/skills/warganetizer-indonesia
```

Di Windows (PowerShell):

```powershell
git clone https://github.com/dipqi/warganetizer-indonesia.git "$env:USERPROFILE\.claude\skills\warganetizer-indonesia"
```

Untuk memperbarui, jalankan `git pull` di folder itu. Supaya hanya berlaku di satu
proyek, clone ke `.claude/skills/warganetizer-indonesia` di dalam proyek tersebut. Bila
ingin folder yang lebih ramping, salin `portable/dist/skill/warganetizer-indonesia/`
hasil `buat_paket.py`, atau ekstrak berkas `.skill` dari halaman rilis.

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

`warganetizer-indonesia-satu-berkas.md` memuat instruksi dan semua rujukan dalam satu
berkas Markdown (sekitar 65 KB). Pakai salah satu cara:

- **Chatbot** (DeepSeek, Grok, Copilot, Meta AI, Qwen, dan lainnya): lampirkan berkas itu
  ke percakapan, lalu tulis "ikuti berkas ini" diikuti teks dan platformnya.
- **API atau model lokal:** jadikan isi berkas itu prompt sistem.

Di jalur ini skrip metrik tidak ikut, jadi langkah mengukur ditulis *tidak diukur*.
Model yang lebih kecil cenderung lebih sering jatuh ke kegaulan berlebihan; untuk angka
yang sebenarnya, jalankan `scripts/metrik_sosmed.py` di komputer.

## Cara memakai

Minta dalam bahasa biasa dan sebut platformnya:

- "jadiin balasan Threads"
- "bikin versi X, mode lepas"
- "ini buat komentar di grup FB, balas komentar orang"
- "cek draf ini, masih kayak AI ga"

Tanpa keterangan mode, hasilnya mode disaring.

### Menjalankan pengukur secara langsung

```bash
python scripts/metrik_sosmed.py draf.txt --platform threads --mode disaring
```

Pilihan `--platform`: `threads`, `x`, `fbgroup`, `tiktok`. Pilihan `--mode`: `disaring`,
`lepas`. Satu butir satu paragraf, dipisah baris kosong. Lulus semua baris tidak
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
  ibu-ibu, grup jual beli, dan komunitas daerah belum terwakili. Semua grup Facebook yang
  terbaca condong ke laki-laki muda dan humor.
- **Preset TikTok tipis.** 567 komentar dari beranda tanpa login, tanpa hitungan per kata.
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
warganetizer-indonesia.
