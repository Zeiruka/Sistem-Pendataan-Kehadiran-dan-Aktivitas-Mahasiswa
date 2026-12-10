# Fitur pengelolaan data mahasiswa

import data
from helper import judul, input_teks, konfirmasi


# Menambahkan data mahasiswa baru ke dalam daftar mahasiswa
def tambah_data():
    judul("Tambah Data Mahasiswa")

    # Meminta NIM dan memastikan input tidak kosong
    nim = input_teks("NIM  : ")

    # Memastikan NIM hanya terdiri dari 9 angka
    while not nim.isdigit() or len(nim) != 9:
        print("NIM harus terdiri dari 9 angka.")
        nim = input_teks("NIM  : ")

    # Memeriksa apakah NIM sudah terdaftar
    while data.cari_mahasiswa(nim) != None:
        print("NIM sudah terdaftar.")
        nim = input_teks("NIM  : ")

        # Memastikan NIM baru tetap terdiri dari 9 angka
        while not nim.isdigit() or len(nim) != 9:
            print("NIM harus terdiri dari 9 angka.")
            nim = input_teks("NIM  : ")

    # Meminta nama mahasiswa
    nama = input_teks("Nama : ")

    # Menampilkan data untuk diperiksa sebelum disimpan
    print("\nPeriksa data berikut:")
    print("NIM  :", nim)
    print("Nama :", nama)

    # Meminta konfirmasi sebelum menambahkan data
    if konfirmasi("Simpan data?"):
        mahasiswa_baru = {
            "nim": nim,
            "nama": nama,
            "kehadiran": [],
            "nilai": {
                "proyek": None,
                "tugas": None,
                "uts": None,
                "uas": None
            }
        }

        # Menambahkan data mahasiswa baru ke dalam list
        data.daftar_mahasiswa.append(mahasiswa_baru)
        print("Data mahasiswa berhasil ditambahkan.")

    else:
        print("Penambahan data dibatalkan.")


# Menampilkan seluruh data mahasiswa yang tersimpan
def tampilkan_data():
    judul("Data Mahasiswa")

    # Memeriksa apakah terdapat data mahasiswa
    if len(data.daftar_mahasiswa) == 0:
        print("Belum ada data mahasiswa.")

    else:
        nomor = 1

        # Menampilkan data setiap mahasiswa
        for mahasiswa in data.daftar_mahasiswa:
            # Mengambil dua angka pertama NIM untuk menentukan angkatan
            angkatan = "20" + mahasiswa["nim"][:2]

            print(nomor, mahasiswa["nim"], angkatan, mahasiswa["nama"])
            nomor += 1

        # Menampilkan jumlah seluruh mahasiswa
        print("Total mahasiswa:", len(data.daftar_mahasiswa))


# Menghapus data mahasiswa dari daftar mahasiswa
def hapus_data():
    judul("Hapus Data Mahasiswa")

    # Memilih mahasiswa berdasarkan NIM
    mahasiswa = data.pilih_mahasiswa()

    # Memeriksa apakah mahasiswa ditemukan
    if mahasiswa != None:

        # Meminta konfirmasi sebelum menghapus data
        if konfirmasi("Yakin menghapus " + mahasiswa["nama"] + "?"):
            data.daftar_mahasiswa.remove(mahasiswa)

            # Menghapus NIM mahasiswa dari daftar peserta aktivitas
            for aktivitas in data.daftar_aktivitas:
                if mahasiswa["nim"] in aktivitas["peserta"]:
                    aktivitas["peserta"].remove(mahasiswa["nim"])

            print("Data mahasiswa berhasil dihapus.")

        else:
            print("Penghapusan dibatalkan.")


# CATATAN MATERI MODUL MAHASISWA

# 1. IMPORT
# import data digunakan untuk mengakses data dan fungsi
# yang terdapat dalam modul data.py.
# from helper import digunakan untuk mengambil fungsi
# tertentu dari modul helper.py.


# 2. FUNGSI (def)
# def digunakan untuk membuat fungsi yang berisi kumpulan
# perintah dan dapat dipanggil kembali.
#
# tambah_data()   : Menambahkan data mahasiswa.
# tampilkan_data(): Menampilkan data mahasiswa.
# hapus_data()    : Menghapus data mahasiswa.


# 3. ISDIGIT()
# isdigit() digunakan untuk memeriksa apakah seluruh
# karakter dalam string merupakan angka.
# Menghasilkan True jika seluruh karakter berupa angka.


# 4. LEN()
# len() digunakan untuk menghitung jumlah karakter
# atau jumlah data dalam suatu list.
# Contoh: len(nim) dan len(data.daftar_mahasiswa).


# 5. OPERATOR LOGIKA NOT DAN OR
# not digunakan untuk membalikkan nilai kondisi.
# or digunakan jika salah satu kondisi bernilai True.
# Pada modul ini digunakan untuk memvalidasi NIM.


# 6. OPERATOR PERBANDINGAN
# == digunakan untuk memeriksa apakah dua nilai sama.
# != digunakan untuk memeriksa apakah dua nilai berbeda.
# Pada modul ini digunakan untuk memeriksa keberadaan data.


# 7. WHILE
# while digunakan untuk mengulang perintah selama
# kondisi yang ditentukan masih bernilai True.
# Pada modul ini digunakan untuk memastikan NIM valid
# dan tidak terdaftar sebelumnya.


# 8. IF, ELSE
# if digunakan untuk memeriksa suatu kondisi.
# else dijalankan ketika kondisi if tidak terpenuhi.


# 9. DICTIONARY
# Dictionary menyimpan data dalam pasangan key dan value.
# Pada modul ini mahasiswa_baru merupakan dictionary
# yang menyimpan NIM, nama, kehadiran, dan nilai mahasiswa.


# 10. LIST
# List digunakan untuk menyimpan kumpulan data.
# daftar_mahasiswa merupakan list yang berisi data mahasiswa.
# daftar_aktivitas merupakan list yang berisi aktivitas akademik.


# 11. APPEND()
# append() digunakan untuk menambahkan data ke bagian
# akhir sebuah list.
# Contoh: data.daftar_mahasiswa.append(mahasiswa_baru).


# 12. REMOVE()
# remove() digunakan untuk menghapus data tertentu
# dari sebuah list.
# Contoh: data.daftar_mahasiswa.remove(mahasiswa).


# 13. OPERATOR IN
# in digunakan untuk memeriksa apakah suatu nilai
# terdapat di dalam kumpulan data.
# Contoh: mahasiswa["nim"] in aktivitas["peserta"].


# 14. SLICING STRING
# [:2] digunakan untuk mengambil karakter dari awal
# string sampai sebelum indeks ke-2.
# Contoh: mahasiswa["nim"][:2] mengambil dua angka
# pertama dari NIM.


# 15. OPERATOR PENJUMLAHAN STRING
# Operator + dapat digunakan untuk menggabungkan string.
# Contoh: "20" + mahasiswa["nim"][:2].


# 16. OPERATOR INCREMENT
# += digunakan untuk menambahkan nilai ke variabel.
# Contoh: nomor += 1 berarti nomor bertambah satu.


# 17. NONE
# None menunjukkan bahwa suatu variabel belum memiliki nilai.
# Pada modul ini digunakan untuk memeriksa apakah
# mahasiswa berhasil ditemukan.


# 18. ALUR MODUL MAHASISWA
# tambah_data() menerima NIM dan nama, memvalidasi data,
# meminta konfirmasi, kemudian menyimpan mahasiswa.
#
# tampilkan_data() mengambil data mahasiswa dan
# menampilkan NIM, angkatan, nama, serta jumlah mahasiswa.
#
# hapus_data() memilih mahasiswa, meminta konfirmasi,
# menghapus data mahasiswa, dan menghapus NIM mahasiswa
# dari daftar peserta aktivitas akademik.
#
# Modul ini menggunakan data.py untuk mengakses dan
# mengelola penyimpanan data serta helper.py untuk
# tampilan dan validasi input.
