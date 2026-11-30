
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


def konfirmasi(pesan):
    jawaban = input(pesan + " (y/n): ")
    return jawaban.lower() == "y"
