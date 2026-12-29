"""Soal Praktik 2 - DataFrame Karyawan dengan Pandas.

Program membuat DataFrame karyawan (nama, departemen, gaji, masa
kerja), menyaring gaji di atas Rp8.000.000, menghitung rata-rata gaji
per departemen dengan groupby, menambah kolom bonus 10% gaji, lalu
mengurutkan data berdasarkan gaji menurun.

Jalankan: python soal_2_dataframe_karyawan.py
"""

import pandas as pd


# Membuat DataFrame karyawan dari data contoh.
def buat_dataframe():
    data = {
        "nama": [
            "Andi Pratama",
            "Budi Santoso",
            "Dewi Anggraini",
            "Fitri Rahmawati",
            "Gilang Ramadhan",
            "Hana Kusuma",
            "Irfan Maulana",
            "Julia Habibah",
        ],
        "departemen": ["IT", "IT", "HRD", "Keuangan", "IT", "HRD", "Keuangan", "IT"],
        "gaji": [9500000, 7500000, 8200000, 6800000, 12000000, 5900000, 9100000, 10500000],
        "masa_kerja": [5, 3, 6, 2, 8, 1, 7, 4],
    }
    return pd.DataFrame(data)


# Menyaring karyawan dengan gaji di atas batas tertentu.
def saring_gaji(df, batas=8000000):
    return df[df["gaji"] > batas]


# Menghitung rata-rata gaji untuk tiap departemen.
def rata_rata_per_departemen(df):
    return df.groupby("departemen")["gaji"].mean()


# Titik masuk program: tampilkan hasil tiap langkah pengolahan.
def main():
    df = buat_dataframe()
    print("=== Data Karyawan ===")
    print(df.to_string(index=False))

    print("\n=== Karyawan dengan Gaji > Rp8.000.000 ===")
    print(saring_gaji(df).to_string(index=False))

    print("\n=== Rata-rata Gaji per Departemen ===")
    for departemen, rata_rata in rata_rata_per_departemen(df).items():
        print(f"{departemen:<10}: Rp{rata_rata:,.0f}")

    # Kolom bonus adalah 10% dari gaji tiap karyawan.
    df["bonus"] = df["gaji"] * 0.10
    df_urut = df.sort_values(by="gaji", ascending=False)
    print("\n=== Data dengan Bonus, Urut Gaji Menurun ===")
    print(df_urut.to_string(index=False))


if __name__ == "__main__":
    main()
