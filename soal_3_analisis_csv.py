"""Soal Praktik 3 - Analisis Data Penjualan dari CSV.

Program membuat berkas penjualan.csv berisi 10 baris produk
(produk, jumlah, harga), membacanya kembali dengan Pandas, menambah
kolom total, lalu mencari produk terlaris dan total pendapatan.

Jalankan: python soal_3_analisis_csv.py
"""

from pathlib import Path

import pandas as pd

# Berkas CSV selalu berada di folder yang sama dengan program ini.
BERKAS_PENJUALAN = Path(__file__).with_name("penjualan.csv")


# Membuat berkas penjualan.csv dengan 10 baris data produk.
def buat_csv_penjualan():
    data = pd.DataFrame(
        {
            "produk": [
                "Mouse Wireless",
                "Keyboard Mekanik",
                "Monitor 24 Inci",
                "Headset Gaming",
                "Webcam HD",
                "Speaker Bluetooth",
                "Flashdisk 64GB",
                "Harddisk Eksternal",
                "Kursi Gaming",
                "Meja Laptop",
            ],
            "jumlah": [45, 30, 18, 25, 40, 35, 60, 22, 12, 28],
            "harga": [
                150000,
                450000,
                1650000,
                350000,
                275000,
                320000,
                95000,
                780000,
                1450000,
                210000,
            ],
        }
    )
    data.to_csv(BERKAS_PENJUALAN, index=False)
    print(f"Berkas penjualan.csv dibuat dengan {len(data)} baris produk.")


# Membaca CSV dan menambah kolom total (jumlah x harga).
def baca_dan_hitung_total():
    df = pd.read_csv(BERKAS_PENJUALAN)
    df["total"] = df["jumlah"] * df["harga"]
    return df


# Mencari produk dengan jumlah penjualan terbanyak.
def cari_produk_terlaris(df):
    indeks = df["jumlah"].idxmax()
    return df.loc[indeks]


# Titik masuk program: buat CSV, baca, lalu analisis.
def main():
    buat_csv_penjualan()
    df = baca_dan_hitung_total()

    print("\n=== Data Penjualan ===")
    print(df.to_string(index=False))

    terlaris = cari_produk_terlaris(df)
    print("\n=== Hasil Analisis ===")
    print(
        f"Produk terlaris : {terlaris['produk']} "
        f"({int(terlaris['jumlah'])} unit)"
    )
    print(f"Total pendapatan: Rp{df['total'].sum():,}")


if __name__ == "__main__":
    main()
