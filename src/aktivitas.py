
# Fitur pencatatan dan laporan aktivitas akademik

import data
from helper import judul, input_teks, konfirmasi


def catat_aktivitas():
    judul("Catat Aktivitas Akademik")

    if len(data.daftar_mahasiswa) == 0:
        print("Belum ada data mahasiswa.")
        return

    # Mengulang pengisian jika pengguna belum yakin
    while True:
        print("\nMasukkan informasi kegiatan.")

        tanggal = input_teks("Tanggal (DD-MM-YYYY): ")
        nama = input_teks("Nama kegiatan       : ")
        mata_kuliah = input_teks("Mata kuliah         : ")
        keterangan = input_teks("Keterangan          : ")

        # Menampilkan daftar mahasiswa
        print("\nDaftar Mahasiswa")
        print("-" * 55)

        nomor = 1

        for mahasiswa in data.daftar_mahasiswa:
            print(
                str(nomor) + ".",
                mahasiswa["nim"],
                "-",
                mahasiswa["nama"]
            )
            nomor += 1

        print("\nMasukkan nomor peserta dipisahkan koma.")
        print("Contoh: 1,2,3,5")

        pilihan = input_teks("Nomor peserta: ")

        daftar_nomor = pilihan.split(",")
        peserta = []
        valid = True

        for nomor in daftar_nomor:
            nomor = nomor.strip()

            if not nomor.isdigit():
                valid = False
                break

            nomor = int(nomor)

            if nomor < 1 or nomor > len(data.daftar_mahasiswa):
                valid = False
                break

            mahasiswa = data.daftar_mahasiswa[nomor - 1]

            if mahasiswa["nim"] not in peserta:
                peserta.append(mahasiswa["nim"])

        if not valid or len(peserta) == 0:
            print("Nomor peserta tidak valid.")
            print("Silakan ulangi pengisian aktivitas.")
            continue

        # Menampilkan rangkuman sebelum disimpan
        print("\n")
        judul("Periksa Data Aktivitas Akademik")

        print("Tanggal      :", tanggal)
        print("Nama kegiatan:", nama)
        print("Mata kuliah  :", mata_kuliah)
        print("Keterangan   :", keterangan)
        print("Jumlah peserta:", len(peserta))

        print("\nDaftar Peserta:")

        for nim in peserta:
            mahasiswa = data.cari_mahasiswa(nim)
            print("-", mahasiswa["nama"], "(", nim, ")")

        if konfirmasi("\nApakah data sudah benar?"):
            aktivitas_baru = {
                "tanggal": tanggal,
                "nama": nama,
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

        print("Tanggal      :", aktivitas["tanggal"])
        print("Nama kegiatan:", aktivitas["nama"])
        print("Mata kuliah  :", aktivitas["mata_kuliah"])
        print("Keterangan   :", aktivitas["keterangan"])
        print("Jumlah peserta:", len(aktivitas["peserta"]))

        print("\nPeserta:")

        for nim in aktivitas["peserta"]:
            mahasiswa = data.cari_mahasiswa(nim)

            if mahasiswa != None:
                print("-", mahasiswa["nama"], "(", nim, ")")

        nomor += 1
