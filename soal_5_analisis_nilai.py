"""Soal Praktik 5 - Analisis Nilai Mahasiswa.

Data 10 mahasiswa dan nilai 3 mata kuliah dibuat dalam DataFrame.
Program menambah kolom rata-rata dan nilai huruf, menghitung jumlah
mahasiswa per nilai huruf, lalu membuat grafik batang rata-rata
nilai tiap mahasiswa sebagai PNG.

Jalankan: python soal_5_analisis_nilai.py
"""

from pathlib import Path

import matplotlib

# Backend Agg menggambar ke berkas tanpa membuka jendela.
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

# Grafik PNG disimpan di folder yang sama dengan program ini.
BERKAS_GRAFIK = Path(__file__).with_name("grafik_rata_rata_nilai.png")
MATA_KULIAH = ["Python", "Basis Data", "Sistem Operasi"]


# Membuat DataFrame nilai 10 mahasiswa untuk 3 mata kuliah.
def buat_dataframe_nilai():
    data = {
        "nama": [
            "Andi",
            "Budi",
            "Dewi",
            "Fitri",
            "Gilang",
            "Hana",
            "Irfan",
            "Julia",
            "Kania",
            "Lukman",
        ],
        "Python": [85, 70, 92, 80, 65, 88, 75, 90, 78, 60],
        "Basis Data": [78, 82, 88, 85, 72, 90, 68, 85, 80, 66],
        "Sistem Operasi": [90, 75, 95, 79, 68, 84, 72, 88, 76, 62],
    }
    return pd.DataFrame(data)


# Mengubah rata-rata nilai menjadi nilai huruf A sampai E.
def tentukan_nilai_huruf(rata_rata):
    if rata_rata >= 85:
        return "A"
    if rata_rata >= 75:
        return "B"
    if rata_rata >= 65:
        return "C"
    if rata_rata >= 55:
        return "D"
    return "E"


# Membuat grafik batang rata-rata nilai tiap mahasiswa.
def buat_grafik_rata_rata(df):
    plt.figure(figsize=(10, 5))
    plt.bar(df["nama"], df["rata_rata"], color="#6a1b9a")
    plt.title("Rata-rata Nilai Tiap Mahasiswa")
    plt.xlabel("Mahasiswa")
    plt.ylabel("Rata-rata Nilai")
    plt.ylim(0, 100)
    plt.tight_layout()
    plt.savefig(BERKAS_GRAFIK, dpi=150)
    plt.close()
    print("\nGrafik disimpan: grafik_rata_rata_nilai.png")


# Titik masuk program: hitung rata-rata, nilai huruf, lalu grafik.
def main():
    df = buat_dataframe_nilai()
    # Rata-rata dihitung menyamping dari 3 kolom mata kuliah.
    df["rata_rata"] = df[MATA_KULIAH].mean(axis=1).round(2)
    df["nilai_huruf"] = df["rata_rata"].apply(tentukan_nilai_huruf)

    print("=== Nilai Mahasiswa ===")
    print(df.to_string(index=False))

    print("\n=== Jumlah Mahasiswa per Nilai Huruf ===")
    jumlah_per_huruf = df["nilai_huruf"].value_counts().sort_index()
    for huruf, jumlah in jumlah_per_huruf.items():
        print(f"Nilai {huruf}: {jumlah} mahasiswa")

    buat_grafik_rata_rata(df)


if __name__ == "__main__":
    main()
