"""Soal Praktik 4 - Visualisasi Penjualan dengan Matplotlib.

Data penjualan bulanan Januari sampai Juni digambar menjadi tiga
berkas PNG: grafik garis, grafik batang, dan figur dengan 2 subplot
(garis dan batang dalam satu gambar).

Jalankan: python soal_4_visualisasi_penjualan.py
"""

from pathlib import Path

import matplotlib

# Backend Agg menggambar ke berkas tanpa membuka jendela.
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Grafik PNG disimpan di folder yang sama dengan program ini.
FOLDER = Path(__file__).parent
BULAN = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun"]
PENJUALAN = [120, 145, 98, 167, 189, 210]


# Membuat grafik garis penjualan bulanan dan menyimpannya sebagai PNG.
def buat_grafik_garis():
    plt.figure(figsize=(8, 5))
    plt.plot(BULAN, PENJUALAN, marker="o", color="#2e7d32", linewidth=2)
    plt.title("Penjualan Bulanan (Januari-Juni)")
    plt.xlabel("Bulan")
    plt.ylabel("Jumlah Terjual (unit)")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(FOLDER / "grafik_garis_penjualan.png", dpi=150)
    plt.close()
    print("Grafik garis disimpan: grafik_garis_penjualan.png")


# Membuat grafik batang penjualan bulanan dan menyimpannya sebagai PNG.
def buat_grafik_batang():
    plt.figure(figsize=(8, 5))
    plt.bar(BULAN, PENJUALAN, color="#1565c0")
    plt.title("Penjualan Bulanan (Januari-Juni)")
    plt.xlabel("Bulan")
    plt.ylabel("Jumlah Terjual (unit)")
    plt.tight_layout()
    plt.savefig(FOLDER / "grafik_batang_penjualan.png", dpi=150)
    plt.close()
    print("Grafik batang disimpan: grafik_batang_penjualan.png")


# Membuat figur 2 subplot: garis di atas, batang di bawah.
def buat_figur_subplot():
    fig, axes = plt.subplots(2, 1, figsize=(8, 8))
    # Subplot pertama: grafik garis.
    axes[0].plot(BULAN, PENJUALAN, marker="o", color="#2e7d32", linewidth=2)
    axes[0].set_title("Grafik Garis Penjualan")
    axes[0].set_ylabel("Unit")
    axes[0].grid(True, linestyle="--", alpha=0.5)
    # Subplot kedua: grafik batang.
    axes[1].bar(BULAN, PENJUALAN, color="#1565c0")
    axes[1].set_title("Grafik Batang Penjualan")
    axes[1].set_xlabel("Bulan")
    axes[1].set_ylabel("Unit")
    fig.suptitle("Penjualan Bulanan Januari-Juni")
    fig.tight_layout()
    fig.savefig(FOLDER / "grafik_subplot_penjualan.png", dpi=150)
    plt.close(fig)
    print("Figur 2 subplot disimpan: grafik_subplot_penjualan.png")


# Titik masuk program: buat ketiga grafik dan tampilkan ringkasan data.
def main():
    print("=== Data Penjualan Bulanan ===")
    for bulan, jumlah in zip(BULAN, PENJUALAN):
        print(f"{bulan}: {jumlah} unit")
    print(f"Total penjualan: {sum(PENJUALAN)} unit\n")

    buat_grafik_garis()
    buat_grafik_batang()
    buat_figur_subplot()


if __name__ == "__main__":
    main()
