
# Fitur pencatatan dan rekap nilai mahasiswa

import data
from helper import judul, input_angka, konfirmasi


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

    while True:
        print("\nKomponen Penilaian:")
        print("1. Proyek (50%)")
        print("2. Tugas (20%)")
        print("3. UTS (15%)")
        print("4. UAS (15%)")

        pilihan = input_angka("Pilih komponen: ", 1, 4)

        if pilihan == 1:
            nilai = input_angka("Nilai Rata-rata Proyek (0-100): ", 0, 100)
            mahasiswa["nilai"]["proyek"] = nilai
            print("Nilai Proyek berhasil disimpan.")

        elif pilihan == 2:
            nilai = input_angka("Nilai Rata-rata Tugas (0-100): ", 0, 100)
            mahasiswa["nilai"]["tugas"] = nilai
            print("Nilai Tugas berhasil disimpan.")

        elif pilihan == 3:
            nilai = input_angka("Nilai UTS (0-100): ", 0, 100)
            mahasiswa["nilai"]["uts"] = nilai
            print("Nilai UTS berhasil disimpan.")

        elif pilihan == 4:
            nilai = input_angka("Nilai UAS (0-100): ", 0, 100)
            mahasiswa["nilai"]["uas"] = nilai
            print("Nilai UAS berhasil disimpan.")

        if not konfirmasi("\nIngin input komponen nilai lainnya?"):
            print("Kembali ke menu utama.")
            break


def hitung_nilai_akhir(mahasiswa):
    nilai = mahasiswa["nilai"]

    if nilai["proyek"] == None:
        return None

    if nilai["tugas"] == None:
        return None

    if nilai["uts"] == None or nilai["uas"] == None:
        return None

    nilai_akhir = (
        nilai["proyek"] * bobot_proyek / 100
        + nilai["tugas"] * bobot_tugas / 100
        + nilai["uts"] * bobot_uts / 100
        + nilai["uas"] * bobot_uas / 100
    )

    return nilai_akhir


def rekap_nilai():
    judul("Rekap Nilai Mahasiswa")

    if len(data.daftar_mahasiswa) == 0:
        print("Belum ada data mahasiswa.")
        return

    print(
        f"{'NIM':<12}"
        f"{'Nama Mahasiswa':<32}"
        f"{'Proyek':<9}"
        f"{'Tugas':<9}"
        f"{'UTS':<7}"
        f"{'UAS':<7}"
        f"{'Akhir':<9}"
        f"{'Predikat'}"
    )

    print("-" * 94)

    for mahasiswa in data.daftar_mahasiswa:
        nilai = mahasiswa["nilai"]

        proyek = str(nilai["proyek"]) if nilai["proyek"] != None else "-"
        tugas = str(nilai["tugas"]) if nilai["tugas"] != None else "-"
        uts = str(nilai["uts"]) if nilai["uts"] != None else "-"
        uas = str(nilai["uas"]) if nilai["uas"] != None else "-"

        nilai_akhir = hitung_nilai_akhir(mahasiswa)

        if nilai_akhir == None:
            akhir = "Belum ada"
            predikat = "-"

        else:
            akhir = str(round(nilai_akhir, 2))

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

        print(
            f"{mahasiswa['nim']:<12}"
            f"{mahasiswa['nama']:<32}"
            f"{proyek:<9}"
            f"{tugas:<9}"
            f"{uts:<7}"
            f"{uas:<7}"
            f"{akhir:<9}"
            f"{predikat}"
        )

    print("-" * 94)
    print("Bobot: Proyek 50% | Tugas 20% | UTS 15% | UAS 15%")
