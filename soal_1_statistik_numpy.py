"""Soal Praktik 1 - Statistik Dasar dengan NumPy.

Program membuat array angka 1 sampai 100 lalu menghitung mean,
median, standar deviasi, nilai minimum, dan maksimum. Setelah itu
dibuat matriks acak 5x4 dan dihitung jumlah per baris dan per kolom.

Jalankan: python soal_1_statistik_numpy.py
"""

import numpy as np


# Menghitung dan menampilkan statistik array 1 sampai 100.
def statistik_array():
    angka = np.arange(1, 101)
    print("=== Statistik Array 1-100 ===")
    print(f"Jumlah data      : {angka.size}")
    print(f"Mean (rata-rata) : {np.mean(angka):.2f}")
    print(f"Median           : {np.median(angka):.2f}")
    print(f"Standar deviasi  : {np.std(angka):.2f}")
    print(f"Nilai minimum    : {np.min(angka)}")
    print(f"Nilai maksimum   : {np.max(angka)}")


# Membuat matriks acak 5x4 dan menghitung jumlah baris dan kolom.
def statistik_matriks():
    # Seed tetap agar hasil acak selalu sama setiap program dijalankan.
    np.random.seed(42)
    matriks = np.random.randint(1, 101, size=(5, 4))
    print("\n=== Matriks Acak 5x4 ===")
    print(matriks)
    # axis=1 menjumlahkan menyamping (per baris).
    print(f"Jumlah per baris : {np.sum(matriks, axis=1)}")
    # axis=0 menjumlahkan ke bawah (per kolom).
    print(f"Jumlah per kolom : {np.sum(matriks, axis=0)}")


# Titik masuk program: jalankan kedua bagian statistik.
def main():
    statistik_array()
    statistik_matriks()


if __name__ == "__main__":
    main()
