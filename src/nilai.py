
# Fitur pencatatan dan rekap nilai mahasiswa

import data
from helper import judul, input_angka


bobot_proyek = 50
bobot_tugas = 20
bobot_uts = 15
bobot_uas = 15


def input_nilai():
    judul("Input Nilai Mahasiswa")

    if len(data.daftar_mahasiswa) == 0:
        print("Belum ada data mahasiswa.")
        return

    while True:
        print("\nDaftar Mahasiswa:")

        for i, mhs in enumerate(data.daftar_mahasiswa, 1):
            print(f"{i}. {mhs['nama']} - {mhs['nim']}")

        pilihan = input("\nPilih nomor atau masukkan NIM: ")

        mahasiswa = None

        if pilihan.isdigit() and 1 <= int(pilihan) <= len(data.daftar_mahasiswa):
            mahasiswa = data.daftar_mahasiswa[int(pilihan) - 1]
        else:
            mahasiswa = data.cari_mahasiswa(pilihan)

        if mahasiswa == None:
            print("Mahasiswa tidak ditemukan.")
            return

        print("\nMahasiswa:", mahasiswa["nama"])
        print("\nMasukkan seluruh komponen nilai.")

        # Mengisi semua nilai
        proyek = input_angka("Nilai Rata-rata Proyek (0-100): ", 0, 100)
        tugas = input_angka("Nilai Rata-rata Tugas (0-100): ", 0, 100)
        uts = input_angka("Nilai UTS (0-100): ", 0, 100)
        uas = input_angka("Nilai UAS (0-100): ", 0, 100)

        while True:
            judul("Periksa Nilai Mahasiswa")

            print("Nama   :", mahasiswa["nama"])
            print("Proyek :", proyek)
            print("Tugas  :", tugas)
            print("UTS    :", uts)
            print("UAS    :", uas)

            print("\n1. Simpan Nilai")
            print("2. Ubah Nilai")
            print("3. Batalkan")

            pilihan = input_angka("Pilih menu (1-3): ", 1, 3)

            if pilihan == 1:
                mahasiswa["nilai"]["proyek"] = proyek
                mahasiswa["nilai"]["tugas"] = tugas
                mahasiswa["nilai"]["uts"] = uts
                mahasiswa["nilai"]["uas"] = uas

                print("\nSeluruh nilai berhasil disimpan.")
                break

            elif pilihan == 2:
                print("\nPilih nilai yang ingin diubah.")
                print("1. Proyek")
                print("2. Tugas")
                print("3. UTS")
                print("4. UAS")

                ubah = input_angka("Pilih komponen (1-4): ", 1, 4)

                if ubah == 1:
                    proyek = input_angka("Nilai Rata-rata Proyek (0-100): ", 0, 100)

                elif ubah == 2:
                    tugas = input_angka("Nilai Rata-rata Tugas (0-100): ", 0, 100)

                elif ubah == 3:
                    uts = input_angka("Nilai UTS (0-100): ", 0, 100)

                elif ubah == 4:
                    uas = input_angka("Nilai UAS (0-100): ", 0, 100)

            elif pilihan == 3:
                print("\nPenginputan nilai dibatalkan.")
                break

        print("\n1. Kembali ke Menu Utama")
        print("2. Input Nilai Mahasiswa Berikutnya")

        lanjut = input_angka("Pilih menu (1-2): ", 1, 2)

        if lanjut == 1:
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
