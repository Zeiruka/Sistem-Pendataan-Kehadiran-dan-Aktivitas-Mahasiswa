# Program utama Sistem Pendataan Kehadiran dan Aktivitas Mahasiswa

import mahasiswa
import kehadiran
import aktivitas
import nilai

from helper import judul, garis, input_angka


def tampilkan_menu():
    judul("Sistem Pendataan Kehadiran dan Aktivitas")

    print("\n[ DATA MAHASISWA ]")
    print("1. Tambah Data Mahasiswa")
    print("2. Tampilkan Data Mahasiswa")
    print("3. Hapus Data Mahasiswa")

    print("\n[ INPUT DATA ]")
    print("4. Catat Kehadiran")
    print("5. Catat Aktivitas Akademik")
    print("6. Input Nilai")

    print("\n[ REKAP DAN LAPORAN ]")
    print("7. Rekap Kehadiran")
    print("8. Laporan Aktivitas")
    print("9. Rekap Nilai")

    print("\n[ KELUAR ]")
    print("0. Keluar\n")

    garis()


def main():
    pilihan = -1

    while pilihan != 0:
        tampilkan_menu()

        pilihan = input_angka("Pilih menu (0-9): ", 0, 9)

        if pilihan == 1:
            mahasiswa.tambah_data()

        elif pilihan == 2:
            mahasiswa.tampilkan_data()

        elif pilihan == 3:
            mahasiswa.hapus_data()

        elif pilihan == 4:
            kehadiran.catat_kehadiran()

        elif pilihan == 5:
            aktivitas.catat_aktivitas()

        elif pilihan == 6:
            nilai.input_nilai()

        elif pilihan == 7:
            kehadiran.rekap_kehadiran()

        elif pilihan == 8:
            aktivitas.laporan_aktivitas()

        elif pilihan == 9:
            nilai.rekap_nilai()

        elif pilihan == 0:
            print("\nTerima kasih telah menggunakan program.")

        if pilihan != 0:
            input("\nTekan Enter untuk kembali ke menu.")


if __name__ == "__main__":
    main()






# CATATAN MATERI MODUL MAIN

# 1. IMPORT
# import digunakan untuk memanggil modul lain agar fungsi
# di dalamnya dapat digunakan pada program utama.
# Contoh: import mahasiswa untuk menggunakan fungsi
# tambah_data(), tampilkan_data(), dan hapus_data().

# 2. FUNGSI MAIN
# main() merupakan fungsi utama yang mengatur jalannya
# program, mulai dari menampilkan menu hingga menjalankan
# fitur sesuai pilihan pengguna.

# 3. WHILE
# while digunakan untuk mengulang tampilan menu selama
# pilihan pengguna tidak sama dengan 0.

# 4. INPUT DAN VALIDASI
# input_angka() digunakan untuk menerima pilihan menu
# sekaligus memastikan angka berada dalam rentang 0 sampai 9.

# 5. IF, ELIF, DAN ELSE
# if dan elif digunakan untuk menentukan perintah yang
# dijalankan berdasarkan pilihan pengguna.

# 6. PEMANGGILAN FUNGSI
# NamaModul.nama_fungsi() digunakan untuk menjalankan
# fungsi yang terdapat di dalam modul lain.
# Contoh: mahasiswa.tambah_data().

# 7. OPERATOR PERBANDINGAN
# != digunakan untuk memeriksa apakah dua nilai tidak sama.
# == digunakan untuk memeriksa apakah dua nilai sama.

# 8. IF __NAME__ == "__MAIN__"
# Digunakan untuk memastikan fungsi main() hanya dijalankan
# ketika file ini dijalankan secara langsung,
# bukan ketika diimpor oleh modul lain.

# 9. ALUR PROGRAM
# Program menampilkan menu utama, menerima pilihan pengguna,
# kemudian menjalankan fitur dari modul mahasiswa, kehadiran,
# aktivitas, atau nilai.
# Setelah fitur selesai, pengguna menekan Enter untuk
# kembali ke menu utama.
# Program berhenti ketika pengguna memilih angka 0.