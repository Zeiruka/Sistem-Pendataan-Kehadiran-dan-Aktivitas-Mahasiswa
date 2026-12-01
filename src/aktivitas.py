
# Fitur pencatatan dan laporan aktivitas akademik

import data
from helper import judul, input_teks, input_tanggal, input_angka, konfirmasi


def catat_aktivitas():
    judul("Catat Aktivitas Akademik")

    if len(data.daftar_mahasiswa) == 0:
        print("Belum ada data mahasiswa.")
        return

    while True:
        print("\nMasukkan informasi aktivitas.")

        tanggal = input_tanggal("Tanggal       : ")
        mata_kuliah = input_teks("Mata kuliah   : ")
        pertemuan = input_angka("Pertemuan ke  : ", 1, 20)
        keterangan = input_teks("Keterangan    : ")

        # Memeriksa apakah pertemuan sudah pernah dicatat
        for aktivitas in data.daftar_aktivitas:
            if (aktivitas["mata_kuliah"].lower() == mata_kuliah.lower()
                    and aktivitas["pertemuan"] == pertemuan):
                print("Aktivitas untuk pertemuan tersebut sudah dicatat.")
                return

        # Mengambil mahasiswa yang hadir pada tanggal tersebut
        peserta = []

        for mahasiswa in data.daftar_mahasiswa:
            for catatan in mahasiswa["kehadiran"]:
                if catatan["tanggal"] == tanggal and catatan["status"] == "H":
                    peserta.append(mahasiswa["nim"])

        if len(peserta) == 0:
            print("\nBelum ada data mahasiswa yang hadir pada tanggal tersebut.")
            print("Silakan catat kehadiran mahasiswa terlebih dahulu.")
            print("Pastikan tanggal kehadiran sesuai dengan tanggal aktivitas.")
            return

        print("\nDaftar Peserta:")

        for nim in peserta:
            mahasiswa = data.cari_mahasiswa(nim)
            print("-", mahasiswa["nama"], "(", nim, ")")

        judul("Periksa Data Aktivitas Akademik")
        print("Tanggal       :", tanggal)
        print("Mata kuliah   :", mata_kuliah)
        print("Pertemuan ke  :", pertemuan)
        print("Keterangan    :", keterangan)
        print("Jumlah peserta:", len(peserta))

        if konfirmasi("\nApakah data sudah benar?"):
            aktivitas_baru = {
                "tanggal": tanggal,
                "mata_kuliah": mata_kuliah,
                "pertemuan": pertemuan,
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
        print("Mata kuliah   :", aktivitas["mata_kuliah"])
        print("Pertemuan ke  :", aktivitas["pertemuan"])
        print("Keterangan    :", aktivitas["keterangan"])
        print("Jumlah peserta:", len(aktivitas["peserta"]))

        print("\nDaftar Peserta:")

        for nim in aktivitas["peserta"]:
            mahasiswa = data.cari_mahasiswa(nim)

            if mahasiswa != None:
                print("-", mahasiswa["nama"], "(", nim, ")")

        nomor += 1
