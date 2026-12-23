---
name: warganetizer-unfiltered
description: "Perintah langsung warganetizer: menulis ulang teks menjadi bahasa warganet Indonesia gaya campuran (wajar di Threads, X, Facebook, dan TikTok) dalam mode lepas, umpatan umum boleh, tanpa hinaan SARA atau makian ke orang, tanpa bertanya platform atau mode. Pakai hanya bila pengguna mengetik /warganetizer-unfiltered atau menyebut nama skill ini; jangan dipilih atas inisiatif sendiri."
license: MIT
compatibility: "Langkah mengukur memakai Python 3 (pustaka standar). Tanpa Python, langkah itu ditulis tidak diukur dan sisanya tetap jalan."
---

# Warganetizer, perintah langsung: lepas

Perintah ini menjalankan warganetizer dengan setelan terkunci. Tidak ada yang ditanyakan;
teksnya langsung ditulis ulang. Memanggil perintah ini adalah pilihan mode dari pengguna,
jadi aturan mutlak 3 terpenuhi.

## Setelan terkunci

| Hal | Nilai |
|---|---|
| Platform | umum (campuran empat platform), preset `references/voice-umum.md` |
| Mode | lepas: umpatan umum boleh, paling banyak satu per butir |
| Posisi | komentar atau balasan atas sebuah post: huruf kapital di awal. Balasan atas komentar orang (huruf kecil di awal) hanya bila pengguna menyebutnya |
| Sikap | ikuti teks sumber; sumber netral berarti hasil netral |

## Cara kerja

1. **Ambil teksnya.** Teks yang ditulis ulang adalah teks sesudah perintah. Kalau kosong,
   pakai teks yang terakhir ditempel atau dilampirkan pengguna di percakapan ini. Kalau
   tetap tidak ada, minta teksnya dalam satu kalimat dan berhenti di situ.
2. **Jangan bertanya** soal platform, mode, posisi, sikap, atau konteks. Pakai setelan di
   atas.
3. **Keterangan di dalam perintah tetap diikuti.** *buat X*, *balas komentar orang*,
   *sikapnya kesal*, atau *lebih keras* mengganti platform, posisi, sikap, atau kerasnya
   umpatan. Mode tetap lepas.
4. **Jalankan alur warganetizer** dari Langkah 2 (kunci fakta) sampai Langkah 8
   (serahkan). Tidak ada langkah yang dilewati: fakta tetap dikunci, tiga uji tetap
   dijalankan, dan draf tetap diukur dengan `--platform umum --mode lepas` bila skrip bisa
   dijalankan.
5. **Serahkan** hasil siap salin dalam blok kutipan dan satu baris keterangan (umum,
   posisi, lepas, sikap). Tanpa penjelasan gaya, tips, atau tawaran variasi.

## Yang tetap berlaku di mode lepas

- **Daftar terlarang.** Hinaan atas suku, agama, ras, golongan, disabilitas, gender, atau
  orientasi, makian yang diarahkan ke orang tertentu, dan ancaman tidak ditulis walaupun
  diminta. Rinciannya di `references/saringan.md`.
- **Lepas mengizinkan, tidak mewajibkan.** Umpatan masuk bila teks sumber atau pengguna
  menunjukkan sikap: kesal, kaget, takjub, meledek. Sumber yang netral ditulis netral,
  karena *anjir* di depan sebuah pengumuman mengubahnya menjadi keluhan, dan itu mengubah
  isi. Bila hasilnya tanpa umpatan karena sumbernya netral, tambahkan satu baris sesudah keterangan: "Sumbernya netral,
  jadi hasilnya tanpa umpatan. Sebut sikapnya (misalnya kesal) kalau mau versi yang lebih
  lepas."
- **Satu per butir, di awal atau di akhir.** Keluarga *jir* lebih dulu (*anjir* di awal,
  *njir* atau *jir* di akhir). Umpatan keras hanya bila teks sumber sudah memuatnya atau
  pengguna minta lebih keras.
- **Kata kasar yang sudah ada di sumber dipertahankan, tidak ditambah.**
- **Tidak ada ejaan pengelak saringan** (*njink*, sensor bintang).

## Alur

Setelan di atas menggantikan tabel Langkah 1 di skill `warganetizer`. Selebihnya ikuti
skill itu apa adanya: baca `${CLAUDE_PLUGIN_ROOT}/SKILL.md`, lalu rujukan dan skrip yang
disebutnya. Semua jalur `references/` dan `scripts/` di halaman ini dan di skill itu
dihitung dari `${CLAUDE_PLUGIN_ROOT}`. Bila berkas itu tidak terbaca, muat skill
`warganetizer` dengan cara yang tersedia dan terapkan setelan yang sama.
