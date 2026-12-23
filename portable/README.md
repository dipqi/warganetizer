# Memakai warganetizer di luar Claude

Folder ini berisi instruksi portabel dan pembuat paket untuk semua penyedia AI. Pemasangan
di Claude, yang menjadi sasaran utama, dan di agen berformat Agent Skills ada di
[`README.md` akar repo](../README.md#pemasangan). Berkas ini merinci ChatGPT, Gemini, dan
paket satu berkas.
Aturan tetap berasal dari `SKILL.md` dan berkas rujukan di akar repo, sehingga tidak ada
aturan yang dicabangkan. Versi aturan mengikuti baris versi di `SKILL.md`.

| Berkas | Isi |
|---|---|
| `INSTRUKSI.md` | Teks yang ditempel ke instruksi Project ChatGPT, Custom GPT, atau Gem, sekaligus isi `SKILL.md` paket skill Gemini |
| `buat_paket.py` | Membuat semua paket: skill Claude, satu berkas, ZIP datar untuk ChatGPT dan Gem, serta skill untuk aplikasi Gemini |

Susunan paket dan langkah pemasangan di bawah diwarisi dari
[humanizer-indonesia](https://github.com/adhiprib/humanizer-indonesia/tree/main/portable),
yang mengujinya pada November 2026. Paket warganetizer sendiri **belum diuji pasang** di
ChatGPT maupun Gemini. Antarmuka kedua produk sering berubah, jadi bila ada langkah yang
tidak cocok lagi, ikuti dokumentasi resminya.

## Membuat paket

Jalankan dari akar repo:

```bash
python portable/buat_paket.py
```

Hasilnya ada di `portable/dist/` (tidak ikut di-commit):

| Keluaran | Untuk | Isi |
|---|---|---|
| `warganetizer-portable.zip` | ChatGPT dan Gem | Tiga belas berkas tanpa folder: `INSTRUKSI.md`, `SKILL.md`, sembilan berkas rujukan, `metrik_sosmed.py`, `LICENSE` |
| `warganetizer.skill` dan folder `skill/warganetizer/` | Claude dan agen berformat Agent Skills | `SKILL.md`, `references/` (sembilan berkas), `scripts/metrik_sosmed.py`, `LICENSE` |
| `warganetizer-filter.skill` dan `warganetizer-unfiltered.skill`, beserta foldernya di `skill/` | Claude: dua perintah langsung | Setelan terkunci ditambah aturan lengkap, `references/`, `scripts/metrik_sosmed.py`, `LICENSE` |
| `warganetizer-satu-berkas.md` | AI apa pun tanpa sistem skill | Instruksi, aturan lengkap, dan sembilan berkas rujukan dalam satu berkas |
| `warganetizer-gemini-skill.zip` dan folder `gemini/warganetizer/` | Skill aplikasi Gemini | `SKILL.md` (dibangkitkan dari `INSTRUKSI.md`), `aturan-lengkap.md`, sembilan berkas rujukan, `LICENSE.txt` |

Delapan berkas rujukan: `id-sosmed-tells.md`, `kamus-gaul.md`, `saringan.md`,
`voice-threads.md`, `voice-x.md`, `voice-fbgroup.md`, `voice-tiktok-komentar.md`,
`voice-template-sosmed.md`.

Paket skill Gemini tidak memuat `metrik_sosmed.py`. Upstream mencatat bahwa Gemini Chat
menolak menjalankan skill yang memuat skrip, dan paket ini mengikuti temuan itu tanpa
mengujinya ulang. Di paket itu Langkah 6 selalu berakhir pada *tidak diukur*.

## Pilih jalur

| Jalur | Cara memakai | Skrip metrik |
|---|---|---|
| Project ChatGPT | Instruksi Project dan berkas Project | Jalan bila alat Python tersedia dan skrip dapat diakses |
| Custom GPT | Instructions dan Knowledge, bila editornya ada di akun | Jalan bila kapabilitas analisis data aktif dan skrip dapat diakses |
| Gem di Gemini | Instructions dan Knowledge, selama Gem belum dipindahkan ke skill | Tidak jalan; metrik ditulis *tidak diukur* |
| Skill di Gemini | Unggah paket skill, lalu panggil dengan `@` di chat | Tidak disertakan; metrik ditulis *tidak diukur* |

## ChatGPT melalui Project

1. Buat Project baru khusus tulis ulang ke gaya sosmed.
2. Tempel isi `INSTRUKSI.md` ke instruksi Project. Bila kolomnya terlalu pendek, unggah
   `INSTRUKSI.md` sebagai berkas dan tulis di kolom instruksi bahwa berkas itu wajib
   dibaca dan diikuti.
3. Unggah `SKILL.md`, sembilan berkas rujukan, dan `metrik_sosmed.py` sebagai berkas
   Project.
4. Mulai percakapan dari dalam Project dan tempel teksnya. Tanpa keterangan hasilnya gaya
   campuran mode disaring; platform dan mode boleh disebut, misalnya
   "jadiin balasan X, mode lepas".

Berkas yang diunggah ke Project berfungsi sebagai rujukan. Mengunggah `SKILL.md` ke
Project tidak sama dengan memasangnya sebagai skill.

## ChatGPT melalui Custom GPT

Pakai jalur ini bila editor Custom GPT masih tersedia di akun Anda.

1. **Instructions**: tempel seluruh isi `INSTRUKSI.md`.
2. **Knowledge**: unggah `SKILL.md` dan sembilan berkas rujukan. Aturan yang wajib dipatuhi
   sudah ada di Instructions, karena isi Knowledge hanya dicari saat diperlukan.
3. Aktifkan kapabilitas analisis data bila ingin skrip metrik dijalankan, dan lampirkan
   `metrik_sosmed.py` langsung di percakapan bila skrip tidak dapat diakses dari Knowledge.
4. Simpan dengan akses privat selama pengujian.

## Gemini melalui skill

1. Jalankan `buat_paket.py`.
2. Di Gemini, buka pengelola skill dan unggah `warganetizer-gemini-skill.zip`,
   atau folder `gemini/warganetizer/` bila unggah folder tersedia.
3. Di chat, ketik `@`, pilih warganetizer, lalu tempel teks. Platform dan mode boleh
   disebut; tanpa itu hasilnya gaya campuran mode disaring.

## Gemini melalui Gem

Untuk akun yang Gem-nya belum dipindahkan ke skill: tempel `INSTRUKSI.md` ke
**Instructions** dan unggah berkas lain dari `warganetizer-portable.zip` ke
**Knowledge**. Kode di berkas Knowledge tidak dijalankan, jadi metrik ditulis *tidak
diukur*.

## AI lain lewat satu berkas

Untuk chatbot atau API yang tidak punya Project, Knowledge, atau skill:

1. Jalankan `buat_paket.py`.
2. Lampirkan `warganetizer-satu-berkas.md` ke percakapan dan tulis "ikuti berkas
   ini", atau jadikan isinya prompt sistem.
3. Tempel teksnya. Platform dan mode boleh disebut; tanpa itu hasilnya gaya campuran mode
   disaring. Pesan yang diawali `/warganetizer-filter` atau `/warganetizer-unfiltered`
   langsung diproses dengan mode itu.

Berkas itu sekitar 92 KB. Model dengan jendela konteks kecil mungkin tidak memuatnya
utuh; untuk model seperti itu tempel `INSTRUKSI.md` saja, dengan catatan rujukan rinci
tidak tersedia. Jalur ini belum diuji di penyedia mana pun.

## Memakai preset suara sendiri

Preset platform menggambarkan rata-rata warganet, bukan Anda. Untuk suara pribadi:

1. Salin `voice-template-sosmed.md` menjadi `voice-namaanda-platform.md` dan isi dari 50
   sampai 100 post atau balasan Anda sendiri.
2. Unggah berkas itu bersama berkas lain. Instruksi sudah mengatur bahwa preset pribadi
   menang atas preset platform.

Cara tercepat tanpa preset: lampirkan lima sampai sepuluh post Anda di percakapan dan
minta hasilnya mengikuti contoh itu.

## Bila berkas ditolak saat diunggah

Beberapa pengunggah menolak ekstensi `.md` atau `.py`. Ganti nama dengan menambahkan
akhiran `.txt` tanpa mengubah isinya, misalnya `SKILL.md.txt` dan `metrik_sosmed.py.txt`.
Instruksi sudah menangani nama `metrik_sosmed.py.txt`.

## Uji setelah memasang

1. Tanya "warganetizer versi berapa". Jawabannya harus sama dengan baris versi di
   `SKILL.md`.
2. Beri satu pengumuman formal berisi angka dan tanggal, minta versi Threads mode
   disaring. Periksa: semua angka dan tanggal masih ada, tidak ada umpatan, tidak ada
   *Halo gaes*.
3. Minta teks yang sama untuk komentar TikTok. Hasilnya harus dipecah menjadi beberapa
   komentar pendek atau menyebutkan fakta yang tidak termuat.
4. Minta mode lepas untuk X. Hasilnya memuat paling banyak satu umpatan per butir.
5. Bila skrip jalan, cocokkan angkanya dengan `metrik_sosmed.py` di komputer untuk teks
   yang identik.

## Batasan

- Paket ini belum diuji pasang; lihat catatan di awal berkas.
- Model yang berbeda mengikuti instruksi dengan ketelitian yang berbeda. Kegagalan yang
  paling sering adalah kegaulan berlebihan; uji nomor 2 dibuat untuk menangkapnya.
- Angka korpus bertanggal 24 Desember 2026.
