# Preset suara: [NAMA AKUN ATAU KOMUNITAS] di [PLATFORM]

Kerangka kosong. Salin berkas ini menjadi `voice-[nama]-[platform].md`, isi tiap bagian,
lalu hapus semua petunjuk bertanda kurung siku. Berkas yang masih memuat kurung siku
dianggap kerangka dan tidak dipakai sebagai preset.

Preset pribadi menang atas preset platform. Kalau dua-duanya ada, preset platform hanya
dipakai untuk hal yang belum diatur preset pribadi.

Tingkat keyakinan: **[K]** kuat (terhitung, minimal 30 butir), **[S]** sedang (teramati
berulang, tidak dihitung), **[T]** tipis (kesan dari beberapa butir saja).

## 0. Korpus dan dasar bukti

- Tanggal amatan: [tanggal]
- Sumber: [post dan balasan milik sendiri, atau komunitas apa]
- Jumlah: [berapa butir, berapa kata]
- Posisi: [post, komentar, balasan atas komentar; pisahkan kalau bisa]
- Yang dikecualikan: [post bersponsor, balasan ke merek, tulisan lama sebelum tahun ...]

Untuk suara pribadi, 50 butir sudah cukup untuk bagian 1 dan 100 butir untuk bagian 2.
Jangan menyalin tulisan orang lain ke berkas ini; cukup angka dan daftar penandanya.

## 1. Metrik sasaran

Jalankan `python scripts/metrik_sosmed.py korpus.txt --platform [platform]` pada korpus
(satu butir satu paragraf, dipisah baris kosong), lalu salin angkanya.

| Ciri | Nilai |
|---|---|
| Median kata per butir | [ ] |
| Awal huruf kapital | [ ] persen |
| Awal huruf kecil | [ ] persen |
| Berakhir titik | [ ] persen |
| Memuat emoji | [ ] persen |
| Emoji per 100 kata | [ ] |
| Partikel per 100 kata | [ ] |
| Rasio singkatan | [ ] persen |
| Bentuk cakap banding baku | [ ] persen |
| Kata berhuruf dipanjangkan per 100 kata | [ ] |
| Umpatan per 1.000 kata | [ ] |

## 2. Penanda suara

Tulis kebiasaan yang membedakan suara ini dari preset platform, bukan yang sama.

### 2.1 Kata ganti dan sapaan **[K/S/T]**
[aku atau gue? menyapa orang dengan apa?]

### 2.2 Partikel dan penguat andalan **[K/S/T]**
[tiga sampai lima yang paling sering, dengan hitungannya]

### 2.3 Singkatan yang selalu dan yang tidak pernah **[K/S/T]**
[misalnya: selalu *yg*, tidak pernah *bgt*]

### 2.4 Emoji dan tawa **[K/S/T]**
[emoji andalan, letaknya, bentuk tawa]

### 2.5 Huruf dan tanda baca **[K/S/T]**
[kapital atau huruf kecil, titik, tanda tanya ganda, pemanjangan huruf]

### 2.6 Bentuk post yang berulang **[K/S/T]**
[cara membuka, cara menutup, panjang lazim]

### 2.7 Campur bahasa **[K/S/T]**
[Inggris, daerah; seberapa sering dan di topik apa]

## 3. Yang bukan suara ini

[Hal yang wajar di platform tetapi tidak pernah dipakai penulis ini. Bagian ini mencegah
preset platform menimpa suara pribadi.]

## 4. Mode

[Apakah suara ini memang mengumpat? Kalau iya, kata apa dan seberapa sering. Mode lepas
tidak boleh lebih kasar daripada penulisnya sendiri.]

## 5. Contoh penerapan

Sumber: [satu teks formal pendek]

Hasil: [tulis ulang dalam suara ini; susun sendiri, jangan menyalin post lama]

## 6. Yang masih kurang

[Topik atau posisi yang belum terwakili di korpus]
