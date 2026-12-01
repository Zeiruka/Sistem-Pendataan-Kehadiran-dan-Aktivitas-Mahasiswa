
# Fungsi bantuan untuk tampilan dan input


def garis():
    print("=" * 55)


def judul(teks):
    garis()
    print(teks.center(55))
    garis()


def input_teks(pesan):
    teks = input(pesan)

    while teks.strip() == "":
        print("Input tidak boleh kosong.")
        teks = input(pesan)

    return teks.strip()


def input_angka(pesan, minimal, maksimal):
    angka = input(pesan)

    while not angka.isdigit() or int(angka) < minimal or int(angka) > maksimal:
        print("Masukkan angka", minimal, "sampai", maksimal)
        angka = input(pesan)

    return int(angka)


def input_tanggal(pesan):
    tanggal = input(pesan)

    while True:
        bagian = tanggal.split("-")

        if len(bagian) != 3:
            print("Format tanggal harus DD-MM-YYYY.")

        elif len(bagian[0]) != 2 or len(bagian[1]) != 2 or len(bagian[2]) != 4:
            print("Format tanggal harus DD-MM-YYYY.")

        elif not (bagian[0].isdigit() and bagian[1].isdigit() and bagian[2].isdigit()):
            print("Tanggal harus menggunakan angka.")

        else:
            hari = int(bagian[0])
            bulan = int(bagian[1])
            tahun = int(bagian[2])

            if bulan < 1 or bulan > 12:
                print("Bulan tidak valid.")

            elif tahun < 1:
                print("Tahun tidak valid.")

            else:
                jumlah_hari = 31

                if bulan == 4 or bulan == 6 or bulan == 9 or bulan == 11:
                    jumlah_hari = 30

                elif bulan == 2:
                    if tahun % 400 == 0 or (tahun % 4 == 0 and tahun % 100 != 0):
                        jumlah_hari = 29
                    else:
                        jumlah_hari = 28

                if hari >= 1 and hari <= jumlah_hari:
                    return tanggal
                else:
                    print("Tanggal tidak valid.")

        tanggal = input("Masukkan tanggal kembali: ")


def konfirmasi(pesan):
    jawaban = input(pesan + " (y/n): ")
    return jawaban.lower() == "y"
