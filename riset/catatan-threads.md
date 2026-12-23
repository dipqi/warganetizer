# Catatan riset: Threads

Tanggal amatan: 24 Desember 2026. Cara: membaca hasil pencarian dan halaman post beserta
balasannya lewat peramban, lalu menghitung ciri per baris teks. Nama akun dan tautan tidak
dicatat. Angka di bawah adalah agregat per halaman; satuannya baris teks (satu balasan
pendek biasanya satu baris, balasan panjang bisa beberapa baris).

Keterbatasan penghitung: baris satu kata hanya dihitung bila berupa tawa atau seruan yang
dikenali, jadi median panjang sedikit lebih tinggi dari kenyataan. Beberapa baris bio akun
saran dan iklan ikut terhitung (kira-kira 5 sampai 10 baris per halaman).

## Halaman yang dibaca

| Kode | Klaster | Jenis | Baris | Catatan |
|---|---|---|---|---|
| T1 | curhat | hasil cari "capek bgt", post induk | 56 | banyak penulis berbeda |
| T2 | curhat, hubungan | balasan satu post (minta saran) | 102 | balasan berisi saran dan contoh kalimat |
| T3 | bola (timnas) | balasan satu post | 94 | nada haru, banyak doa |
| T4 | politik (pajak) | balasan satu post | 182 | pemilik post membalas hampir tiap komentar, gaya balasannya seragam (lihat temuan 9) |
| T5 | fandom (war tiket) | balasan satu post | 46 | didominasi akun jasa titip. **Tidak dipakai untuk kalibrasi** |
| T6 | kerjaan (gaji) | balasan satu post | 131 | jawaban pendek berisi profesi dan angka |
| T7 | komedi (perang stiker) | balasan satu post | 92 | balasan sangat pendek, tawa dominan |
| T8 | debat (split bill) | balasan satu post | 91 | balasan panjang, cerita pengalaman |
| T9 | politik | balasan atas balasan | 16 | rantai pendek |

Total dipakai: sekitar 760 baris dari 8 halaman.

## Angka per halaman (persen baris, kecuali disebut lain)

| Ciri | T1 | T2 | T3 | T4 | T6 | T7 | T8 |
|---|---|---|---|---|---|---|---|
| Rerata kata per baris | 10,4 | 12,5 | 9,4 | 13,3 | 9,2 | 4,8 | 19,6 |
| Median kata per baris | 5 | 9 | 7 | 9 | 6 | 4 | 12 |
| Awal huruf kapital | 63 | 51 | 83 | 76 | 90 | 38 | 92 |
| Awal huruf kecil | 34 | 36 | 14 | 18 | 2 | 59 | 5 |
| Huruf kapital semua | 7 | 2 | 1 | 1 | 0 | 3 | 0 |
| Berakhir titik | 21 | 8 | 11 | 13 | 10 | 1 | 18 |
| Berakhir tanpa tanda baca | 45 | 51 | 37 | 28 | 48 | 80 | 48 |
| Berakhir emoji | - | 18 | 32 | 40 | 26 | 10 | 21 |
| Berakhir tanda tanya | 9 | 2 | 2 | 7 | 4 | 1 | 2 |
| Memuat emoji | 20 | 25 | 37 | 46 | 34 | 11 | 30 |
| Memuat tawa (wkwk, haha, hehe) | 0 | 11 | 1 | 5 | 4 | 42 | 9 |
| Memuat koma | - | 40 | 22 | 46 | 37 | 10 | 45 |

## Temuan

1. **Huruf kapital di awal itu wajar di Threads.** 50 sampai 90 persen baris diawali kapital
   karena papan ketik ponsel mengkapitalkan otomatis. Huruf kecil semua hanya dominan pada
   klaster komedi dan curhat anak muda. Jadi "huruf kecil semua" bukan ciri Threads secara
   umum; itu ciri subkelompok.
2. **Titik di akhir jarang.** 1 sampai 21 persen. Yang paling sering: berhenti begitu saja
   (28 sampai 80 persen) atau ditutup emoji (10 sampai 40 persen).
3. **Kata ganti mengikuti topik dan lawan bicara, bukan platform.** Curhat dan hubungan:
   *aku/kamu* dominan (aku 38, kamu 26 pada T2), *gue/gua/gw* minoritas. Politik: *gw* dan
   *kita* (kita 28 pada T4). Gaji dan profesi: *saya* (12 pada T6). *Kak* adalah sapaan
   bawaan ke orang tak dikenal (35 pada T2, 25 pada T6, 20 pada T4), *bang* di topik politik
   dan bola (25 pada T4).
4. **Bentuk penuh dan singkatan hidup berdampingan di penulis yang sama.** *kalo* (31) lebih
   banyak dari *klo* (8) dan *kalau* (8); *udah* dan *udh* seimbang; *yg* dan *yang*
   bergantian; *tapi* sedikit di atas *tp*. Tidak ada penulis yang menyingkat semua kata.
5. **Negasi:** *ga* dan *gak* paling umum, *nggak* dan *ngga* lebih jarang, *gk* dan *g*
   ada tapi sedikit. *tidak* masih muncul (5 dari 62 negasi pada T4), terutama di kalimat
   serius.
6. **Penguat:** *banget* dan *bgt* dua-duanya hidup. Pengulangan sebagai penguat: *bgt bgt
   bgt*. Pemanjangan huruf di akhir kata: *ajaaaa*, *yaaaaa*, *bagusss*, *kaakkk*,
   *maraaaaaah*. Pemanjangan hampir selalu di satu kata per balasan, bukan di semua kata.
7. **Tawa tidak rapi.** Di klaster komedi: *wkwkkw*, *wkkwkw*, *kwkwkw*, *wkkwwk*, *wkwkwkk*
   lebih banyak daripada *wkwk* yang rapi. Juga *hahaha*, *hehe*, *hehehehe*, *haha* di
   akhir kalimat sebagai pelunak.
8. **Campur Inggris ringan dan fungsional:** *works*, *simply*, *randomly*, *physically &
   mentally*, *help a girl out*, *provider*, *split bill*, *worth*, *respect*, *trust*,
   *next*. Satu dua kata per balasan, jarang satu kalimat penuh.
9. **Balasan buatan mesin sudah ada di korpus.** Pada T4 balasan pemilik post berpola tetap:
   kapital di awal, mengulang isi komentar, kalimat penutup yang rapi, lalu dua atau tiga
   emoji berderet (contoh pola: sapaan + terima kasih + candaan + tiga emoji). Ini menaikkan
   angka "berakhir emoji" T4 menjadi 40 persen. Pola ini dicatat sebagai **tanda AI**, bukan
   sebagai suara warganet.
10. **Akun jualan menumpang di kolom balasan** (T5). Cirinya: *kak* di tiap kalimat, janji
    aman, emoji tangan dan hati, ajakan cek akun. Dikecualikan dari preset suara.
11. **Umpatan jarang di Threads.** Dari sekitar 760 baris: *anjing* 3, *bangsat* 1, *asu* 1,
    *sialan* 1, *anj* 2, *gila* 1, *bangke* 1. Muncul di politik dan komedi, hampir tidak
    ada di curhat dan saran.
12. **Campur daerah muncul tanpa tanda:** satu balasan penuh bahasa Jawa di thread pajak,
    *monggo* dan *wenak* di thread gaji, *mah* (Sunda) tersebar di beberapa thread.
13. **Pola balasan khas:** jawaban langsung tanpa pembuka (*Accounting kak*), *Hadir ☝️*,
    *Aku!!*, kutipan contoh kalimat dalam tanda petik, *izin bertanya*, *ikut nyari jawaban
    disini*, tanda kurung untuk komentar sampingan *(gatau kapan nantinya)*.
14. **Angka dan satuan disingkat:** *25jt*, *10jt+*, *2 digit*, *th 2024*, *hal2*, *orang2*,
    *masing2*, *temen"*, *bener²*.

## Putaran kedua: rantai balasan di 23 utas

Cara lebih ketat daripada putaran pertama. Dari hasil pencarian, utas diurutkan menurut
jumlah balasan, lalu dibuka satu per satu dan balasannya digulir. Satuan hitung sekarang
satu balasan utuh (bukan baris), post induk dibuang, dan balasan satu kata ikut dihitung.
Karena itu angka putaran ini lebih dapat dipegang daripada tabel putaran pertama.

| Kode | Klaster | Sumber | Balasan |
|---|---|---|---|
| T10 | umum (rumah, kerja, makanan, lari, belanja, kecantikan) | 9 utas | 665 |
| T11 | bola (timnas) | 4 utas | 320 |
| T12 | politik (pemerintah, pajak) | 5 utas | 482 |
| T13 | kerjaan (resign, pindah karier) | 5 utas | 335 |

Total: 1.802 balasan, 21.424 kata. Total dua putaran: sekitar 2.560 butir.

Dibuang: pencarian "kpop" (lima utas, 476 balasan) karena isinya ternyata Inggris,
Mandarin, dan Korea. Satu utas di T13 berbahasa Melayu Malaysia (81 balasan) dan ikut
terhitung; itu menaikkan *tak* dan *saya* sedikit. Hitungan kata di bawah juga memuat satu
utas fandom berbahasa Indonesia (115 balasan).

| Ciri (persen balasan) | T10 | T11 | T12 | T13 | Gabungan |
|---|---|---|---|---|---|
| Rerata kata | 14,2 | 6,8 | 10,0 | 15,0 | 11,9 |
| Median kata | 10 | 6 | 6 | 8 | 7 |
| Lima kata ke bawah | 31 | 49 | 50 | 36 | 40 |
| Awal huruf kapital | 69 | 67 | 67 | 70 | 68 |
| Awal huruf kecil | 29 | 28 | 25 | 27 | 27 |
| Huruf kapital semua | 1 | 1 | 5 | 3 | 2 |
| Berakhir titik | 7 | 3 | 9 | 5 | 6 |
| Berakhir tanpa tanda baca | 51 | 41 | 54 | 51 | 50 |
| Berakhir emoji | 28 | 38 | 26 | 27 | 29 |
| Berakhir tanda tanya | 5 | 6 | 2 | 3 | 4 |
| Memuat emoji | 38 | 45 | 33 | 42 | 39 |
| Hanya emoji | 1 | 3 | 5 | 1 | 2 |
| Emoji per 100 kata | 4,6 | 11,5 | 6,5 | 4,6 | 5,7 |
| Memuat tawa | 6 | 5 | 7 | 7 | 6 |
| Memuat koma | 36 | 18 | 24 | 38 | 30 |
| Lebih dari satu paragraf | 11 | 11 | 11 | 14 | 12 |
| Kata dengan huruf dipanjangkan per 100 kata | 1,8 | 2,9 | 1,2 | 1,2 | 1,6 |

### Temuan tambahan

15. **Awal kapital stabil di 67 sampai 70 persen lintas topik.** Putaran pertama memberi
    rentang 38 sampai 92 persen karena tiap halaman hanya satu utas. Dengan 23 utas angkanya
    mengerucut: dua pertiga kapital, seperempat lebih huruf kecil.
16. **Threads adalah platform paling beremoji.** 39 persen balasan memuat emoji dan 29 persen
    ditutup emoji, kira-kira dua kali X dan Facebook. Urutannya 😭 (343), 🤣 (150), 🥹 (88),
    😍 (69), 😂 (56), 🫶 (55), 🙏 (46), 🔥 (40), ❤ (38). 🥹 dan 🫶 khas Threads; di X dan
    Facebook keduanya hampir tidak muncul.
17. **Platform *aku* dan *kak*.** *aku* 337, *saya* 73, *gw* 43, *gue* 41, *gua* 15, *lu* 19.
    *kak* 346 dan *ka* 59: hampir satu dari empat balasan menyapa *kak*, sering dua kali
    dalam satu balasan (di awal dan di akhir). Lalu *bang* 74 (bola dan politik), *mas* 27,
    *kakak* 19, *bu* 18, *pak* 16, *say* 9.
18. **Singkatan lebih rapat daripada di X dan Facebook.** *yg* 268, *yang* 134 (dua banding
    satu). *tp* 65, *tapi* 102. *jd* 46, *jadi* 91. *jg* 47, *juga* 109. *skrg* 29,
    *sekarang* 31. *krn* 26, *karna* 22, *karena* 44. *dr* 35, *dari* 119. *lg* 32, *lagi*
    97. *blm* 16, *belum* 26. *udah* 95, *sudah* 48, *udh* 44. Bentuk lengkap tetap
    mayoritas di hampir semua pasangan, tetapi singkatannya sepertiga sampai separuh.
19. **Partikel:** *ya* 172 dan *yaa* 30, *aja* 142, *bgt* 99 dan *banget* 90 (di sini *bgt*
    sedikit di atas), *juga/jg* 156, *sih/si* 79, *kok/ko* 68, *ni/nih* 62, *dah* 37, *kan*
    36, *deh* 32, *coba* 28, *lah* 21, *dong* 18, *mah* 17. *kek* hanya 6: kata itu milik
    Facebook dan X, bukan Threads.
20. **Negasi:** *ga* 172, *gak* 105, *tidak* 38, *gk* 20, *g* 14, *ngga* 10, *nggak* 9.
    Bentuk lekat: *gatau* 11, *gabisa* 6, *gapapa* 6, *gamau* 5.
21. **Tawa terbagi dua keluarga.** *wkwk* 18, *wkwkwk* 16, *wkwkwkwk* 8, *wkwkw* 6 di satu
    sisi; *hehe* 13, *hahaha* 11, *haha* 10, *hahahaha* 9, *hihi* 3 di sisi lain. Keluarga
    *haha/hehe* hampir sekuat *wkwk*, tidak seperti X yang *wkwk* jauh di depan.
22. **Ungkapan doa bagian dari suara biasa:** *semoga* 43, *alhamdulillah* 40, *masyaallah*
    19, *aamiin/amin* 10. Muncul di balasan soal rumah, kerja, dan bola, bukan hanya topik
    agama.
23. **Umpatan paling rendah dari empat platform:** sekitar 1,3 per 1.000 kata (*anjir* 6,
    *anjay* 4, *tolol* 3, *ajg* 2, sisanya satuan). *gila* 19 kali sebagai penguat. Di
    utas politik orang marah tanpa mengumpat: *stress bngttt*, *nyesal dunia akhirat*,
    *gini amat jadi wni*.
24. **Pemanjangan huruf lebih sering daripada di X:** *yaaa*, *bgttt*, *bisaaa*, *iyaaa*,
    *samaaa*, *lagiii*, *ajaaa*, *bangettt*, *nitippp*, *gassss*, *plisss*, *jujurrr*,
    *capekkk*, *semangatttt*, *kerennn*, *manteppp*. Paling tinggi di bola (2,9 per 100
    kata). Sapaan juga dipanjangkan: *kakk*, *kaaa*, *kakkkk*.
25. **Bentuk balasan yang berulang:** menandai utas untuk dibaca nanti (*jejak*, *ninggalin
    jejak dulu*, *nitip sendal*), mengaku senasib (*kak sama bgt kak*, *akohh kak*),
    berbagi pengalaman sendiri dengan angka dan tahun dalam satu paragraf panjang, minta
    rincian (*spill ... dong*, *di lantai berapa kak?*), dan balasan satu kata pujian
    (*kerennnnn*, *mantepnya*).
26. **Orang memanggil asisten AI di kolom balasan.** Di utas politik dan pajak ada balasan
    yang menyebut akun asisten Meta lalu bertanya langsung. Ini bentuk baru, dan teks
    jawabannya bukan suara warganet.
27. **Akun jualan tetap menumpang** di utas ramai (*hii kakk, aku lagi open po ...*). Ciri
    yang sama seperti temuan 10; tidak dipakai sebagai penanda suara.

## Belum terwakili

Fandom K-pop berbahasa Indonesia (pencarian menampilkan utas luar negeri), tech, dan
pembedaan tingkat balasan: halaman Threads tidak memberi tanda yang bisa dibaca untuk
memisahkan balasan atas post dari balasan atas balasan, jadi keduanya dihitung bersama.
