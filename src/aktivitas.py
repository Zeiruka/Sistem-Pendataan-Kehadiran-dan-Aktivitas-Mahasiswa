
# Fitur pencatatan dan laporan aktivitas akademik

import data
from helper import judul, input_teks, konfirmasi


def catat_aktivitas():
    judul("Catat Aktivitas Akademik")

    if len(data.daftar_mahasiswa) == 0:
        print("Belum ada data mahasiswa.")
        return

    while True:
        print("\nMasukkan informasi kegiatan.")

        tanggal = input_teks("Tanggal (DD-MM-YYYY): ")
        nama = input_teks("Nama kegiatan       : ")
        mata_kuliah = input_teks("Mata kuliah         : ")
        keterangan = input_teks("Keterangan          : ")

        # Mengambil mahasiswa yang hadir pada tanggal tersebut
        peserta = []

        for mahasiswa in data.daftar_mahasiswa:
            for catatan in mahasiswa["kehadiran"]:
                if catatan["tanggal"] == tanggal and catatan["status"] == "H":
                    peserta.append(mahasiswa["nim"])

        if len(peserta) == 0:
            print("\nBelum ada mahasiswa yang tercatat hadir pada tanggal tersebut.")
            return

        print("\nDaftar Peserta:")
        for nim in peserta:
            mahasiswa = data.cari_mahasiswa(nim)
            print("-", mahasiswa["nama"], "(", nim, ")")

        print("\nJumlah peserta:", len(peserta))

        judul("Periksa Data Aktivitas Akademik")
        print("Tanggal       :", tanggal)
        print("Nama kegiatan :", nama)
        print("Mata kuliah   :", mata_kuliah)
        print("Keterangan    :", keterangan)
        print("Jumlah peserta:", len(peserta))

        if konfirmasi("\nApakah data sudah benar?"):
            aktivitas_baru = {
                "tanggal": tanggal,
                "nama_kegiatan": nama,
                "mata_kuliah": mata_kuliah,
                "keterangan": keterangan,
                "peserta": peserta
            }

            data.daftar_aktivitas.append(aktivitas_baru)
            print("\nAktivitas akademik berhasil disimpan.")
            break

        else:
            print("\nData belum disimpan.")

            if not konfirmasi("Ingin mengisi ulang data?"):
                print("Pencatatan aktivitas dibatalkan.")
                break


def laporan_aktivitas():
    judul("Laporan Aktivitas Akademik")

    if len(data.daftar_aktivitas) == 0:
        print("Belum ada aktivitas akademik.")
        return

    nomor = 1

    for aktivitas in data.daftar_aktivitas:
        print("\nAktivitas ke-", nomor)
        print("-" * 55)

        print("Tanggal       :", aktivitas["tanggal"])
        print("Nama kegiatan :", aktivitas["nama_kegiatan"])
        print("Mata kuliah   :", aktivitas["mata_kuliah"])
        print("Keterangan    :", aktivitas["keterangan"])
        print("Jumlah peserta:", len(aktivitas["peserta"]))

        print("\nDaftar Peserta:")

        for nim in aktivitas["peserta"]:
            mahasiswa = data.cari_mahasiswa(nim)

            if mahasiswa != None:
                print("-", mahasiswa["nama"], "(", nim, ")")

        nomor += 1
