"""
Cek struktural ringan untuk student_template.ipynb - dijalankan otomatis oleh
GitHub Actions setiap Anda push (lihat .github/workflows/check_structure.yml).

Ini BUKAN penilaian akhir. Cek ini hanya menangkap kesalahan umum sebelum
dosen menilai secara batch:
  - NIM/Nama sudah diisi (bukan "??")
  - Tidak ada placeholder "??" yang tersisa
  - Semua cell exercise masih ada (tidak terhapus/berpindah)
  - Cell seed (AUTOGRADESEED01) masih ada dan tidak diubah

Nilai/umpan balik akurasi tetap diberikan dosen lewat penilaian batch
terpisah, bukan dari status lulus/gagal cek ini.
"""

import json
import re
import sys
from pathlib import Path

NOTEBOOK_PATH = Path(__file__).resolve().parent / "student_template.ipynb"

# id cell code yang harus tetap ada di notebook (jangan dihapus/dipindah)
REQUIRED_CELL_IDS = [
    "S5yg44U8cZzk",
    "hsZYqgngcZzY",
    "M6CRZOKM34PX",
    "AUTOGRADESEED01",
    "pb1sjvYmybmc",
    "HJMZF1BZmNVw",
    "-EzaGOLbybm0",
    "vc2omX323gNX",
    "oxvoCFA-ybm7",
    "GB8jNW9-ybnD",
    "6--NJep1OlQf",
    "zeCsOGZ0ybnS",
    "zq91fkiMybnY",
    "AGYc4aHgybnd",
    "DIVp1QT7ybni",
    "nrpKmIWcybn2",
    "45RowR7syboA",
    "kvuCmpIuPJHT",
    "EOtJ4txD7u6g",
    "VpJK1mtOyboN",
    "F3XIAfIPyboc",
    "Tftq5zDsPW-g",
    "y3oRhRUUybos",
    "d7dcau7Yybow",
    "G5kfS2zkyboz",
    "Uvp4t2kMybo6",
    "mSeHg-u8ybo_",
    "gOPm-QQIybpC",
    "fXwX-6u1ybpF",
    "CAjkIx5nP2-J",
]

PLACEHOLDER_RE = re.compile(r"(?<![\w'\"])\?\?(?![\w'\"])")
NIM_RE = re.compile(r"NIM\s*=\s*\?\?")
NAMA_RE = re.compile(r"Nama\s*=\s*\?\?")


def cell_source(cell) -> str:
    src = cell.get("source", "")
    return "".join(src) if isinstance(src, list) else src


def main() -> int:
    if not NOTEBOOK_PATH.exists():
        print(f"[GAGAL] Notebook tidak ditemukan: {NOTEBOOK_PATH.name}")
        return 1

    nb = json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))
    code_cells = [c for c in nb["cells"] if c.get("cell_type") == "code"]
    ids_present = {c.get("metadata", {}).get("id") for c in code_cells}

    errors = []

    missing_ids = [cid for cid in REQUIRED_CELL_IDS if cid not in ids_present]
    if missing_ids:
        errors.append(
            "Cell exercise berikut hilang/terhapus/id-nya berubah (jangan hapus, pindah, "
            f"atau copy-paste cell manual): {missing_ids}"
        )

    found_identity_cell = False
    for cell in code_cells:
        src = cell_source(cell)
        if "NIM" in src and "Nama" in src:
            found_identity_cell = True
            if NIM_RE.search(src):
                errors.append("NIM belum diisi (masih '??').")
            if NAMA_RE.search(src):
                errors.append("Nama belum diisi (masih '??').")
    if not found_identity_cell:
        errors.append("Cell identitas (NIM/Nama) tidak ditemukan.")

    offending = []
    for idx, cell in enumerate(code_cells):
        if PLACEHOLDER_RE.search(cell_source(cell)):
            offending.append(idx)
    if offending:
        errors.append(f"Masih ada placeholder '??' di cell code index: {offending}")

    if errors:
        print("[GAGAL] Cek struktur menemukan masalah:\n")
        for e in errors:
            print(f"  - {e}")
        print(
            "\nPerbaiki lalu push lagi. Ini cek struktur saja - akurasi model dinilai "
            "terpisah oleh dosen."
        )
        return 1

    print("[OK] Cek struktur lolos: identitas terisi, tidak ada placeholder '??', "
          "semua cell exercise ada.")
    print("Catatan: ini bukan nilai akhir. Akurasi model akan dinilai terpisah oleh dosen.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
