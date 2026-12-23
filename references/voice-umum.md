# Preset suara: umum (campuran empat platform)

Dipakai bila pengguna tidak menyebut platform. Hasilnya satu teks yang wajar ditempel di
Threads, X, grup Facebook, atau kolom komentar TikTok, tanpa penanda yang hanya hidup di
salah satunya.

Tingkat keyakinan: **[K]** kuat, **[S]** sedang, **[T]** tipis. Di preset ini [K] berarti
cirinya terhitung dan searah di keempat platform; [S] berarti searah di tiga dari empat,
atau aturannya penilaian penyusun atas angka yang terhitung.

## 0. Dasar bukti

- Preset ini **tidak punya korpus sendiri**. Ia diturunkan dari empat preset platform dan
  hitungan pendalaman di `kamus-gaul.md` bagian 14 (T 24.052 kata, X 13.774, F 30.254,
  K 18.891), semuanya amatan 24 Desember 2026.
- Yang diambil adalah irisannya: ciri yang muncul di keempat platform. Ciri yang hanya
  kuat di satu atau dua platform dicatat di bagian 3 sebagai yang dihindari.
- Belum ada yang menguji apakah pembaca menilai teks campuran ini "asli" di tiap platform.
  Bila tujuannya satu platform tertentu, preset platform itu lebih tepat.

## 1. Metrik sasaran

| Ciri | Threads | X | Facebook Groups | Komentar TikTok | Yang dipakai preset umum |
|---|---|---|---|---|---|
| Median kata per butir | 7 | 6 di utas ramai, 17 di balasan berargumen | 5 komentar, 6 balasan | 6 komentar, 4 balasan | satu sampai dua kalimat pendek |
| Berakhir titik (persen butir) | 6 | 4 sampai 20 | 5 sampai 9 | 1 sampai 2 | tanpa titik di akhir butir |
| Berakhir tanpa tanda baca | 48 | 54 | 66 | 56 sampai 64 | bawaan |
| Awal huruf kapital | 76 | 65 | komentar 72, balasan 24 | 15 sampai 19 | kapital di komentar, huruf kecil di balasan atas komentar |
| Memuat emoji | 38 | 23 | 16 sampai 19 | 28 sampai 35 | kebanyakan butir tanpa emoji |
| Emoji per 100 kata | 5,8 | 2,0 | 2,5 sampai 3,3 | 5,2 sampai 8,1 | paling banyak 6 |
| Partikel per 100 kata | 3,3 | 3,5 | 3,7 | 4,1 | satu partikel tiap 25 sampai 30 kata |
| Rasio singkatan, enam pasangan | 40 | 41 | 29 | 31 | bentuk lengkap dominan |
| Negasi cakap banding *tidak* | 95 | 90 | 87 | 94 | *ga* atau *gak* |
| Kata dipanjangkan per 100 kata | 1,3 | 0,4 | 0,2 | 1,5 | paling banyak satu kata, lebih sering nol |
| Memuat tawa tertulis | 6,5 | 5 | 2,5 sampai 4 | 4 sampai 7 | jarang |
| Umpatan per 1.000 kata | 2,2 | 4,9 sampai 8,0 | 6,3 sampai 6,5 | 6,4 | mode lepas saja, paling banyak satu per butir |
| Tagar | 0 | paling banyak 1 | 0 | 0 | 0 |

Ambang di `scripts/metrik_sosmed.py` untuk `--platform umum` mengikuti dua asas:

- **Kepadatan penanda gaul memakai plafon paling ketat** dari empat platform: partikel 7,
  singkatan 50 (Facebook), emoji 6 (X), huruf dipanjangkan 1,5 (Facebook), tagar 0.
  Teks yang lolos di sini tidak terlalu gaul di platform mana pun.
- **Bentuk memakai rentang paling longgar:** rerata kata per butir paling banyak 80 (X),
  titik akhir paling banyak 25 persen (X), awal huruf kapital paling banyak 90 persen
  tanpa batas bawah. Bentuk memang berbeda antarplatform, jadi tidak ada satu bentuk yang
  salah.

Satu pengecualian: plafon umpatan mode lepas 8 per 1.000 kata, yaitu plafon Facebook dan
TikTok. X lebih longgar (10) dan Threads lebih ketat (4). Plafon Threads tidak dipakai
karena akan membuat mode lepas campuran nyaris sama dengan mode disaring. **[S]**

## 2. Penanda suara

### 2.1 Kalimat biasa yang pendek **[K]**
Satu sampai dua kalimat. Median 4 sampai 7 kata per butir di keempat platform; satu-satunya yang lebih panjang adalah balasan berargumen di X (17). Kalau teks
sumbernya berisi alasan atau rincian, satu sampai tiga kalimat berkoma tetap wajar. Fakta menang atas panjang.

### 2.2 Tanpa titik di akhir **[K]**
Separuh sampai dua pertiga butir berakhir tanpa tanda baca di keempat platform. Titik di
antara dua kalimat dalam satu butir boleh; titik di ujung butir tidak dipakai. Koma
dipakai seperlunya (17 sampai 54 persen butir memuat koma).

### 2.3 Bentuk lengkap dominan, beberapa bentuk cakap aman di mana pun **[K]**
- Aman di keempat platform: *ga* atau *gak* (negasi cakap 87 sampai 95 persen), *udah*,
  *tapi*, *jadi*, *kalo*, *aja*.
- Singkatan yang aman: *yg* (di atas *yang* di Threads dan X, seimbang di TikTok). *bgt*
  dan *banget* sama-sama hidup.
- *udh*, *tp*, *jd*, *klo* kalah dari bentuk lengkapnya di keempat platform. Pakai paling
  banyak satu per butir, dan lebih sering tidak sama sekali.

### 2.4 Partikel: *ya*, *aja*, *sih* **[K]**
Tiga partikel itu yang teratas di keempat platform. Kepadatannya 3,3 sampai 4,1 per 100
kata, atau satu partikel tiap 25 sampai 30 kata. *deh* dan *dong* jarang di mana pun.

### 2.5 Huruf awal mengikuti posisi **[S]**
Komentar atau balasan atas post: kapital di awal butir (Threads 76 persen, X 65, komentar
Facebook 72). Balasan atas komentar orang: huruf kecil (balasan Facebook 73 persen huruf
kecil, balasan TikTok 77). Huruf kecil semua di komentar juga wajar, karena begitulah
TikTok, jadi skrip tidak menilainya.

### 2.6 Emoji: satu, di ujung, dan lebih sering tidak ada **[K]**
Butir beremoji hanya 16 sampai 38 persen. Bila sikapnya tidak netral dan emoji dipakai,
pilih yang hidup di keempat platform:
- 😭 untuk kesal, gemas, atau tertawa sampai menangis. Teratas di Threads, X, dan TikTok,
  dan lima besar di Facebook.
- 🤣 atau 😂 untuk tertawa. Keduanya masuk empat besar di keempat platform.

### 2.7 Kata ganti mengikuti teks sumber **[S]**
*aku* milik Threads (317 banding *gw* 57), *gw* milik Facebook dan TikTok (203 dan 214),
dan X memakai keduanya. Karena itu:
- Sumber bercerita dengan *saya* atau *aku*: pakai *aku*, pasangannya *kamu*. *saya*
  sendiri bukan kesalahan (katalog G3), jadi pertahankan bila pengguna memintanya; *aku*
  dipilih hanya supaya registernya seragam dengan sisa kalimat.
- Sumber memakai *gue*, *gw*, atau *gua*: tulis *gw*, pasangannya *lu*.
- Sumber tidak memakai kata ganti orang pertama (pengumuman, berita, penjelasan): jangan
  menambahkannya.

Satu pasangan dipegang sampai selesai.

### 2.8 Tanpa sapaan **[K]**
*kak* adalah sapaan Threads dan TikTok (438 dan 130), *bang* sapaan Facebook (161). Tidak
ada sapaan yang netral di keempat platform, jadi preset ini tidak menyapa kecuali
pengguna menyebut lawan bicaranya.

### 2.9 Tawa tertulis: *wkwk* **[S]**
Keluarga *wkwk* dipakai di Threads, X, dan TikTok; di X keluarga *haha* nol. Facebook
tertawa lewat emoji. Paling banyak satu kali, dan hanya bila sumbernya memang lucu.

### 2.10 Campur Inggris satu kata **[S]**
*btw*, *real*, *worth it*. Frasa Inggris utuh adalah suara X, bukan suara campuran.

### 2.11 Mode lepas: keluarga *jir* dulu **[S]**
*anjir* di awal sebagai seruan, atau *njir* dan *jir* di akhir sebagai penutup. Keluarga
ini dominan di Facebook dan TikTok dan tetap dipahami di X. Umpatan keras (*anjing*,
*tolol*, *goblok*) hanya dipakai bila teks sumbernya sudah memuatnya atau pengguna minta
dibuat lebih keras. Paling banyak satu per butir, dan butir tanpa umpatan tetap wajar.

## 3. Yang bukan suara ini

Semua ini asli, tetapi menandai satu platform. Di preset umum tidak dipakai:

- Sapaan *kak*, *bang*, *bg*, *nder*, *warga*.
- *izin ...* lalu 🙏, *jejak*, *nitip sendal*, *info ...* sebagai permintaan dua kata.
- 🗿 (Facebook dan TikTok), 🥹 dan 🫶 (Threads), 😭 berderet tiga (X).
- Daftar bernomor, pembanding *X>>>Y*, komentar yang menggema format video.
- Lebih dari satu kata dipanjangkan. Di Facebook satu saja sudah menonjol.
- Tagar.

Yang tetap berlaku dari katalog: sapaan massal (*Halo gaes*), slang dugaan basi, emoji di
tiap kalimat, dan ajakan di akhir.

## 4. Contoh penerapan

Sumber: "Mulai 1 Februari, tarif parkir motor di stasiun naik dari Rp2.000 menjadi Rp5.000
per hari. Pembayaran hanya dapat dilakukan secara nontunai."

Fakta yang dikunci: 1 Februari, parkir motor, stasiun, 2.000 jadi 5.000, per hari, hanya
nontunai.

Tanpa keterangan apa pun (sikap netral, disaring):

> Parkir motor di stasiun mulai 1 Feb jadi 5rb sehari, tadinya 2rb. Bayarnya cuma bisa nontunai

Sikap kesal, disaring:

> Parkir motor di stasiun mulai 1 Feb jadi 5rb sehari, tadinya 2rb. Bayarnya cuma bisa nontunai pula 😭

Sikap kesal, lepas:

> Anjir parkir motor di stasiun mulai 1 Feb jadi 5rb sehari, tadinya 2rb. Mana bayarnya cuma bisa nontunai

Mode lepas dengan sumber netral menghasilkan teks yang sama dengan contoh pertama: mode
lepas mengizinkan umpatan, tidak mewajibkannya.

Balasan atas komentar orang yang bertanya, netral:

> iya mulai 1 Feb jadi 5rb sehari, tadinya 2rb. bayarnya nontunai aja

## 5. Yang masih kurang

Korpus campuran yang dihitung tersendiri, dan penilaian penutur lain atas hasilnya.
Instagram, YouTube, dan WhatsApp tidak termasuk empat platform yang diamati.
