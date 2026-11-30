
# Fitur pencatatan dan rekap kehadiran

import data
from helper import judul, garis


def catat_kehadiran():
    judul("Catat Kehadiran")

    if len(data.daftar_mahasiswa) == 0:
        print("Belum ada data mahasiswa.")
        return

    # Memasukkan dan memeriksa tanggal
    tanggal = input("Masukkan tanggal (DD-MM-YYYY): ")

    while True:
        bagian = tanggal.split("-")

        if len(bagian) == 3 and all(x.isdigit() for x in bagian):
            hari = int(bagian[0])
            bulan = int(bagian[1])
            tahun = int(bagian[2])

            jumlah_hari = [31, 28, 31, 30, 31, 30,
                           31, 31, 30, 31, 30, 31]

            # Memeriksa tahun kabisat
            if tahun % 400 == 0 or (tahun % 4 == 0 and tahun % 100 != 0):
                jumlah_hari[1] = 29

            if (len(bagian[0]) == 2 and len(bagian[1]) == 2
                and len(bagian[2]) == 4
                and 1 <= bulan <= 12
                and tahun > 0
                and 1 <= hari <= jumlah_hari[bulan - 1]):
                break

        print("Tanggal tidak valid! Gunakan DD-MM-YYYY.")
        tanggal = input("Masukkan tanggal: ")

    # Memeriksa apakah tanggal sudah pernah dicatat
    for mahasiswa in data.daftar_mahasiswa:
        for catatan in mahasiswa["kehadiran"]:
            if catatan["tanggal"] == tanggal:
                print("Kehadiran tanggal tersebut sudah dicatat.")
                return

    print("\nMasukkan status kehadiran setiap mahasiswa.")
    print("H = Hadir, I = Izin, S = Sakit, A = Alpa")

    for mahasiswa in data.daftar_mahasiswa:
        status = input(mahasiswa["nim"] + " - " + mahasiswa["nama"] + " : ")
        status = status.upper()

        while status not in ["H", "I", "S", "A"]:
            print("Status hanya boleh H, I, S, atau A.")
            status = input("Masukkan status: ").upper()

        catatan = {"tanggal": tanggal, "status": status}
        mahasiswa["kehadiran"].append(catatan)

    print("Kehadiran berhasil dicatat.")


def rekap_kehadiran():
    judul("Rekap Kehadiran")

    if len(data.daftar_mahasiswa) == 0:
        print("Belum ada data mahasiswa.")
        return

    # Judul kolom
    print(f"{'NIM':<12}{'Nama Mahasiswa':<34}{'H':<4}{'I':<4}{'S':<4}{'A':<4}{'Persen':<9}{'Keterangan'}")
    print("-" * 81)

    for mahasiswa in data.daftar_mahasiswa:
        hadir = 0
        izin = 0
        sakit = 0
        alpa = 0

        for catatan in mahasiswa["kehadiran"]:
            if catatan["status"] == "H":
                hadir += 1
            elif catatan["status"] == "I":
                izin += 1
            elif catatan["status"] == "S":
                sakit += 1
            elif catatan["status"] == "A":
                alpa += 1

        total = len(mahasiswa["kehadiran"])

        if total == 0:
            persen = 0
            keterangan = "Belum ada data"
            persen_teks = "-"
        else:
            persen = hadir / total * 100
            persen_teks = str(round(persen, 1)) + "%"

            if persen >= data.batas_kehadiran:
                keterangan = "Memenuhi"
            else:
                keterangan = "Kurang"

        # Menampilkan data dengan kolom sejajar
        print(f"{mahasiswa['nim']:<12}{mahasiswa['nama']:<34}{hadir:<4}{izin:<4}{sakit:<4}{alpa:<4}{persen_teks:<9}{keterangan}")

    print("-" * 81)
    print("\nBatas minimal kehadiran:", data.batas_kehadiran, "%")
