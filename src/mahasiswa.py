
# Fitur pengelolaan data mahasiswa

import data
from helper import judul, input_teks, konfirmasi


def tambah_data():
    judul("Tambah Data Mahasiswa")

    nim = input_teks("NIM  : ")

    while not nim.isdigit() or len(nim) != 9:
        print("NIM harus terdiri dari 9 angka.")
        nim = input_teks("NIM  : ")

    while data.cari_mahasiswa(nim) != None:
        print("NIM sudah terdaftar.")
        nim = input_teks("NIM  : ")

        while not nim.isdigit() or len(nim) != 9:
            print("NIM harus terdiri dari 9 angka.")
            nim = input_teks("NIM  : ")

    nama = input_teks("Nama : ")

    print("\nPeriksa data berikut:")
    print("NIM  :", nim)
    print("Nama :", nama)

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

        data.daftar_mahasiswa.append(mahasiswa_baru)
        print("Data mahasiswa berhasil ditambahkan.")

    else:
        print("Penambahan data dibatalkan.")


def tampilkan_data():
    judul("Data Mahasiswa")

    if len(data.daftar_mahasiswa) == 0:
        print("Belum ada data mahasiswa.")

    else:
        nomor = 1

        for mahasiswa in data.daftar_mahasiswa:
            angkatan = "20" + mahasiswa["nim"][:2]

            print(nomor, mahasiswa["nim"], angkatan, mahasiswa["nama"])
            nomor += 1

        print("Total mahasiswa:", len(data.daftar_mahasiswa))


def hapus_data():
    judul("Hapus Data Mahasiswa")

    mahasiswa = data.pilih_mahasiswa()

    if mahasiswa != None:
        if konfirmasi("Yakin menghapus " + mahasiswa["nama"] + "?"):
            data.daftar_mahasiswa.remove(mahasiswa)

            # Menghapus mahasiswa dari daftar peserta aktivitas
            for aktivitas in data.daftar_aktivitas:
                if mahasiswa["nim"] in aktivitas["peserta"]:
                    aktivitas["peserta"].remove(mahasiswa["nim"])

            print("Data mahasiswa berhasil dihapus.")

        else:
            print("Penghapusan dibatalkan.")
