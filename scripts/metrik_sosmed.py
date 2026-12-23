#!/usr/bin/env python3
"""
metrik_sosmed.py - pengukur gaya teks sosmed bahasa Indonesia untuk skill
warganetizer.

Versi 0.3 (skill 0.3.0), 24 Desember 2026. Diadaptasi dari scripts/metrik.py milik
humanizer-indonesia 1.7.3 (Pribadi Mumpuni Adhi, MIT). Yang dipertahankan: bentuk dict
PRESET berisi rentang (min, maks), fungsi status, dan prinsip bahwa ambang diambil dari
nilai yang benar-benar muncul di korpus. Yang diganti: seluruh metrik akademik (verba
ringan, sitasi, triplet, kepadatan pemadat) dibuang, dan satuan ukurnya bukan lagi kalimat
melainkan butir, yaitu satu post, komentar, atau balasan.

Masukan: satu butir satu paragraf, dipisah baris kosong. Tanda kutipan markdown ("> ")
di awal baris dibuang.

Cara membaca hasil:
  - Baris bertarget memakai laju per 100 atau per 1.000 kata. Pada teks pendek laju itu
    kasar, jadi tiap baris punya lantai hitungan mentah yang selalu lulus (misalnya tiga
    emoji). Laju baru dinilai bila hitungannya melewati lantai.
  - Baris sebaran (awal kapital, berakhir titik) hanya dinilai bila ada lima butir atau
    lebih, karena pada satu butir nilainya cuma 0 atau 100.
  - Lulus semua baris tidak membuktikan teksnya terdengar asli.

Sumber ambang ada di references/voice-*.md dan riset/. Sejak 0.2.0 semua ambang platform
berasal dari ukuran langsung; ambang terlalu_gaul() tetap penilaian penyusun.

Pakai:
    python scripts/metrik_sosmed.py draf.txt                     (preset umum, disaring)
    python scripts/metrik_sosmed.py draf.txt --platform threads --mode disaring
    cat draf.txt | python scripts/metrik_sosmed.py - --platform x --mode lepas
"""

import argparse
import re
import statistics
import sys

# --- Daftar kata. Semua berasal dari bentuk yang tercatat di riset/. -------------------

PARTIKEL = {
    "ya", "yaa", "aja", "aj", "sih", "si", "kan", "kok", "ko", "lah", "tuh", "tu",
    "nih", "ni", "dah", "mah", "deh", "doang", "dong", "toh", "pun", "lho", "loh", "jir",
}

# Enam pasangan yang terhitung di Threads, X, dan Facebook Groups. Rasio singkatan
# dihitung hanya dari pasangan ini supaya sebanding dengan angka korpus (T 43, X 35, F 32).
SINGKAT = {"yg", "udh", "tp", "jd", "klo", "kl", "org"}
LENGKAP = {"yang", "udah", "tapi", "jadi", "kalo", "kalau", "orang"}

# Singkatan lain yang teramati. Dihitung sebagai diagnostik, tidak masuk rasio.
SINGKAT_LAIN = {
    "jg", "lg", "krn", "skrg", "dr", "bgt", "bgtt", "blm", "dgn", "utk", "bs", "emg",
    "pdhl", "kmrn", "lgsg", "dpt", "brp", "gpp", "trs", "sm", "gmn", "bnget", "emng",
    "cman", "krna", "lmyan", "nnton", "km", "th",
}

# Bentuk cakap banding bentuk baku untuk tiga keluarga yang terhitung: negasi, sudah,
# kalau. Korpus: T 81 persen, X 86, F 79.
CAKAP = {
    "ga", "gak", "gk", "g", "ngga", "nggak", "engga", "enggak", "kagak", "kaga",
    "udah", "udh", "kalo", "klo", "kl",
    "gatau", "gapapa", "gabisa", "gausah", "gaada", "gajelas", "gamau", "gakuat",
    "gasuka", "gaperlu",
}
BAKU = {"tidak", "sudah", "kalau"}

# Kata baku yang hampir tidak muncul di korpus: 23 kali per 21.424 kata di Threads, 27
# kali per 17.655 kata di Facebook Groups.
FORMAL = {"merupakan", "adalah", "bahwa", "namun", "tersebut", "oleh", "yaitu", "yakni"}
POLA_FRASA_FORMAL = re.compile(
    r"\b(?:selain itu|oleh karena itu|oleh sebab itu|dengan demikian|namun demikian|"
    r"di sisi lain|sehubungan dengan|dalam rangka|terdapat beberapa|secara signifikan|"
    r"hal ini|tidak hanya|tetapi juga|akan tetapi)\b|\bbaik\b[^.?!\n]{1,40}\bmaupun\b",
    re.I)

UMPATAN_1 = {"jir", "njir", "anjir", "bjir", "anjay", "anying", "njrit", "sialan", "kampret"}
UMPATAN_2 = {
    "anjing", "ajg", "anjg", "anj", "tolol", "goblok", "goblog", "bego", "dongo",
    "bangsat", "bajingan", "babi", "tai", "kontol", "cok", "asu", "bacot", "bangke",
    "njink", "njinc",
}
# Kata yang biasa dilempar sebagai ejekan terhadap kelompok. Selalu ditinjau manual, di
# mode mana pun. Lihat daftar terlarang di references/saringan.md.
SELALU_TINJAU = {"autis", "idiot", "cacat", "banci", "bencong"}

DUGAAN_BASI = {
    "gaes", "sobat", "kuy", "mantul", "santuy", "gercep", "ambyar", "unch", "sabi",
    "bestie", "bund",
}

KELOMPOK_GANTI = {
    "aku": {"aku", "kamu", "km"},
    "gue": {"gue", "gw", "gua", "w", "lu", "lo", "u"},
    "saya": {"saya", "anda"},
}
DIRI = {"aku", "gue", "gw", "gua", "saya", "w"}
LAWAN = {"kamu", "km", "lu", "lo", "anda", "u"}

POLA_PEMBUKA_MASSAL = re.compile(
    r"^\W*(?:halo|hai|hi|hey|hei)\s+(?:gaes|guys|ges|sobat|semua|semuanya|teman[- ]teman|"
    r"bestie|kak|kakak)\b|^\W*(?:gaes|guys),?\s+(?:tau|tahu)\b", re.I)
POLA_AJAKAN = re.compile(
    r"\b(?:yuk|kuy|jangan lupa|cek sekarang|share ke|gimana menurut (?:kalian|kamu)|"
    r"setuju (?:gak|ga|nggak|tidak)|tulis di kolom komentar)\b", re.I)
POLA_KONTRAS = re.compile(
    r"\bbukan (?:cuma|hanya|sekadar|soal)\b[^.?!\n]{0,60}\b(?:tapi|melainkan)\b", re.I)
POLA_TAWA = re.compile(
    r"^(?:[wk]{4,}|(?:ha){2,}h?|(?:he){2,}h?|(?:hi){2,}h?|a?(?:wok){2,}s?|ak?wo[akwo]{3,}s?)$")
POLA_PANJANG = re.compile(r"([a-z])\1{2,}")
# Verba berimbuhan me-...-kan dan me-...-i: bentuk tulis. Di obrolan orang memakai
# nge-, N-, atau akhiran -in. [T] tidak dihitung di korpus, jadi hanya diagnostik.
POLA_VERBA_TULIS = re.compile(r"^me(?:m|n|ng|ny)?[a-z]{3,}(?:kan|i)$")

EMOJI = re.compile(
    "[\U0001F300-\U0001F3FA\U0001F400-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF]")
PELENGKAP_EMOJI = re.compile("[\uFE0F\u200D\U0001F3FB-\U0001F3FF]")
EMOJI_PRESENTASI = set("🚀✨💡✅📌👉🎯📢🔑⭐")

# --- Ambang per platform. ---------------------------------------------------------------
# Asas: batas atas adalah nilai klaster tertinggi yang teramati ditambah sedikit
# kelonggaran. Bila hanya ada angka gabungan, batasnya dua kali angka itu untuk partikel
# dan satu setengah kali untuk singkatan, karena satu post jauh lebih bergelombang
# daripada rerata ribuan post.

PRESET = {
    "threads": {
        "partikel": (None, 7.0),        # korpus 3,7 per 100 kata; pendalaman 3,3
        "singkatan": (None, 65.0),      # korpus 43 persen; pendalaman 40
        "cakap": (50.0, None),          # korpus 81 persen
        "emoji": (None, 15.0),          # klaster tertinggi 14,1 (kuliner); bola 11,5
        "panjang_huruf": (None, 3.5),   # klaster tertinggi 2,9 (bola)
        "formal": (None, 5.0),          # korpus 1,1 per 1.000 kata
        "tagar": (None, 0),
        "kata_per_butir": (None, 60.0),  # tiga kali rerata klaster tertinggi (20,8, belanja)
        "titik_akhir": (None, 15.0),    # klaster tertinggi 12 persen (belanja)
        "awal_kapital": (45.0, 90.0),   # klaster 67 sampai 85; putaran pertama 38 sampai 92
        "umpatan_lepas": (None, 4.0),   # korpus 1,3 sampai 2,2 per 1.000 kata
        "acuan": "median 7 kata; awal kapital 68 sampai 76 persen; berakhir titik 6; "
                 "memuat emoji 38",
    },
    "x": {
        "partikel": (None, 7.0),        # korpus 3,9; pendalaman 3,5
        "singkatan": (None, 55.0),      # korpus 35; pendalaman 41
        "cakap": (50.0, None),          # korpus 86
        "emoji": (None, 6.0),           # klaster tertinggi 5,0 (utas viral)
        "panjang_huruf": (None, 2.0),   # klaster tertinggi 1,6
        "formal": (None, 5.0),
        "tagar": (None, 1),
        "kata_per_butir": (None, 80.0),  # tiga kali rerata klaster tertinggi (26,7, bola)
        "titik_akhir": (None, 25.0),    # politik dan bola 20 persen; putaran pertama 24
        "awal_kapital": (40.0, 90.0),   # klaster 55 sampai 78
        "umpatan_lepas": (None, 10.0),  # korpus 8,0; 9,3 dengan daftar diperluas
        "acuan": "median 6 kata di utas, 11 sampai 28 di balasan berargumen; awal kapital "
                 "55 sampai 78 persen; berakhir titik 4 sampai 20; memuat emoji 22",
    },
    "fbgroup": {
        "partikel": (None, 7.0),        # korpus 3,4; pendalaman 3,7
        "singkatan": (None, 50.0),      # korpus 32; pendalaman 29
        "cakap": (50.0, None),          # korpus 79
        "emoji": (None, 8.0),           # grup tertinggi 7,1 (potongan video); gabungan 3,3
        "panjang_huruf": (None, 1.5),   # korpus 0,2; grup tertinggi 0,6
        "formal": (None, 5.0),          # korpus 1,5 sampai 3,3
        "tagar": (None, 0),
        "kata_per_butir": (None, 35.0),  # tiga kali rerata grup tertinggi (11,7)
        "titik_akhir": (None, 18.0),    # grup curhat 16 persen
        "awal_kapital": (20.0, 85.0),   # komentar 72 persen, balasan 24
        "umpatan_lepas": (None, 8.0),   # korpus 6,5; pendalaman 6,3
        "acuan": "median 5 kata; komentar awal kapital 72 persen, balasan awal huruf "
                 "kecil 73; berakhir titik 5 sampai 9; memuat emoji 18",
    },
    "tiktok": {
        "partikel": (None, 7.0),        # korpus 4,1 per 100 kata
        "singkatan": (None, 55.0),      # korpus 31 persen, setara Facebook
        "cakap": (50.0, None),          # negasi cakap 94 persen
        "emoji": (None, 12.0),          # komentar 8,1; balasan 5,2
        "panjang_huruf": (None, 3.5),   # komentar 1,65; balasan 0,92
        "formal": (None, 5.0),          # korpus 2,6 per 1.000 kata
        "tagar": (None, 0),
        "kata_per_butir": (None, 25.0),  # rerata 7,1; median 6; video berpola median 10
        "titik_akhir": (None, 5.0),     # korpus 1 sampai 2 persen
        "awal_kapital": (None, 40.0),   # korpus 15 sampai 19 persen
        "umpatan_lepas": (None, 8.0),   # korpus 6,4; yang keras 1,3
        "acuan": "median 6 kata (balasan 4); awal huruf kecil 75 persen; berakhir titik "
                 "1; memuat emoji 35",
    },
    # Campuran, dipakai bila platform tidak disebut. Tidak punya korpus sendiri: kepadatan
    # penanda memakai plafon paling ketat dari empat platform, bentuk memakai rentang
    # paling longgar. Rinciannya di references/voice-umum.md.
    "umum": {
        "partikel": (None, 7.0),        # sama di keempat platform
        "singkatan": (None, 50.0),      # paling ketat: Facebook
        "cakap": (50.0, None),
        "emoji": (None, 6.0),           # paling ketat: X
        "panjang_huruf": (None, 1.5),   # paling ketat: Facebook
        "formal": (None, 5.0),
        "tagar": (None, 0),
        "kata_per_butir": (None, 80.0),  # paling longgar: X
        "titik_akhir": (None, 25.0),    # paling longgar: X
        "awal_kapital": (None, 90.0),   # tanpa batas bawah: TikTok dominan huruf kecil
        "umpatan_lepas": (None, 8.0),   # plafon Facebook dan TikTok; X 10, Threads 4
        "acuan": "median 4 sampai 7 kata (balasan berargumen di X 17); berakhir titik 1 sampai 20 persen; memuat "
                 "emoji 16 sampai 38; huruf awal mengikuti posisi",
    },
}

# Hitungan mentah yang selalu lulus, berapa pun lajunya.
LANTAI = {"partikel": 2, "emoji": 3, "panjang_huruf": 1, "formal": 1, "umpatan_lepas": 1}
BUTIR_MIN_SEBARAN = 5
PASANGAN_MIN = 4


def ambil_butir(teks):
    """Pecah teks menjadi butir (paragraf). Judul markdown dan tanda kutipan dibuang."""
    hasil = []
    for p in re.split(r"\n\s*\n", teks.replace("\r\n", "\n")):
        baris = []
        for b in p.split("\n"):
            b = re.sub(r"^\s*>\s?", "", b).strip()
            if b and not re.match(r"^#{1,6}\s", b):
                baris.append(b)
        if baris:
            hasil.append("\n".join(baris))
    return hasil


def pecah_kalimat(butir):
    """Pecah di baris baru dan di tanda akhir kalimat. Teks sosmed sering tanpa titik,
    jadi baris baru diperlakukan sebagai batas kalimat."""
    hasil = []
    for baris in butir.split("\n"):
        for k in re.split(r"(?<=[.!?\u2026])\s+", baris):
            if k.strip():
                hasil.append(k.strip())
    return hasil


def tokenkan(teks):
    return re.findall(r"[a-z0-9\u00b2]+(?:[-'][a-z0-9\u00b2]+)*", teks.lower())


def normal(tok):
    """bgttt -> bgt, iyaaa -> iya. Dua huruf kembar dibiarkan (yaa, bgtt)."""
    return POLA_PANJANG.sub(r"\1", tok)


def daftar_emoji(teks):
    return EMOJI.findall(PELENGKAP_EMOJI.sub("", teks))


def penanda(teks):
    """Hitung penanda gaul pada sepotong teks. Dipakai per teks, per butir, dan per
    kalimat."""
    tok = tokenkan(teks)
    tawa = [t for t in tok if POLA_TAWA.match(t)]
    isi = [t for t in tok if not POLA_TAWA.match(t)]
    panjang = [t for t in isi if POLA_PANJANG.search(t)]
    norm = [normal(t) for t in isi]
    emoji = daftar_emoji(teks)
    return {
        "kata": len(tok),
        "partikel": sum(1 for t in norm if t in PARTIKEL),
        "singkat": sum(1 for t in norm if t in SINGKAT),
        "lengkap": sum(1 for t in norm if t in LENGKAP),
        "singkat_lain": sum(1 for t in norm if t in SINGKAT_LAIN),
        "cakap": sum(1 for t in norm if t in CAKAP),
        "baku": sum(1 for t in norm if t in BAKU),
        "formal": sum(1 for t in norm if t in FORMAL),
        "verba_tulis": [t for t in norm if POLA_VERBA_TULIS.match(t)],
        "umpatan1": [t for t in norm if t in UMPATAN_1],
        "umpatan2": [t for t in norm if t in UMPATAN_2],
        "tinjau": [t for t in norm if t in SELALU_TINJAU],
        "basi": [t for t in norm if t in DUGAAN_BASI],
        "panjang_huruf": len(panjang),
        "contoh_panjang": panjang[:5],
        "tawa": len(tawa),
        "emoji": len(emoji),
        "emoji_jenis": len(set(emoji)),
        "emoji_presentasi": sum(1 for e in emoji if e in EMOJI_PRESENTASI),
        "kapital_semua": len([w for w in re.findall(r"[A-Za-z]{3,}", teks) if w.isupper()]),
        "ganti": set(norm) & (DIRI | LAWAN),
    }


def jenis_penanda(h):
    """Berapa jenis penanda gaul yang hadir sekaligus (0 sampai 7)."""
    return sum(1 for ada in (
        h["partikel"], h["singkat"] + h["singkat_lain"], h["panjang_huruf"], h["tawa"],
        h["emoji"], h["kapital_semua"], len(h["umpatan1"]) + len(h["umpatan2"])) if ada)


def ganti_campur(ganti):
    """Kata ganti dari lebih dari satu pasangan, misalnya aku dan lu."""
    kelompok = {nama for nama, isi in KELOMPOK_GANTI.items() if ganti & isi}
    return sorted(ganti) if len(kelompok) > 1 else []


def per(jumlah, kata, kali):
    return jumlah / kata * kali if kata else 0.0


def ukur(teks):
    butir = ambil_butir(teks)
    semua = "\n\n".join(butir)
    h = penanda(semua)
    if not butir or not h["kata"]:
        return None
    kata = h["kata"]
    panjang_butir = [len(tokenkan(b)) for b in butir]
    kalimat = [k for b in butir for k in pecah_kalimat(b) if len(tokenkan(k)) >= 3]
    bergaul = [k for k in kalimat if jenis_penanda(penanda(k)) > 0]

    awal = [re.search(r"[A-Za-z]", b) for b in butir]
    akhir = [PELENGKAP_EMOJI.sub("", b).rstrip() for b in butir]
    n = len(butir)
    pasangan = h["singkat"] + h["lengkap"]
    ragam = h["cakap"] + h["baku"]
    umpatan = h["umpatan1"] + h["umpatan2"]

    m = dict(h)
    m.update({
        "butir": n,
        "kalimat": len(kalimat),
        "kata_per_butir": statistics.mean(panjang_butir),
        "median_butir": statistics.median(panjang_butir),
        "partikel_per_100": per(h["partikel"], kata, 100),
        "emoji_per_100": per(h["emoji"], kata, 100),
        "panjang_per_100": per(h["panjang_huruf"], kata, 100),
        "formal_per_1000": per(h["formal"], kata, 1000),
        "umpatan": len(umpatan),
        "umpatan_per_1000": per(len(umpatan), kata, 1000),
        "pasangan": pasangan,
        "singkatan_pct": per(h["singkat"], pasangan, 100),
        "ragam": ragam,
        "cakap_pct": per(h["cakap"], ragam, 100),
        "tagar": len(re.findall(r"(?<!\w)#\w+", semua)),
        "frasa_formal": [x.group(0) for x in POLA_FRASA_FORMAL.finditer(semua)],
        "awal_kapital_pct": per(sum(1 for a in awal if a and a.group(0).isupper()), n, 100),
        "awal_kecil_pct": per(sum(1 for a in awal if a and a.group(0).islower()), n, 100),
        "titik_akhir_pct": per(
            sum(1 for a in akhir if a.endswith(".") and not a.endswith("..")), n, 100),
        "emoji_akhir_pct": per(sum(1 for a in akhir if a and EMOJI.match(a[-1])), n, 100),
        "butir_beremoji_pct": per(sum(1 for b in butir if daftar_emoji(b)), n, 100),
        "kalimat_bergaul_pct": per(len(bergaul), len(kalimat), 100),
        "jenis_penanda_maks": max(jenis_penanda(penanda(b)) for b in butir),
        "butir_emoji_campur": sum(1 for b in butir if len(set(daftar_emoji(b))) > 2),
        "ganti_campur": [g for g in (ganti_campur(penanda(b)["ganti"]) for b in butir) if g],
        "pembuka_massal": [b[:40] for b in butir if POLA_PEMBUKA_MASSAL.search(b)],
        "ajakan": [x.group(0) for x in POLA_AJAKAN.finditer(semua)],
        "kontras": [x.group(0) for x in POLA_KONTRAS.finditer(semua)],
        "tanda_tulis": len(re.findall(r"[\u2014\u2013;]", semua)),
        "baris_daftar": sum(
            1 for b in butir for baris in b.split("\n")
            if re.match(r"^\s*(?:[-*\u2022]|\d+[.)])\s", baris)
            or EMOJI.match(PELENGKAP_EMOJI.sub("", baris.strip())[:1])),
    })
    return m


def terlalu_gaul(m, p):
    """Putuskan apakah teks ini kebanyakan slang, yaitu kegagalan paling khas ketika
    model disuruh "pakai bahasa gaul".

    Kembalikan daftar alasan berupa kalimat pendek. Daftar kosong berarti wajar. None
    berarti aturan dikosongkan.

    Bahan di m (semua sudah dihitung):
      kata, butir, kalimat            ukuran teks
      partikel, partikel_per_100      ya, aja, sih, dong, deh, ...
      singkat, singkatan_pct          yg, udh, tp, jd, klo, org banding bentuk lengkapnya
      singkat_lain                    bgt, jg, lg, krn, skrg, ...
      panjang_huruf                   kata berhuruf dipanjangkan (bgttt)
      tawa, emoji, emoji_jenis        hitungan mentah
      kapital_semua                   kata berhuruf kapital semua
      umpatan                         tingkat 1 dan 2
      basi                            daftar slang dugaan basi yang ditemukan
      jenis_penanda_maks              jenis penanda terbanyak dalam satu butir (0 sampai 7)
      kalimat_bergaul_pct             persen kalimat yang memuat minimal satu penanda
    Ambang platform ada di p, misalnya p["partikel"][1] dan p["singkatan"][1].

    Angka korpus untuk pegangan: satu partikel tiap 25 sampai 30 kata; 4 sampai 7 persen
    butir memuat tawa; pemanjangan huruf hampir selalu satu kata per post; 17 sampai 39
    persen butir memuat emoji; penulis asli mencampur bentuk singkat dan lengkap.
    """
    # Aturan bawaan. Tabel utama sudah menilai kepadatan tiap penanda, jadi di sini yang
    # dinilai kerataan dan tumpukan. Ambangnya penilaian penyusun dari angka korpus di
    # atas [T], belum ditinjau penutur lain. Ubah di sini bila terasa terlalu galak.
    alasan = []
    if m["kalimat"] >= 3 and m["partikel"] >= m["kalimat"]:
        alasan.append("partikel serata kalimat: %d partikel di %d kalimat"
                      % (m["partikel"], m["kalimat"]))
    if m["kalimat"] >= 4 and m["kalimat_bergaul_pct"] >= 100:
        alasan.append("semua %d kalimat memuat penanda gaul, tidak ada kalimat biasa"
                      % m["kalimat"])
    if m["jenis_penanda_maks"] >= 4:
        alasan.append("%d jenis penanda bertumpuk dalam satu butir" % m["jenis_penanda_maks"])
    if m["panjang_huruf"] > m["butir"]:
        alasan.append("kata dipanjangkan lebih dari satu per butir (%d di %d butir)"
                      % (m["panjang_huruf"], m["butir"]))
    if m["tawa"] > 1 and m["tawa"] * 2 > m["butir"]:
        alasan.append("tawa di lebih dari separuh butir (%d di %d butir)"
                      % (m["tawa"], m["butir"]))
    if m["basi"]:
        alasan.append("slang dugaan basi: " + ", ".join(sorted(set(m["basi"]))))
    return alasan


def status(nilai, rentang):
    lo, hi = rentang
    if lo is not None and nilai < lo:
        return "PERIKSA (terlalu rendah)"
    if hi is not None and nilai > hi:
        return "PERIKSA (terlalu tinggi)"
    return "LULUS"


def target(rentang):
    lo, hi = rentang
    if lo is not None and hi is not None:
        return "%g sampai %g" % (lo, hi)
    return ("maks %g" % hi) if lo is None else ("min %g" % lo)


def baris(label, teks_nilai, rentang, hasil):
    print("  %-38s %9s  target %-13s %s" % (label, teks_nilai, target(rentang), hasil))


def cetak(m, platform, mode):
    p = PRESET[platform]
    kata = m["kata"]
    print("Platform: %s   mode: %s   butir: %d   kata: %d" % (platform, mode, m["butir"], kata))
    print("=" * 78)
    if kata < 30:
        print("  Teks pendek (di bawah 30 kata): laju per 100 kata kasar, baca hitungannya.")

    def laju(label, kunci, jumlah, nilai, fmt):
        if jumlah <= LANTAI.get(kunci, 0):
            # Di bawah lantai, laju tidak dinilai. Tandai bila angkanya tampak melewati
            # target supaya pembaca tidak mengira vonisnya keliru.
            hasil = "LULUS" if status(nilai, p[kunci]) == "LULUS" else "LULUS (hitungan kecil)"
        else:
            hasil = status(nilai, p[kunci])
        baris(label, (fmt % nilai) + " (%d)" % jumlah, p[kunci], hasil)

    laju("Partikel per 100 kata", "partikel", m["partikel"], m["partikel_per_100"], "%.1f")
    laju("Emoji per 100 kata", "emoji", m["emoji"], m["emoji_per_100"], "%.1f")
    laju("Huruf dipanjangkan per 100 kata", "panjang_huruf", m["panjang_huruf"],
         m["panjang_per_100"], "%.1f")
    laju("Kata baku per 1.000 kata", "formal", m["formal"], m["formal_per_1000"], "%.1f")

    if m["pasangan"] >= PASANGAN_MIN:
        baris("Rasio singkatan (persen)", "%.0f" % m["singkatan_pct"], p["singkatan"],
              status(m["singkatan_pct"], p["singkatan"]))
    else:
        baris("Rasio singkatan (persen)", "-", p["singkatan"], "data kurang (%d kata)" % m["pasangan"])
    if m["ragam"] >= 3:
        baris("Bentuk cakap banding baku (persen)", "%.0f" % m["cakap_pct"], p["cakap"],
              status(m["cakap_pct"], p["cakap"]))
    else:
        baris("Bentuk cakap banding baku (persen)", "-", p["cakap"], "data kurang (%d kata)" % m["ragam"])

    baris("Frasa formal", "%d" % len(m["frasa_formal"]), (None, 0),
          status(len(m["frasa_formal"]), (None, 0)))
    baris("Tagar", "%d" % m["tagar"], p["tagar"], status(m["tagar"], p["tagar"]))
    baris("Rerata kata per butir", "%.1f" % m["kata_per_butir"], p["kata_per_butir"],
          status(m["kata_per_butir"], p["kata_per_butir"]))

    if mode == "disaring":
        baris("Umpatan (mode disaring)", "%d" % m["umpatan"], (None, 0), status(m["umpatan"], (None, 0)))
    else:
        laju("Umpatan per 1.000 kata (mode lepas)", "umpatan_lepas", m["umpatan"],
             m["umpatan_per_1000"], "%.1f")

    if m["butir"] >= BUTIR_MIN_SEBARAN:
        baris("Butir berawal kapital (persen)", "%.0f" % m["awal_kapital_pct"], p["awal_kapital"],
              status(m["awal_kapital_pct"], p["awal_kapital"]))
        baris("Butir berakhir titik (persen)", "%.0f" % m["titik_akhir_pct"], p["titik_akhir"],
              status(m["titik_akhir_pct"], p["titik_akhir"]))
    else:
        print("  Sebaran huruf awal dan titik akhir tidak dinilai (kurang dari %d butir)."
              % BUTIR_MIN_SEBARAN)

    print("-" * 78)
    print("Uji kegaulan berlebihan:")
    alasan = terlalu_gaul(m, p)
    if alasan is None:
        print("  Aturan belum ditulis. Lihat fungsi terlalu_gaul di skrip ini.")
    elif not alasan:
        print("  Wajar.")
    else:
        for a in alasan:
            print("  PERIKSA: " + a)

    print("-" * 78)
    print("Diagnostik tanpa ambang:")
    print("  Acuan korpus: " + p["acuan"])
    print("  Median kata per butir %g; awal kapital %.0f persen, awal huruf kecil %.0f persen"
          % (m["median_butir"], m["awal_kapital_pct"], m["awal_kecil_pct"]))
    print("  Butir berakhir titik %.0f persen, berakhir emoji %.0f persen, memuat emoji %.0f persen"
          % (m["titik_akhir_pct"], m["emoji_akhir_pct"], m["butir_beremoji_pct"]))
    print("  Tawa %d, kata kapital semua %d, singkatan lain %d"
          % (m["tawa"], m["kapital_semua"], m["singkat_lain"]))
    print("  Jenis penanda terbanyak dalam satu butir: %d dari 7" % m["jenis_penanda_maks"])
    print("  Kalimat yang memuat penanda gaul: %.0f persen dari %d kalimat"
          % (m["kalimat_bergaul_pct"], m["kalimat"]))
    if m["contoh_panjang"]:
        print("  Kata dipanjangkan: " + ", ".join(m["contoh_panjang"]))
    daftar = [
        ("Frasa formal (A1, A3)", m["frasa_formal"]),
        ("Verba me-...-kan atau me-...-i, bentuk tulis (A4)", m["verba_tulis"]),
        ("Slang dugaan basi (B2)", m["basi"]),
        ("Pembuka massal (B1)", m["pembuka_massal"]),
        ("Kata ganti campur dalam satu butir (B6)", [" + ".join(g) for g in m["ganti_campur"]]),
        ("Ajakan atau pancingan interaksi (C3, C8)", m["ajakan"]),
        ("Kontras buatan (C7)", m["kontras"]),
        ("Umpatan tingkat 1", m["umpatan1"]),
        ("Umpatan tingkat 2", m["umpatan2"]),
        ("Tinjau manual, bisa masuk daftar terlarang", m["tinjau"]),
    ]
    for label, isi in daftar:
        if isi:
            print("  %s: %d" % (label, len(isi)))
            print("    > " + ", ".join(str(x) for x in isi[:6]))
    hitung = [
        ("Butir dengan lebih dari dua emoji berbeda (D2)", m["butir_emoji_campur"]),
        ("Emoji presentasi (D3)", m["emoji_presentasi"]),
        ("Tanda pisah panjang atau titik koma (D5)", m["tanda_tulis"]),
        ("Baris berbentuk daftar (C2)", m["baris_daftar"]),
    ]
    for label, nilai in hitung:
        if nilai:
            print("  %s: %d" % (label, nilai))
    saran(m, p, mode)


def saran(m, p, mode):
    catatan = []
    if m["ragam"] >= 3 and m["cakap_pct"] < p["cakap"][0]:
        catatan.append(
            "Bentuk baku masih dominan (tidak, sudah, kalau). Ganti sebagian ke ga, udah, "
            "kalo. Jangan semuanya: tidak dan sudah tetap hidup di korpus.")
    if m["pasangan"] >= PASANGAN_MIN and m["singkatan_pct"] > p["singkatan"][1]:
        catatan.append(
            "Terlalu banyak kata disingkat. Di korpus hanya yg yang mengalahkan bentuk "
            "lengkapnya. Kembalikan sebagian ke udah, tapi, jadi, kalo, orang.")
    if m["partikel"] > LANTAI["partikel"] and m["partikel_per_100"] > p["partikel"][1]:
        catatan.append(
            "Partikel terlalu rapat. Korpus: satu tiap 25 sampai 30 kata. Buang dulu dong "
            "dan deh, dua yang paling jarang dipakai orang.")
    if m["emoji"] > LANTAI["emoji"] and m["emoji_per_100"] > p["emoji"][1]:
        catatan.append(
            "Emoji terlalu banyak untuk platform ini. Sisakan satu di ujung butir; bila "
            "berderet, ulangi emoji yang sama.")
    if mode == "disaring" and m["umpatan"]:
        catatan.append(
            "Mode disaring: buang umpatannya, pertahankan emosinya dengan parah, asli, "
            "sumpah, huruf dipanjangkan, atau satu emoji.")
    if m["frasa_formal"] or (m["formal"] > LANTAI["formal"] and m["formal_per_1000"] > p["formal"][1]):
        catatan.append(
            "Masih ada sisa bahasa tulis. Jangan otomatis diganti slang; sering kali "
            "penggantinya kata biasa (terus, tapi, makanya, itu).")
    if catatan:
        print("")
        for c in catatan:
            print("  Saran: " + c)


def main():
    ap = argparse.ArgumentParser(description="Ukur gaya teks sosmed bahasa Indonesia.")
    ap.add_argument("berkas", help="jalur berkas, atau - untuk stdin")
    ap.add_argument("--platform", default="umum", choices=sorted(PRESET))
    ap.add_argument("--mode", default="disaring", choices=["disaring", "lepas"])
    a = ap.parse_args()
    for aliran in (sys.stdout, sys.stdin):
        if hasattr(aliran, "reconfigure"):
            aliran.reconfigure(encoding="utf-8", errors="replace")
    teks = sys.stdin.read() if a.berkas == "-" else open(a.berkas, encoding="utf-8").read()
    m = ukur(teks)
    if m is None:
        print("Tidak ada teks yang bisa diukur.")
        sys.exit(1)
    cetak(m, a.platform, a.mode)


if __name__ == "__main__":
    main()
