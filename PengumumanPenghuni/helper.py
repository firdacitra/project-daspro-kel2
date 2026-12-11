
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from Pengumuman.helper import baca_pengumuman


def pengumuman_dipublikasikan():
    data = baca_pengumuman()

    hasil = [
        item for item in data
        if item.get("status", "").strip().lower() == "dipublikasikan"
    ]

    hasil.sort(
        key=lambda item: item.get("tanggal_dibuat", ""),
        reverse=True
    )

    return hasil
