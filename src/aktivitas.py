
# Fitur pencatatan dan laporan aktivitas akademik

import data
from helper import judul, input_teks


def catat_aktivitas():
    judul("Catat Aktivitas Akademik")

    mahasiswa = data.pilih_mahasiswa()

    if mahasiswa == None:
        return

    print("Mahasiswa:", mahasiswa["nama"])

    nama_aktivitas = input_teks("Nama aktivitas: ")
    keterangan = input_teks("Keterangan: ")

    aktivitas_baru = {
        "nama": nama_aktivitas,
        "keterangan": keterangan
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
            nomor = 1

            for aktivitas in mahasiswa["aktivitas"]:
                print(str(nomor) + ". " + aktivitas["nama"])
                print("   Keterangan:", aktivitas["keterangan"])
                nomor += 1

            print("Total aktivitas:", len(mahasiswa["aktivitas"]))
