
# Fitur pencatatan dan rekap nilai mahasiswa

import data
from helper import judul, input_angka


bobot_proyek = 50
bobot_tugas = 20
bobot_uts = 15
bobot_uas = 15


def input_nilai():
    judul("Input Nilai Mahasiswa")

    mahasiswa = data.pilih_mahasiswa()

    if mahasiswa == None:
        return

    print("Mahasiswa:", mahasiswa["nama"])

    print("\nKomponen Penilaian:")
    print("1. Proyek (50%)")
    print("2. Tugas (20%)")
    print("3. UTS (15%)")
    print("4. UAS (15%)")

    pilihan = input_angka("Pilih komponen: ", 1, 4)

    if pilihan == 1:
        nilai = input_angka("Nilai Proyek (0-100): ", 0, 100)
        mahasiswa["nilai"]["proyek"].append(nilai)
        print("Nilai Proyek berhasil ditambahkan.")

    elif pilihan == 2:
        nilai = input_angka("Nilai Tugas (0-100): ", 0, 100)
        mahasiswa["nilai"]["tugas"].append(nilai)
        print("Nilai Tugas berhasil ditambahkan.")

    elif pilihan == 3:
        nilai = input_angka("Nilai UTS (0-100): ", 0, 100)
        mahasiswa["nilai"]["uts"] = nilai
        print("Nilai UTS berhasil disimpan.")

    elif pilihan == 4:
        nilai = input_angka("Nilai UAS (0-100): ", 0, 100)
        mahasiswa["nilai"]["uas"] = nilai
        print("Nilai UAS berhasil disimpan.")


def hitung_nilai_akhir(mahasiswa):
    nilai = mahasiswa["nilai"]

    if len(nilai["proyek"]) == 0:
        return None

    if len(nilai["tugas"]) == 0:
        return None

    if nilai["uts"] == None or nilai["uas"] == None:
        return None

    rata_proyek = sum(nilai["proyek"]) / len(nilai["proyek"])
    rata_tugas = sum(nilai["tugas"]) / len(nilai["tugas"])

    nilai_akhir = (
        rata_proyek * bobot_proyek / 100
        + rata_tugas * bobot_tugas / 100
        + nilai["uts"] * bobot_uts / 100
        + nilai["uas"] * bobot_uas / 100
    )

    return nilai_akhir


def rekap_nilai():
    judul("Rekap Nilai Mahasiswa")

    if len(data.daftar_mahasiswa) == 0:
        print("Belum ada data mahasiswa.")
        return

    for mahasiswa in data.daftar_mahasiswa:
        nilai = mahasiswa["nilai"]

        print("\n", mahasiswa["nim"], "-", mahasiswa["nama"])

        if len(nilai["proyek"]) > 0:
            rata_proyek = sum(nilai["proyek"]) / len(nilai["proyek"])
            print("Rata-rata Proyek:", round(rata_proyek, 2))
        else:
            print("Proyek: Belum ada nilai")

        if len(nilai["tugas"]) > 0:
            rata_tugas = sum(nilai["tugas"]) / len(nilai["tugas"])
            print("Rata-rata Tugas:", round(rata_tugas, 2))
        else:
            print("Tugas: Belum ada nilai")

        if nilai["uts"] == None:
            print("UTS: Belum ada nilai")
        else:
            print("UTS:", nilai["uts"])

        if nilai["uas"] == None:
            print("UAS: Belum ada nilai")
        else:
            print("UAS:", nilai["uas"])

        nilai_akhir = hitung_nilai_akhir(mahasiswa)

        if nilai_akhir == None:
            print("Nilai akhir: Belum lengkap")

        else:
            print("Nilai akhir:", round(nilai_akhir, 2))

            if nilai_akhir >= 85:
                predikat = "A"
            elif nilai_akhir >= 75:
                predikat = "B"
            elif nilai_akhir >= 65:
                predikat = "C"
            elif nilai_akhir >= 50:
                predikat = "D"
            else:
                predikat = "E"

            print("Predikat:", predikat)
