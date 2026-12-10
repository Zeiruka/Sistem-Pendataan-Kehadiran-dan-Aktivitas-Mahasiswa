# Fitur pencatatan dan laporan aktivitas akademik

import data
from helper import judul, input_teks, input_tanggal, input_angka, konfirmasi


# Fungsi untuk mencatat aktivitas akademik mahasiswa
def catat_aktivitas():
    judul("Catat Aktivitas Akademik")

    # Memeriksa apakah data mahasiswa tersedia
    if len(data.daftar_mahasiswa) == 0:
        print("Belum ada data mahasiswa.")
        return

    # Mengulang proses jika pengguna ingin memperbaiki input
    while True:
        print("\nMasukkan informasi aktivitas.")

        tanggal = input_tanggal("Tanggal       : ")
        mata_kuliah = input_teks("Mata kuliah   : ")
        pertemuan = input_angka("Pertemuan ke  : ", 1, 20)
        keterangan = input_teks("Keterangan    : ")

        # Memeriksa apakah pertemuan sudah pernah dicatat
        for aktivitas in data.daftar_aktivitas:
            if (aktivitas["mata_kuliah"].lower() == mata_kuliah.lower()
                    and aktivitas["pertemuan"] == pertemuan):
                print("Aktivitas untuk pertemuan tersebut sudah dicatat.")
                return

        # Mengambil mahasiswa yang hadir pada tanggal tersebut
        peserta = []

        for mahasiswa in data.daftar_mahasiswa:
            for catatan in mahasiswa["kehadiran"]:
                if catatan["tanggal"] == tanggal and catatan["status"] == "H":
                    peserta.append(mahasiswa["nim"])

        # Memeriksa apakah ada mahasiswa yang hadir
        if len(peserta) == 0:
            print("\nBelum ada data mahasiswa yang hadir pada tanggal tersebut.")
            print("Silakan catat kehadiran mahasiswa terlebih dahulu.")
            print("Pastikan tanggal kehadiran sesuai dengan tanggal aktivitas.")
            return

        # Menampilkan nama mahasiswa yang menjadi peserta
        print("\nDaftar Peserta:")

        for nim in peserta:
            mahasiswa = data.cari_mahasiswa(nim)
            print("-", mahasiswa["nama"], "(", nim, ")")

        # Menampilkan kembali data sebelum disimpan
        judul("Periksa Data Aktivitas Akademik")
        print("Tanggal       :", tanggal)
        print("Mata kuliah   :", mata_kuliah)
        print("Pertemuan ke  :", pertemuan)
        print("Keterangan    :", keterangan)
        print("Jumlah peserta:", len(peserta))

        # Meminta konfirmasi sebelum menyimpan data
        if konfirmasi("\nApakah data sudah benar?"):
            aktivitas_baru = {
                "tanggal": tanggal,
                "mata_kuliah": mata_kuliah,
                "pertemuan": pertemuan,
                "keterangan": keterangan,
                "peserta": peserta
            }

            data.daftar_aktivitas.append(aktivitas_baru)
            print("\nAktivitas akademik berhasil disimpan.")
            break

        else:
            print("\nData belum disimpan.")

            # Memberikan pilihan untuk mengisi ulang atau membatalkan
            if not konfirmasi("Ingin mengisi ulang data?"):
                print("Pencatatan aktivitas dibatalkan.")
                break


# Fungsi untuk menampilkan laporan aktivitas akademik
def laporan_aktivitas():
    judul("Laporan Aktivitas Akademik")

    # Memeriksa apakah terdapat data aktivitas
    if len(data.daftar_aktivitas) == 0:
        print("Belum ada aktivitas akademik.")
        return

    nomor = 1

    # Mengulang seluruh data aktivitas yang tersimpan
    for aktivitas in data.daftar_aktivitas:
        print("\nAktivitas ke-", nomor)
        print("-" * 55)

        print("Tanggal       :", aktivitas["tanggal"])
        print("Mata kuliah   :", aktivitas["mata_kuliah"])
        print("Pertemuan ke  :", aktivitas["pertemuan"])
        print("Keterangan    :", aktivitas["keterangan"])
        print("Jumlah peserta:", len(aktivitas["peserta"]))

        # Menampilkan nama peserta berdasarkan NIM
        print("\nDaftar Peserta:")

        for nim in aktivitas["peserta"]:
            mahasiswa = data.cari_mahasiswa(nim)

            if mahasiswa != None:
                print("-", mahasiswa["nama"], "(", nim, ")")

        nomor += 1




# ========================================================
#                          CATATAN
# ========================================================

# 1. IMPORT MODUL
# - import data:
#   Menghubungkan modul aktivitas.py dengan data.py.
#   Digunakan untuk mengakses data mahasiswa,
#   data aktivitas, dan fungsi pencarian mahasiswa.

# - from helper import ...:
#   Mengambil fungsi bantuan dari helper.py agar
#   tidak perlu membuat fungsi input dan tampilan ulang.

# 2. FUNGSI catat_aktivitas()
# - Digunakan untuk mencatat aktivitas akademik mahasiswa.
# - Pengguna memasukkan tanggal, mata kuliah,
#   nomor pertemuan, dan keterangan.
# - Sistem memeriksa apakah aktivitas sudah pernah dicatat.
# - Sistem mengambil peserta berdasarkan data kehadiran.
# - Hanya mahasiswa dengan status H (Hadir) yang dimasukkan.
# - Data diperiksa dan dikonfirmasi sebelum disimpan.

# 3. FUNGSI laporan_aktivitas()
# - Digunakan untuk menampilkan aktivitas yang sudah disimpan.
# - Menampilkan tanggal, mata kuliah, pertemuan,
#   keterangan, jumlah peserta, dan nama peserta.
# - Nama peserta dicari menggunakan NIM melalui
#   fungsi cari_mahasiswa() dari data.py.

# 4. KONSEP PYTHON YANG DIGUNAKAN

# - import:
#   Menghubungkan atau mengambil modul lain.

# - def:
#   Digunakan untuk membuat atau mendefinisikan fungsi.

# - if dan else:
#   Digunakan untuk memeriksa kondisi dan menentukan
#   tindakan berdasarkan hasil pemeriksaan.

# - for:
#   Digunakan untuk mengulang setiap data dalam list.

# - while True:
#   Membuat perulangan yang berjalan terus sampai
#   dihentikan menggunakan break atau return.

# - return:
#   Mengakhiri fungsi. Dapat digunakan untuk
#   mengembalikan nilai atau keluar dari fungsi.

# - break:
#   Menghentikan perulangan.

# - len():
#   Menghitung jumlah elemen dalam list.

# - append():
#   Menambahkan data baru ke dalam list.

# - lower():
#   Mengubah seluruh huruf menjadi huruf kecil.

# - strip():
#   Menghapus spasi di awal dan akhir teks.

# - None:
#   Menandakan bahwa suatu variabel belum memiliki nilai.

# - ==:
#   Membandingkan apakah dua nilai sama.

# - !=:
#   Membandingkan apakah dua nilai berbeda.

# - and:
#   Menggabungkan dua kondisi. Keduanya harus benar
#   agar hasil pemeriksaan bernilai True.

# 5. STRUKTUR DATA YANG DIGUNAKAN

# - List:
#   Digunakan untuk menyimpan kumpulan data peserta
#   dan kumpulan aktivitas akademik.

# - Dictionary:
#   Digunakan untuk menyimpan informasi aktivitas
#   dalam bentuk pasangan key dan value.

# Contoh dictionary aktivitas:

# {
#     "tanggal": "10-12-2026",
#     "mata_kuliah": "Dasar Pemrograman",
#     "pertemuan": 1,
#     "keterangan": "Pengenalan Python",
#     "peserta": ["261712046", "261712065"]
# }

# 6. HUBUNGAN ANTARMODUL

# - data.py:
#   Menyimpan data mahasiswa dan aktivitas akademik.

# - helper.py:
#   Menyediakan fungsi bantuan untuk input,
#   validasi, konfirmasi, dan tampilan.

# - kehadiran.py:
#   Menyediakan data kehadiran mahasiswa yang
#   digunakan untuk menentukan peserta aktivitas.

# - aktivitas.py:
#   Mengelola pencatatan dan laporan aktivitas akademik.

# 7. ALUR KERJA MODUL

# Input aktivitas
#        |
#        v
# Pemeriksaan data aktivitas
#        |
#        v
# Pengambilan peserta dari data kehadiran
#        |
#        v
# Pemeriksaan dan konfirmasi
#        |
#        v
# Penyimpanan ke data.daftar_aktivitas
#        |
#        v
# Data dapat ditampilkan melalui laporan aktivitas

# ========================================================

