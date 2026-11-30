
# Program utama Sistem Pendataan Kehadiran dan Aktivitas Mahasiswa

import mahasiswa
import kehadiran
import aktivitas
import nilai

from helper import judul, garis, input_angka


def tampilkan_menu():
    judul("Sistem Pendataan Kehadiran dan Aktivitas")
    print("1. Tambah Data Mahasiswa")
    print("2. Tampilkan Data Mahasiswa")
    print("3. Hapus Data Mahasiswa")
    print("4. Catat Kehadiran")
    print("5. Catat Aktivitas Akademik")
    print("6. Rekap Kehadiran")
    print("7. Laporan Aktivitas")
    print("8. Input Nilai")
    print("9. Rekap Nilai")
    print("0. Keluar")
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
            kehadiran.rekap_kehadiran()

        elif pilihan == 7:
            aktivitas.laporan_aktivitas()

        elif pilihan == 8:
            nilai.input_nilai()

        elif pilihan == 9:
            nilai.rekap_nilai()

        elif pilihan == 0:
            print("Terima kasih telah menggunakan program.")

        if pilihan != 0:
            input("\nTekan Enter untuk kembali ke menu.")


main()
