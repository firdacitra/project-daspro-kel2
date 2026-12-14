
import csv
import os

FOLDER = os.path.dirname(os.path.abspath(__file__))

FILE_PEMBAYARAN = os.path.join(
    FOLDER,
    "pembayaran.csv"
)

KOLOM_PEMBAYARAN = [
    "id_pembayaran",
    "id_penghuni",
    "nama_penghuni",
    "no_kamar",
    "jumlah_bayar",
    "bulan",
    "tanggal_bayar",
    "metode_pembayaran",
    "status"
]


def siapkan_file():
    if (
        not os.path.exists(FILE_PEMBAYARAN)
        or os.path.getsize(FILE_PEMBAYARAN) == 0
    ):
        with open(
            FILE_PEMBAYARAN,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:
            writer = csv.DictWriter(
                file,
                fieldnames=KOLOM_PEMBAYARAN
            )
            writer.writeheader()


def baca_pembayaran():
    siapkan_file()

    with open(
        FILE_PEMBAYARAN,
        "r",
        newline="",
        encoding="utf-8-sig"
    ) as file:
        reader = csv.DictReader(file)
        return [
            {kolom: (row.get(kolom) or "") for kolom in KOLOM_PEMBAYARAN}
            for row in reader
        ]


def simpan_pembayaran(data):
    with open(
        FILE_PEMBAYARAN,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=KOLOM_PEMBAYARAN,
            extrasaction="ignore"
        )

        writer.writeheader()
        writer.writerows(data)


def generate_id():
    data = baca_pembayaran()

    nomor_terbesar = 0

    for pembayaran in data:
        id_pembayaran = (
            pembayaran.get("id_pembayaran") or ""
        ).strip().upper()

        if id_pembayaran.startswith("PB"):
            try:
                nomor = int(id_pembayaran[2:])
                nomor_terbesar = max(
                    nomor_terbesar,
                    nomor
                )
            except ValueError:
                continue

    return f"PB{nomor_terbesar + 1:03d}"
