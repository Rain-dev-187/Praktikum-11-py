# Praktikum Pemrograman Python - Pertemuan 11

## Pengolahan dan Visualisasi Data

- **Nama:** [ISI NAMA]
- **NPM:** [ISI NPM]
- **Kelas:** [ISI KELAS]
- **Mata Kuliah:** Pemrograman Python
- **Program Studi:** Sistem Informasi

---

# A. Jawaban Soal Teori

## 1. Array NumPy dibanding List Python

List Python bisa berisi campuran tipe data, misalnya angka dan teks
sekaligus, tetapi hitungan matematika harus dilakukan satu per satu
dengan perulangan. Array NumPy hanya berisi satu tipe data yang sama
dan disimpan rapat di memori, sehingga hitungan seperti tambah,
rata-rata, dan jumlah bisa dilakukan sekaligus untuk semua isi dan
jauh lebih cepat. NumPy cocok untuk data angka dalam jumlah besar.

## 2. Broadcasting

Broadcasting adalah cara NumPy menghitung dua array yang ukurannya
berbeda. Array yang lebih kecil seolah-olah diperbanyak mengikuti
ukuran array yang lebih besar. Contohnya, array `[1, 2, 3]` ditambah
angka `10` menghasilkan `[11, 12, 13]`, dan matriks 3x3 ditambah
array `[1, 2, 3]` akan menambahkan array itu ke setiap barisnya.

## 3. Series dan DataFrame

Series adalah data satu kolom beserta label barisnya (indeks),
mirip satu kolom pada tabel. DataFrame adalah tabel utuh yang
terdiri dari banyak kolom, dan setiap kolomnya adalah sebuah
Series. Jadi, Series adalah satu kolom, sedangkan DataFrame adalah
seluruh tabelnya.

## 4. loc dan iloc

`loc` memilih data berdasarkan label, yaitu nama baris dan nama
kolom, misalnya `df.loc[0, "nama"]` atau `df.loc[:, "gaji"]`.
`iloc` memilih data berdasarkan nomor urut (posisi), misalnya
`df.iloc[0, 1]` untuk baris pertama kolom kedua. Singkatnya, `loc`
memakai nama, `iloc` memakai nomor posisi.

## 5. Nilai Hilang (Missing Value)

Nilai hilang adalah data kosong pada tabel. Nilai ini harus
ditangani karena bisa membuat hitungan salah atau program error,
misalnya rata-rata menjadi kosong jika ada satu data yang kosong.

Tiga cara menanganinya:

1. Menghapus baris yang kosong dengan `dropna()`.
2. Mengisi nilai kosong dengan angka tertentu, misalnya 0, memakai
   `fillna(0)`.
3. Mengisi nilai kosong dengan rata-rata atau nilai tengah kolom
   tersebut, memakai `fillna(df["kolom"].mean())`.

## 6. Memilih Jenis Grafik

- Grafik garis: untuk melihat perubahan dari waktu ke waktu,
  misalnya penjualan tiap bulan.
- Grafik batang: untuk membandingkan jumlah antar kelompok,
  misalnya penjualan tiap produk.
- Histogram: untuk melihat sebaran data angka, misalnya sebaran
  nilai ujian mahasiswa.
- Grafik scatter (titik): untuk melihat hubungan dua data angka,
  misalnya hubungan jam belajar dan nilai ujian.

## 7. Fungsi groupby

`groupby` mengelompokkan data berdasarkan nilai pada satu kolom,
lalu menghitung ringkasan untuk tiap kelompok. Contohnya,
`df.groupby("departemen")["gaji"].mean()` menghitung rata-rata gaji
untuk tiap departemen. Cara ini mirip membuat ringkasan per kelompok
tanpa perlu memisahkan data secara manual.

## 8. Figure dan Axes pada Matplotlib

Figure adalah seluruh gambar atau kanvasnya, seperti satu lembar
kertas. Axes adalah area grafik di dalam figure tempat garis atau
batang digambar, lengkap dengan sumbu x dan y. Satu figure bisa
berisi beberapa axes, misalnya dua grafik bertumpuk dalam satu
gambar dengan `plt.subplots(2, 1)`.

---

# B. Penjelasan Soal Praktik

## Soal 1 - Statistik Dasar dengan NumPy
File: `soal_1_statistik_numpy.py`

Array angka 1 sampai 100 dibuat dengan `np.arange()`, lalu dihitung
mean 50,50, median 50,50, standar deviasi 28,87, nilai minimum 1,
dan maksimum 100. Setelah itu dibuat matriks acak 5x4 dengan seed
42 agar hasilnya tetap, dan dihitung jumlah per baris
`[232, 252, 338, 102, 158]` serta jumlah per kolom
`[214, 280, 238, 350]`.

Jalankan: `python soal_1_statistik_numpy.py`

## Soal 2 - DataFrame Karyawan dengan Pandas
File: `soal_2_dataframe_karyawan.py`

DataFrame berisi 8 karyawan (nama, departemen, gaji, masa kerja).
Program menyaring 5 karyawan dengan gaji di atas Rp8.000.000,
menghitung rata-rata gaji per departemen dengan `groupby` (HRD
Rp7.050.000, IT Rp9.875.000, Keuangan Rp7.950.000), menambah kolom
bonus sebesar 10% gaji, lalu mengurutkan data berdasarkan gaji
menurun dengan Gilang Ramadhan di posisi teratas (Rp12.000.000).

Jalankan: `python soal_2_dataframe_karyawan.py`

## Soal 3 - Analisis Data Penjualan dari CSV
File: `soal_3_analisis_csv.py` (menghasilkan `penjualan.csv`)

Program membuat `penjualan.csv` berisi 10 produk, membacanya kembali
dengan Pandas, dan menambah kolom total (jumlah dikali harga).
Produk terlaris adalah Flashdisk 64GB sebanyak 60 unit, dan total
pendapatan seluruh produk adalah Rp127.040.000.

Jalankan: `python soal_3_analisis_csv.py`

## Soal 4 - Visualisasi Penjualan dengan Matplotlib
File: `soal_4_visualisasi_penjualan.py` (menghasilkan
`grafik_garis_penjualan.png`, `grafik_batang_penjualan.png`, dan
`grafik_subplot_penjualan.png`)

Data penjualan Januari sampai Juni (120, 145, 98, 167, 189, 210
unit; total 929 unit) digambar menjadi grafik garis, grafik batang,
dan figur berisi 2 subplot. Ketiga grafik disimpan sebagai berkas
PNG.

Jalankan: `python soal_4_visualisasi_penjualan.py`

## Soal 5 - Analisis Nilai Mahasiswa
File: `soal_5_analisis_nilai.py` (menghasilkan
`grafik_rata_rata_nilai.png`)

Data 10 mahasiswa dan nilai 3 mata kuliah dibuat dalam DataFrame.
Program menambah kolom rata-rata dan nilai huruf (A untuk rata-rata
85 ke atas, B 75, C 65, D 55, E di bawahnya). Hasilnya: nilai A
sebanyak 3 mahasiswa, B sebanyak 4, C sebanyak 2, dan D sebanyak 1.
Rata-rata tertinggi adalah Dewi dengan 91,67. Grafik batang
rata-rata tiap mahasiswa disimpan sebagai PNG.

Jalankan: `python soal_5_analisis_nilai.py`

---

# Bukti Hasil Run

## Soal Praktik 1
![Bukti Soal 1](bukti_praktikum_soal1.png)

## Soal Praktik 2
![Bukti Soal 2](bukti_praktikum_soal2.png)

## Soal Praktik 3
![Bukti Soal 3](bukti_praktikum_soal3.png)

## Soal Praktik 4
![Bukti Soal 4](bukti_praktikum_soal4.png)

### Grafik Garis Penjualan
![Grafik Garis Penjualan](grafik_garis_penjualan.png)

### Grafik Batang Penjualan
![Grafik Batang Penjualan](grafik_batang_penjualan.png)

### Figur 2 Subplot Penjualan
![Figur 2 Subplot Penjualan](grafik_subplot_penjualan.png)

## Soal Praktik 5
![Bukti Soal 5](bukti_praktikum_soal5.png)

### Grafik Rata-rata Nilai Mahasiswa
![Grafik Rata-rata Nilai](grafik_rata_rata_nilai.png)
