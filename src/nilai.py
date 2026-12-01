
# Fitur pencatatan dan rekap nilai mahasiswa

import data
from helper import judul, input_angka


# Bobot setiap komponen nilai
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

        pilihan = input("\nPilih nomor atau masukkan NIM: ").strip()

        mahasiswa = None

        if pilihan.isdigit() and 1 <= int(pilihan) <= len(data.daftar_mahasiswa):
            mahasiswa = data.daftar_mahasiswa[int(pilihan) - 1]
        else:
            mahasiswa = data.cari_mahasiswa(pilihan)

        if mahasiswa is None:
            print("Mahasiswa tidak ditemukan.")
            return

        print("\nMahasiswa:", mahasiswa["nama"])
        print("\nMasukkan seluruh komponen nilai.")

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
                    proyek = input_angka(
                        "Nilai Rata-rata Proyek (0-100): ", 0, 100
                    )

                elif ubah == 2:
                    tugas = input_angka(
                        "Nilai Rata-rata Tugas (0-100): ", 0, 100
                    )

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

    if (
        nilai["proyek"] is None
        or nilai["tugas"] is None
        or nilai["uts"] is None
        or nilai["uas"] is None
    ):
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
        f"{'Nama Mahasiswa':<23}"
        f"{'Proyek':<8}"
        f"{'Tugas':<8}"
        f"{'UTS':<6}"
        f"{'UAS':<6}"
        f"{'Akhir':<8}"
        f"{'Predikat'}"
    )

    print("-" * 81)

    for mahasiswa in data.daftar_mahasiswa:
        nilai = mahasiswa["nilai"]

        nama = mahasiswa["nama"]

        if len(nama) > 20:
            nama = nama[:17] + "..."

        proyek = str(nilai["proyek"]) if nilai["proyek"] is not None else "-"
        tugas = str(nilai["tugas"]) if nilai["tugas"] is not None else "-"
        uts = str(nilai["uts"]) if nilai["uts"] is not None else "-"
        uas = str(nilai["uas"]) if nilai["uas"] is not None else "-"

        nilai_akhir = hitung_nilai_akhir(mahasiswa)

        if nilai_akhir is None:
            akhir = "-"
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
            f"{nama:<23}"
            f"{proyek:<8}"
            f"{tugas:<8}"
            f"{uts:<6}"
            f"{uas:<6}"
            f"{akhir:<8}"
            f"{predikat}"
        )

    print("-" * 81)
    print("Bobot: Proyek 50% | Tugas 20% | UTS 15% | UAS 15%")
