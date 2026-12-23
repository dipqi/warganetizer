---
name: warganetizer-filter
description: "Perintah langsung warganetizer: menulis ulang teks menjadi bahasa warganet Indonesia gaya campuran (wajar di Threads, X, Facebook, dan TikTok) dalam mode disaring, tanpa umpatan, tanpa bertanya platform atau mode. Pakai hanya bila pengguna mengetik /warganetizer-filter atau menyebut nama skill ini; untuk permintaan lain pakai skill warganetizer."
license: MIT
compatibility: "Langkah mengukur memakai Python 3 (pustaka standar). Tanpa Python, langkah itu ditulis tidak diukur dan sisanya tetap jalan."
---

# Warganetizer, perintah langsung: disaring

Perintah ini menjalankan warganetizer dengan setelan terkunci. Tidak ada yang ditanyakan;
teksnya langsung ditulis ulang.

## Setelan terkunci

| Hal | Nilai |
|---|---|
| Platform | umum (campuran empat platform), preset `references/voice-umum.md` |
| Mode | disaring: nol umpatan, termasuk *jir* dan *anjir* |
| Posisi | komentar atau balasan atas sebuah post: huruf kapital di awal. Balasan atas komentar orang (huruf kecil di awal) hanya bila pengguna menyebutnya |
| Sikap | ikuti teks sumber; sumber netral berarti hasil netral |

## Cara kerja

1. **Ambil teksnya.** Teks yang ditulis ulang adalah teks sesudah perintah. Kalau kosong,
   pakai teks yang terakhir ditempel atau dilampirkan pengguna di percakapan ini. Kalau
   tetap tidak ada, minta teksnya dalam satu kalimat dan berhenti di situ.
2. **Jangan bertanya** soal platform, mode, posisi, sikap, atau konteks. Pakai setelan di
   atas.
3. **Keterangan di dalam perintah tetap diikuti, kecuali mode.** *buat X*, *balas komentar
   orang*, atau *sikapnya kesal* mengganti platform, posisi, atau sikap. Permintaan mode
   lepas tidak dijalankan di sini: kerjakan dalam mode disaring dan sebutkan dalam satu
   baris bahwa mode lepas ada di `/warganetizer-unfiltered`.
4. **Jalankan alur warganetizer** dari Langkah 2 (kunci fakta) sampai Langkah 8
   (serahkan). Tidak ada langkah yang dilewati: fakta tetap dikunci, tiga uji tetap
   dijalankan, dan draf tetap diukur dengan `--platform umum --mode disaring` bila skrip
   bisa dijalankan.
5. **Serahkan** hasil siap salin dalam blok kutipan dan satu baris keterangan (umum,
   posisi, disaring, sikap). Tanpa penjelasan gaya, tips, atau tawaran variasi.

## Alur

Setelan di atas menggantikan tabel Langkah 1 di skill `warganetizer`. Selebihnya ikuti
skill itu apa adanya: baca `${CLAUDE_PLUGIN_ROOT}/SKILL.md`, lalu rujukan dan skrip yang
disebutnya. Semua jalur `references/` dan `scripts/` di halaman ini dan di skill itu
dihitung dari `${CLAUDE_PLUGIN_ROOT}`. Bila berkas itu tidak terbaca, muat skill
`warganetizer` dengan cara yang tersedia dan terapkan setelan yang sama.
