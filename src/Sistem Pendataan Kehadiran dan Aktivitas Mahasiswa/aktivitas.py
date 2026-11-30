# Fitur pencatatan dan laporan aktivitas akademik

import data
from helper import judul, input_angka


def catat_aktivitas():
    judul("Catat Aktivitas Akademik")
    mahasiswa = data.pilih_mahasiswa()

    if mahasiswa == None:
        return

    print("Mahasiswa:", mahasiswa["nama"])
    print("\nJenis aktivitas:")

    nomor = 1
    for jenis in data.jenis_aktivitas:
        print(nomor, jenis)
        nomor += 1

    pilihan = input_angka("Pilih jenis aktivitas: ", 1, len(data.jenis_aktivitas))
    jenis = data.jenis_aktivitas[pilihan - 1]

    keterangan = input("Keterangan aktivitas: ")
    nilai = input_angka("Nilai (0-100): ", 0, 100)

    aktivitas_baru = {
        "jenis": jenis,
        "keterangan": keterangan,
        "nilai": nilai
    }

    mahasiswa["aktivitas"].append(aktivitas_baru)
    print("Aktivitas berhasil dicatat.")


def laporan_aktivitas():
    judul("Laporan Aktivitas Akademik")

    for mahasiswa in data.daftar_mahasiswa:
        print("\n", mahasiswa["nim"], "-", mahasiswa["nama"])

        if len(mahasiswa["aktivitas"]) == 0:
            print("Belum ada aktivitas.")
        else:
            total_nilai = 0

            for aktivitas in mahasiswa["aktivitas"]:
                print("-", aktivitas["jenis"], "-", aktivitas["keterangan"],
                      "-", aktivitas["nilai"])
                total_nilai += aktivitas["nilai"]

            rata_rata = total_nilai / len(mahasiswa["aktivitas"])
            print("Rata-rata nilai:", round(rata_rata, 1))

            if rata_rata >= 90:
                predikat = "Sangat Baik"
            elif rata_rata >= 75:
                predikat = "Baik"
            elif rata_rata >= 60:
                predikat = "Cukup"
            else:
                predikat = "Perlu Pembinaan"

            print("Predikat:", predikat)
