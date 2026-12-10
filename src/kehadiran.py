# Fitur pencatatan dan rekap kehadiran

import data
from helper import judul, input_tanggal


# Mencatat status kehadiran seluruh mahasiswa berdasarkan tanggal
def catat_kehadiran():
    judul("Catat Kehadiran")

    # Memeriksa apakah data mahasiswa tersedia
    if len(data.daftar_mahasiswa) == 0:
        print("Belum ada data mahasiswa.")
        return

    # Meminta tanggal kehadiran melalui fungsi helper
    tanggal = input_tanggal("Masukkan tanggal (DD-MM-YYYY): ")

    # Memeriksa apakah tanggal sudah pernah dicatat
    for mahasiswa in data.daftar_mahasiswa:
        for catatan in mahasiswa["kehadiran"]:
            if catatan["tanggal"] == tanggal:
                print("Kehadiran tanggal tersebut sudah dicatat.")
                return

    print("\nMasukkan status kehadiran setiap mahasiswa.")
    print("H = Hadir, I = Izin, S = Sakit, A = Alpa")

    # Menyiapkan list sementara untuk menampung catatan kehadiran
    daftar_catatan = []

    # Meminta status kehadiran setiap mahasiswa
    for mahasiswa in data.daftar_mahasiswa:
        status = input(mahasiswa["nim"] + " - " + mahasiswa["nama"] + " : ")
        status = status.strip().upper()

        # Memastikan status yang dimasukkan sesuai pilihan
        while status not in ["H", "I", "S", "A"]:
            print("Status hanya boleh H, I, S, atau A.")
            status = input("Masukkan status: ").strip().upper()

        # Membuat dictionary berisi tanggal dan status kehadiran
        catatan = {
            "tanggal": tanggal,
            "status": status
        }

        # Menambahkan data mahasiswa dan catatannya ke list sementara
        daftar_catatan.append({
            "mahasiswa": mahasiswa,
            "catatan": catatan
        })

    # Menampilkan data kehadiran sebelum disimpan
    print("\nPeriksa data kehadiran:")

    for data_catatan in daftar_catatan:
        mahasiswa = data_catatan["mahasiswa"]
        catatan = data_catatan["catatan"]
        print(mahasiswa["nama"], "-", catatan["status"])

    # Meminta konfirmasi sebelum menyimpan data
    jawaban = input("Simpan data kehadiran? (y/n): ")

    if jawaban.strip().lower() == "y":
        # Menyimpan catatan kehadiran ke data masing-masing mahasiswa
        for data_catatan in daftar_catatan:
            mahasiswa = data_catatan["mahasiswa"]
            catatan = data_catatan["catatan"]
            mahasiswa["kehadiran"].append(catatan)

        print("Kehadiran berhasil dicatat.")
    else:
        print("Pencatatan kehadiran dibatalkan.")


# Menghitung dan menampilkan rekap kehadiran setiap mahasiswa
def rekap_kehadiran():
    judul("Rekap Kehadiran")

    # Memeriksa apakah data mahasiswa tersedia
    if len(data.daftar_mahasiswa) == 0:
        print("Belum ada data mahasiswa.")
        return

    # Menampilkan judul kolom tabel rekap kehadiran
    print(f"{'NIM':<12}{'Nama Mahasiswa':<34}{'H':<4}{'I':<4}{'S':<4}{'A':<4}{'Persen':<9}{'Keterangan'}")
    print("-" * 81)

    # Menghitung jumlah kehadiran setiap mahasiswa
    for mahasiswa in data.daftar_mahasiswa:
        hadir = 0
        izin = 0
        sakit = 0
        alpa = 0

        # Menghitung jumlah setiap status kehadiran
        for catatan in mahasiswa["kehadiran"]:
            if catatan["status"] == "H":
                hadir += 1
            elif catatan["status"] == "I":
                izin += 1
            elif catatan["status"] == "S":
                sakit += 1
            elif catatan["status"] == "A":
                alpa += 1

        # Menghitung total seluruh catatan kehadiran
        total = len(mahasiswa["kehadiran"])

        # Memeriksa apakah mahasiswa sudah memiliki catatan kehadiran
        if total == 0:
            persen_teks = "-"
            keterangan = "Belum ada data"
        else:
            # Menghitung persentase kehadiran mahasiswa
            persen = hadir / total * 100
            persen_teks = str(round(persen, 1)) + "%"

            # Membandingkan persentase dengan batas minimal kehadiran
            if persen >= data.batas_kehadiran:
                keterangan = "Memenuhi"
            else:
                keterangan = "Kurang"

        # Menampilkan hasil rekap kehadiran mahasiswa
        print(f"{mahasiswa['nim']:<12}{mahasiswa['nama']:<34}{hadir:<4}{izin:<4}{sakit:<4}{alpa:<4}{persen_teks:<9}{keterangan}")

    # Menampilkan batas minimal kehadiran
    print("-" * 90)
    print("\nBatas minimal kehadiran:", data.batas_kehadiran, "%")


# CATATAN MATERI MODUL KEHADIRAN

# 1. IMPORT
# import data digunakan untuk mengakses variabel dan fungsi
# yang terdapat dalam modul data.py.
# from helper import digunakan untuk mengambil fungsi tertentu
# dari modul helper.py.


# 2. LIST
# List digunakan untuk menyimpan kumpulan data dalam satu variabel.
# Ditandai dengan tanda kurung siku [].
# daftar_catatan merupakan list sementara untuk menampung
# data kehadiran sebelum disimpan.


# 3. DICTIONARY
# Dictionary digunakan untuk menyimpan data dalam pasangan key
# dan value. Ditandai dengan tanda kurung kurawal {}.
# Contoh: catatan["tanggal"] dan catatan["status"].


# 4. LEN()
# len() digunakan untuk menghitung jumlah data dalam list.
# Contoh: len(mahasiswa["kehadiran"]).


# 5. APPEND()
# append() digunakan untuk menambahkan data ke bagian akhir list.
# Contoh: mahasiswa["kehadiran"].append(catatan).


# 6. FOR
# for digunakan untuk melakukan perulangan pada setiap data.
# Pada modul ini digunakan untuk memeriksa data mahasiswa
# dan mengolah catatan kehadiran.


# 7. IF, ELIF, DAN ELSE
# if digunakan untuk memeriksa suatu kondisi.
# elif digunakan untuk memeriksa kondisi lainnya.
# else dijalankan jika kondisi sebelumnya tidak terpenuhi.


# 8. WHILE
# while digunakan untuk menjalankan perintah berulang
# selama kondisi yang ditentukan bernilai True.


# 9. RETURN
# return digunakan untuk menghentikan fungsi.
# Pada modul ini digunakan untuk menghentikan proses jika
# data mahasiswa belum tersedia atau tanggal sudah dicatat.


# 10. METHOD STRIP(), UPPER(), DAN LOWER()
# strip() menghapus spasi di awal dan akhir teks.
# upper() mengubah huruf menjadi huruf kapital.
# lower() mengubah huruf menjadi huruf kecil.


# 11. OPERATOR NOT IN
# not in digunakan untuk memeriksa apakah suatu nilai
# tidak terdapat dalam kumpulan data.


# 12. OPERATOR PERBANDINGAN
# == digunakan untuk memeriksa apakah dua nilai sama.
# >= digunakan untuk memeriksa apakah nilai lebih besar
# atau sama dengan nilai pembanding.


# 13. OPERATOR ARITMATIKA
# += digunakan untuk menambahkan nilai ke variabel.
# / digunakan untuk pembagian.
# * digunakan untuk perkalian.
# Contoh: hadir += 1 berarti jumlah hadir bertambah satu.


# 14. ROUND()
# round() digunakan untuk membulatkan angka.
# Contoh: round(persen, 1) membulatkan angka hingga
# satu angka di belakang koma.


# 15. STR()
# str() digunakan untuk mengubah nilai menjadi tipe data string.
# Pada modul ini digunakan agar angka persentase dapat
# digabungkan dengan simbol persen (%).


# 16. F-STRING
# f-string digunakan untuk memasukkan nilai variabel
# ke dalam teks menggunakan tanda {}.
# Contoh: f"{mahasiswa['nama']:<34}".


# 17. FORMAT TEKS TABEL
# Simbol < digunakan untuk mengatur teks agar rata kiri.
# Angka setelahnya menunjukkan lebar kolom.
# Contoh: {'NIM':<12} berarti teks NIM memiliki lebar 12 karakter.


# 18. ALUR MODUL KEHADIRAN
# catat_kehadiran() digunakan untuk mencatat status kehadiran,
# memeriksa data, dan menyimpan catatan setelah konfirmasi.
# rekap_kehadiran() digunakan untuk menghitung jumlah status,
# menghitung persentase, dan menampilkan keterangan kehadiran.
#
# Modul ini menggunakan data mahasiswa dari data.py
# serta fungsi tampilan dan validasi tanggal dari helper.py.
