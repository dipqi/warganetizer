#!/usr/bin/env python3
"""
buat_paket.py - membuat semua paket warganetizer dari berkas di repo.

Diadaptasi dari portable/buat_paket.py milik humanizer-indonesia 1.7.3 (Pribadi Mumpuni
Adhi, MIT). Semua paket dibangkitkan dari sumber yang sama, sehingga tidak ada aturan
yang dicabangkan antar-penyedia AI.

1. warganetizer.skill, beserta folder skill/warganetizer/
   Paket utama, untuk Claude. Berkas .skill adalah ZIP dengan folder skill di akarnya:
   SKILL.md, references/, scripts/, LICENSE. Diunggah ke Claude (web, desktop, HP) atau
   foldernya disalin ke direktori skill Claude Code. Folder yang sama dibaca agen lain
   yang mengikuti format Agent Skills.

2. warganetizer-satu-berkas.md
   Untuk AI apa pun yang tidak punya sistem skill: instruksi dan semua rujukan dalam satu
   berkas Markdown, ditempel sebagai prompt sistem atau dilampirkan ke percakapan.

3. warganetizer-portable.zip
   ZIP datar untuk Project ChatGPT, Custom GPT, dan Gem di Gemini. INSTRUKSI.md ditempel
   ke kolom instruksi, berkas lainnya diunggah satu per satu.

   Dua perintah langsung ikut dibuat dengan cara yang sama: warganetizer-filter.skill
   dan warganetizer-unfiltered.skill. Sumbernya skills/<nama>/SKILL.md, yang hanya berisi
   setelan terkunci; di sini aturan lengkap dari SKILL.md akar ditempelkan di bawahnya,
   supaya tiap paket berdiri sendiri dan tidak ada aturan yang disalin tangan.

4. warganetizer-gemini-skill.zip, beserta folder gemini/warganetizer/
   Skill untuk aplikasi Gemini. Semua berkas di akar, tanpa subfolder dan tanpa skrip,
   mengikuti temuan upstream bahwa Gemini Chat menolak menjalankan skill yang memuat
   skrip (uji 18 November 2026 pada humanizer-indonesia, belum diuji ulang di sini).

Pakai, dari akar repo atau dari folder portable:
    python portable/buat_paket.py

Hasil ada di portable/dist/.
"""

import pathlib
import re
import shutil
import zipfile

PORTABLE = pathlib.Path(__file__).resolve().parent
AKAR = PORTABLE.parent
DIST = PORTABLE / "dist"
RUJUKAN = AKAR / "references"

NAMA = "warganetizer"
SKILL = AKAR / "SKILL.md"
INSTRUKSI = PORTABLE / "INSTRUKSI.md"
METRIK = AKAR / "scripts" / "metrik_sosmed.py"
LISENSI = AKAR / "LICENSE"

PERINTAH = ["warganetizer-filter", "warganetizer-unfiltered"]
PENANDA_ALUR = "\n## Alur\n"

BERKAS_RUJUKAN = [
    "id-sosmed-tells.md",
    "kamus-gaul.md",
    "saringan.md",
    "voice-umum.md",
    "voice-threads.md",
    "voice-x.md",
    "voice-fbgroup.md",
    "voice-tiktok-komentar.md",
    "voice-template-sosmed.md",
]

NAMA_ATURAN = "aturan-lengkap.md"

# Batas frontmatter menurut spesifikasi Agent Skills yang dipakai Claude.
KUNCI_BOLEH = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
MAKS_NAMA, MAKS_DESKRIPSI, MAKS_KOMPATIBILITAS = 64, 1024, 500

# Penyesuaian INSTRUKSI.md untuk paket tanpa skrip. Setiap potongan harus ditemukan tepat
# satu kali; jika INSTRUKSI.md berubah, skrip berhenti dan potongan ini perlu diperbarui.
GANTI_TANPA_SKRIP = [
    (
        "- `metrik_sosmed.py`: pengukur gaya.",
        "- `metrik_sosmed.py` tidak disertakan di paket ini. Langkah 6 selalu berakhir"
        " pada **tidak diukur**. Untuk angka yang sebenarnya, sarankan pengguna"
        " menjalankan `metrik_sosmed.py` dari repo di komputernya.",
    ),
    (
        "berkas `voice-*.md`, dan `metrik_sosmed.py` sebagai padanan jalur `references/`"
        " dan `scripts/` dalam skill.",
        "dan berkas `voice-*.md` sebagai padanan jalur `references/` dalam skill.",
    ),
]


def baca(p):
    return p.read_text(encoding="utf-8")


def tulis(p, teks):
    p.write_text(teks, encoding="utf-8", newline="\n")


def versi_skill():
    m = re.search(r"\*\*Versi ([\d.]+)", baca(SKILL))
    return m.group(1) if m else "?"


def pisah_frontmatter(teks):
    m = re.match(r"^---\n(.*?)\n---\n", teks, re.S)
    if not m:
        raise SystemExit("SKILL.md tidak diawali frontmatter YAML")
    return m.group(1), teks[m.end():].lstrip("\n")


def kolom_frontmatter(frontmatter):
    """Frontmatter skill ini sengaja datar: satu kunci satu baris, nilai boleh dikutip."""
    kolom = {}
    for baris in frontmatter.splitlines():
        m = re.match(r"^([A-Za-z-]+):\s*(.*)$", baris)
        if not m:
            raise SystemExit("Baris frontmatter tidak dikenali: " + baris[:60])
        nilai = m.group(2).strip()
        if len(nilai) >= 2 and nilai[0] == nilai[-1] == '"':
            nilai = nilai[1:-1]
        kolom[m.group(1)] = nilai
    return kolom


def validasi_skill(folder, nama_wajib=NAMA):
    """Periksa syarat unggah skill: satu SKILL.md, frontmatter sah, rujukan ada."""
    daftar = list(folder.rglob("SKILL.md"))
    if daftar != [folder / "SKILL.md"]:
        raise SystemExit("Paket skill harus memuat tepat satu SKILL.md di akarnya")
    teks = baca(folder / "SKILL.md")
    frontmatter, isi = pisah_frontmatter(teks)
    kolom = kolom_frontmatter(frontmatter)
    asing = set(kolom) - KUNCI_BOLEH
    if asing:
        raise SystemExit("Kunci frontmatter tidak dikenal: " + ", ".join(sorted(asing)))
    nama, deskripsi = kolom.get("name", ""), kolom.get("description", "")
    if nama != nama_wajib or nama != folder.name:
        raise SystemExit("name di frontmatter harus sama dengan nama folder: " + nama_wajib)
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", nama) or len(nama) > MAKS_NAMA:
        raise SystemExit("name harus huruf kecil, angka, dan tanda hubung, paling banyak 64")
    if not deskripsi or len(deskripsi) > MAKS_DESKRIPSI or "<" in deskripsi or ">" in deskripsi:
        raise SystemExit("description kosong, lebih dari 1024 karakter, atau memuat < >")
    if len(kolom.get("compatibility", "")) > MAKS_KOMPATIBILITAS:
        raise SystemExit("compatibility lebih dari 500 karakter")
    # Setiap berkas yang dirujuk SKILL.md dengan jalur references/ atau scripts/ harus ikut.
    dirujuk = set(re.findall(r"`((?:references|scripts)/[\w.-]+)`", isi))
    hilang = sorted(j for j in dirujuk if not (folder / j).exists())
    if hilang:
        raise SystemExit("SKILL.md merujuk berkas yang tidak ikut paket: " + ", ".join(hilang))
    return len(deskripsi), teks.count("\n"), len(dirujuk)


def instruksi_tanpa_skrip():
    """INSTRUKSI.md untuk paket yang tidak memuat skrip dan menamai aturan lengkapnya
    aturan-lengkap.md."""
    isi = baca(INSTRUKSI)
    if isi.count("`SKILL.md`") == 0:
        raise SystemExit("INSTRUKSI.md tidak lagi merujuk `SKILL.md`; periksa skrip ini")
    isi = isi.replace("`SKILL.md`", "`%s`" % NAMA_ATURAN)
    for lama, baru in GANTI_TANPA_SKRIP:
        if isi.count(lama) != 1:
            raise SystemExit("Potongan INSTRUKSI.md tidak ditemukan: " + lama[:60])
        isi = isi.replace(lama, baru)
    judul, _, sisa = isi.partition("\n")
    return judul, sisa.lstrip("\n")


def aturan_lengkap():
    _, isi = pisah_frontmatter(baca(SKILL))
    return isi


def buat_claude():
    """Folder skill standar dan berkas .skill dengan folder itu di akar arsip."""
    folder = DIST / "skill" / NAMA
    if folder.parent.exists():
        shutil.rmtree(folder.parent)
    (folder / "references").mkdir(parents=True)
    (folder / "scripts").mkdir()
    shutil.copyfile(SKILL, folder / "SKILL.md")
    for n in BERKAS_RUJUKAN:
        shutil.copyfile(RUJUKAN / n, folder / "references" / n)
    shutil.copyfile(METRIK, folder / "scripts" / METRIK.name)
    shutil.copyfile(LISENSI, folder / "LICENSE")
    info = validasi_skill(folder)
    keluaran = DIST / ("%s.skill" % NAMA)
    isi = sorted(p for p in folder.rglob("*") if p.is_file())
    with zipfile.ZipFile(keluaran, "w", zipfile.ZIP_DEFLATED) as z:
        for p in isi:
            z.write(p, p.relative_to(folder.parent).as_posix())
    return keluaran, folder, [p.relative_to(folder.parent).as_posix() for p in isi], info


def sumber_perintah(nama):
    return AKAR / "skills" / nama / "SKILL.md"


def buat_perintah(nama):
    """Skill perintah langsung yang berdiri sendiri: setelan terkunci dari
    skills/<nama>/SKILL.md, lalu aturan lengkap dari SKILL.md akar."""
    frontmatter, isi = pisah_frontmatter(baca(sumber_perintah(nama)))
    if isi.count(PENANDA_ALUR) != 1:
        raise SystemExit("skills/%s/SKILL.md harus memuat tepat satu bagian '## Alur'" % nama)
    kepala = isi.split(PENANDA_ALUR)[0].rstrip()
    sambung = (
        "## Alur lengkap\n\n"
        "Sisa berkas ini adalah aturan warganetizer versi %s, disalin utuh oleh\n"
        "`portable/buat_paket.py`. Setelan terkunci di atas menggantikan tabel Langkah 1.\n"
        "Selebihnya ikuti apa adanya.\n\n---\n\n" % versi_skill()
    )
    folder = DIST / "skill" / nama
    if folder.exists():
        shutil.rmtree(folder)
    (folder / "references").mkdir(parents=True)
    (folder / "scripts").mkdir()
    tulis(folder / "SKILL.md",
          "---\n%s\n---\n\n%s\n\n%s%s" % (frontmatter, kepala, sambung, aturan_lengkap()))
    for n in BERKAS_RUJUKAN:
        shutil.copyfile(RUJUKAN / n, folder / "references" / n)
    shutil.copyfile(METRIK, folder / "scripts" / METRIK.name)
    shutil.copyfile(LISENSI, folder / "LICENSE")
    info = validasi_skill(folder, nama)
    keluaran = DIST / ("%s.skill" % nama)
    isi_folder = sorted(q for q in folder.rglob("*") if q.is_file())
    with zipfile.ZipFile(keluaran, "w", zipfile.ZIP_DEFLATED) as z:
        for q in isi_folder:
            z.write(q, q.relative_to(folder.parent).as_posix())
    return keluaran, folder, len(isi_folder), info


def buat_satu_berkas():
    """Instruksi dan semua rujukan dalam satu berkas, untuk AI tanpa sistem skill."""
    judul, instruksi = instruksi_tanpa_skrip()
    bagian = [(NAMA_ATURAN, aturan_lengkap())]
    bagian += [(n, baca(RUJUKAN / n)) for n in BERKAS_RUJUKAN]
    catatan = (
        "> Paket satu berkas, aturan versi %s. Semua berkas yang disebut di instruksi ini\n"
        "> disertakan di bawah, masing-masing diawali baris `===== BERKAS: nama =====`.\n"
        "> Tidak ada berkas lain yang perlu diunggah. Berkas ini dibangkitkan oleh\n"
        "> `portable/buat_paket.py`; sunting sumbernya, lalu bangkitkan ulang.\n" % versi_skill()
    )
    potong = [judul, "", catatan, instruksi.rstrip()]
    for nama, isi in bagian:
        potong += ["", "===== BERKAS: %s =====" % nama, "", isi.strip()]
    keluaran = DIST / ("%s-satu-berkas.md" % NAMA)
    tulis(keluaran, "\n".join(potong) + "\n")
    return keluaran, [n for n, _ in bagian]


def buat_chatgpt():
    berkas = [(INSTRUKSI, "INSTRUKSI.md"), (SKILL, "SKILL.md")]
    berkas += [(RUJUKAN / n, n) for n in BERKAS_RUJUKAN]
    berkas += [(METRIK, "metrik_sosmed.py"), (LISENSI, "LICENSE")]
    keluaran = DIST / ("%s-portable.zip" % NAMA)
    with zipfile.ZipFile(keluaran, "w", zipfile.ZIP_DEFLATED) as z:
        for sumber, nama in berkas:
            z.write(sumber, nama)
    return keluaran, [n for _, n in berkas]


def buat_gemini():
    """Skill aplikasi Gemini: SKILL.md = frontmatter repo + isi INSTRUKSI.md, semua datar."""
    frontmatter, _ = pisah_frontmatter(baca(SKILL))
    judul, instruksi = instruksi_tanpa_skrip()
    catatan = (
        "> Paket skill Gemini, aturan versi %s. Berkas ini dibangkitkan oleh\n"
        "> `portable/buat_paket.py` dari `portable/INSTRUKSI.md`. Aturan lengkap dan\n"
        "> nomor versi ada di `%s`, yaitu salinan `SKILL.md` repo tanpa frontmatter.\n"
        "> Jangan menyunting berkas ini langsung; sunting sumbernya lalu bangkitkan ulang.\n\n"
        % (versi_skill(), NAMA_ATURAN)
    )
    folder = DIST / "gemini" / NAMA
    if folder.parent.exists():
        shutil.rmtree(folder.parent)
    folder.mkdir(parents=True)
    tulis(folder / "SKILL.md", "---\n%s\n---\n\n%s\n\n%s%s" % (frontmatter, judul, catatan, instruksi))
    tulis(folder / NAMA_ATURAN, aturan_lengkap())
    for n in BERKAS_RUJUKAN:
        shutil.copyfile(RUJUKAN / n, folder / n)
    # Berkas tanpa ekstensi belum tentu diterima pengunggah skill Gemini.
    shutil.copyfile(LISENSI, folder / "LICENSE.txt")
    nama_berkas = sorted(p.name for p in folder.iterdir())
    keluaran = DIST / ("%s-gemini-skill.zip" % NAMA)
    with zipfile.ZipFile(keluaran, "w", zipfile.ZIP_DEFLATED) as z:
        # SKILL.md langsung di akar ZIP, sesuai syarat unggah skill Gemini.
        for nama in nama_berkas:
            z.write(folder / nama, nama)
    return keluaran, folder, nama_berkas


def nisbi(p):
    return p.relative_to(AKAR).as_posix()


def main():
    sumber = [SKILL, INSTRUKSI, METRIK, LISENSI] + [RUJUKAN / n for n in BERKAS_RUJUKAN]
    sumber += [sumber_perintah(n) for n in PERINTAH]
    hilang = [str(p) for p in sumber if not p.exists()]
    if hilang:
        raise SystemExit("Berkas tidak ditemukan: " + ", ".join(hilang))
    DIST.mkdir(exist_ok=True)
    lama = DIST / NAMA  # letak folder Gemini sebelum ada paket Claude
    if lama.is_dir():
        shutil.rmtree(lama)

    print("Aturan skill versi %s" % versi_skill())
    arsip, folder, isi, (n_desk, n_baris, n_rujuk) = buat_claude()
    print("\n1. Claude dan agen berformat Agent Skills: %s" % nisbi(arsip))
    print("   folder: %s" % nisbi(folder))
    print("   %d berkas; description %d karakter, SKILL.md %d baris, %d rujukan ada semua"
          % (len(isi), n_desk, n_baris, n_rujuk))
    for nama in PERINTAH:
        arsip_p, folder_p, n_berkas, (n_desk_p, n_baris_p, _) = buat_perintah(nama)
        print("   perintah langsung: %s (%d berkas; description %d karakter, SKILL.md %d baris)"
              % (nisbi(arsip_p), n_berkas, n_desk_p, n_baris_p))
    satu, bagian = buat_satu_berkas()
    print("\n2. AI apa pun, satu berkas: %s" % nisbi(satu))
    print("   instruksi + %d berkas, %d KB" % (len(bagian), satu.stat().st_size // 1024))
    zip_gpt, isi_gpt = buat_chatgpt()
    print("\n3. ChatGPT dan Gem: %s (%d berkas)" % (nisbi(zip_gpt), len(isi_gpt)))
    zip_gem, folder_gem, isi_gem = buat_gemini()
    print("\n4. Skill aplikasi Gemini: %s (%d berkas)" % (nisbi(zip_gem), len(isi_gem)))
    print("   folder: %s" % nisbi(folder_gem))


if __name__ == "__main__":
    main()
