# Fitur pencatatan dan rekap nilai mahasiswa

import data
from helper import judul, input_angka


# Bobot setiap komponen nilai dalam persentase
bobot_proyek = 50
bobot_tugas = 20
bobot_uts = 15
bobot_uas = 15


# Memasukkan dan menyimpan nilai setiap mahasiswa
def input_nilai():
    judul("Input Nilai Mahasiswa")

    # Memeriksa apakah data mahasiswa tersedia
    if len(data.daftar_mahasiswa) == 0:
        print("Belum ada data mahasiswa.")
        return

    # Mengulang proses input untuk mahasiswa berikutnya
    while True:
        print("\nDaftar Mahasiswa:")

        # Menampilkan daftar mahasiswa beserta nomor urutnya
        for i, mhs in enumerate(data.daftar_mahasiswa, 1):
            print(f"{i}. {mhs['nama']} - {mhs['nim']}")

        # Meminta pengguna memilih mahasiswa berdasarkan nomor atau NIM
        pilihan = input("\nPilih nomor atau masukkan NIM: ").strip()

        mahasiswa = None

        # Memeriksa apakah input berupa nomor urut mahasiswa
        if pilihan.isdigit() and 1 <= int(pilihan) <= len(data.daftar_mahasiswa):
            mahasiswa = data.daftar_mahasiswa[int(pilihan) - 1]
        else:
            # Mencari mahasiswa berdasarkan NIM
            mahasiswa = data.cari_mahasiswa(pilihan)

        # Memeriksa apakah mahasiswa ditemukan
        if mahasiswa is None:
            print("Mahasiswa tidak ditemukan.")
            return

        print("\nMahasiswa:", mahasiswa["nama"])
        print("\nMasukkan seluruh komponen nilai.")

        # Meminta nilai setiap komponen dengan rentang 0 sampai 100
        proyek = input_angka("Nilai Rata-rata Proyek (0-100): ", 0, 100)
        tugas = input_angka("Nilai Rata-rata Tugas (0-100): ", 0, 100)
        uts = input_angka("Nilai UTS (0-100): ", 0, 100)
        uas = input_angka("Nilai UAS (0-100): ", 0, 100)

        # Mengulang tampilan pemeriksaan hingga pengguna memilih tindakan
        while True:
            judul("Periksa Nilai Mahasiswa")

            # Menampilkan nilai yang sudah dimasukkan
            print("Nama   :", mahasiswa["nama"])
            print("Proyek :", proyek)
            print("Tugas  :", tugas)
            print("UTS    :", uts)
            print("UAS    :", uas)

            print("\n1. Simpan Nilai")
            print("2. Ubah Nilai")
            print("3. Batalkan")

            # Meminta pilihan tindakan dari pengguna
            pilihan = input_angka("Pilih menu (1-3): ", 1, 3)

            if pilihan == 1:
                # Menyimpan seluruh nilai ke dictionary mahasiswa
                mahasiswa["nilai"]["proyek"] = proyek
                mahasiswa["nilai"]["tugas"] = tugas
                mahasiswa["nilai"]["uts"] = uts
                mahasiswa["nilai"]["uas"] = uas

                print("\nSeluruh nilai berhasil disimpan.")
                break

            elif pilihan == 2:
                # Menampilkan pilihan komponen nilai yang ingin diubah
                print("\nPilih nilai yang ingin diubah.")
                print("1. Proyek")
                print("2. Tugas")
                print("3. UTS")
                print("4. UAS")

                ubah = input_angka("Pilih komponen (1-4): ", 1, 4)

                # Meminta ulang nilai sesuai komponen yang dipilih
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
                # Membatalkan proses penginputan nilai
                print("\nPenginputan nilai dibatalkan.")
                break

        # Menampilkan pilihan setelah proses input nilai
        print("\n1. Kembali ke Menu Utama")
        print("2. Input Nilai Mahasiswa Berikutnya")

        lanjut = input_angka("Pilih menu (1-2): ", 1, 2)

        if lanjut == 1:
            break


# Menghitung nilai akhir berdasarkan bobot setiap komponen
def hitung_nilai_akhir(mahasiswa):
    # Mengambil dictionary nilai milik mahasiswa
    nilai = mahasiswa["nilai"]

    # Memeriksa apakah seluruh komponen nilai sudah diisi
    if (
        nilai["proyek"] is None
        or nilai["tugas"] is None
        or nilai["uts"] is None
        or nilai["uas"] is None
    ):
        return None

    # Menghitung nilai akhir berdasarkan persentase bobot
    nilai_akhir = (
        nilai["proyek"] * bobot_proyek / 100
        + nilai["tugas"] * bobot_tugas / 100
        + nilai["uts"] * bobot_uts / 100
        + nilai["uas"] * bobot_uas / 100
    )

    return nilai_akhir


# Menampilkan rekap nilai dan predikat setiap mahasiswa
def rekap_nilai():
    judul("Rekap Nilai Mahasiswa")

    # Memeriksa apakah data mahasiswa tersedia
    if len(data.daftar_mahasiswa) == 0:
        print("Belum ada data mahasiswa.")
        return

    # Menampilkan judul kolom tabel rekap nilai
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

    # Mengolah dan menampilkan nilai setiap mahasiswa
    for mahasiswa in data.daftar_mahasiswa:
        nilai = mahasiswa["nilai"]

        nama = mahasiswa["nama"]

        # Memotong nama yang melebihi 20 karakter agar tabel rapi
        if len(nama) > 20:
            nama = nama[:17] + "..."

        # Mengubah nilai menjadi string atau tanda "-" jika belum diisi
        proyek = str(nilai["proyek"]) if nilai["proyek"] is not None else "-"
        tugas = str(nilai["tugas"]) if nilai["tugas"] is not None else "-"
        uts = str(nilai["uts"]) if nilai["uts"] is not None else "-"
        uas = str(nilai["uas"]) if nilai["uas"] is not None else "-"

        # Memanggil fungsi untuk menghitung nilai akhir
        nilai_akhir = hitung_nilai_akhir(mahasiswa)

        # Memeriksa apakah nilai akhir sudah tersedia
        if nilai_akhir is None:
            akhir = "-"
            predikat = "-"

        else:
            # Membulatkan nilai akhir hingga dua angka desimal
            akhir = str(round(nilai_akhir, 2))

            # Menentukan predikat berdasarkan nilai akhir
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

        # Menampilkan data nilai mahasiswa dalam bentuk tabel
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

    # Menampilkan garis penutup dan informasi bobot nilai
    print("-" * 81)
    print("Bobot: Proyek 50% | Tugas 20% | UTS 15% | UAS 15%")


# CATATAN MATERI MODUL NILAI

# 1. VARIABEL
# Variabel digunakan untuk menyimpan data atau nilai.
# Contoh: bobot_proyek = 50.


# 2. FUNGSI (def)
# def digunakan untuk membuat fungsi yang dapat dipanggil
# kembali ketika dibutuhkan.
#
# input_nilai()         : Memasukkan dan menyimpan nilai.
# hitung_nilai_akhir()  : Menghitung nilai akhir mahasiswa.
# rekap_nilai()         : Menampilkan rekap nilai mahasiswa.


# 3. PARAMETER
# Parameter merupakan variabel yang menerima nilai
# ketika fungsi dipanggil.
# Contoh: mahasiswa pada hitung_nilai_akhir(mahasiswa).


# 4. ENUMERATE()
# enumerate() digunakan untuk melakukan perulangan sekaligus
# mendapatkan nomor urut setiap data.
# Contoh: enumerate(data.daftar_mahasiswa, 1).
# Angka 1 menunjukkan bahwa penomoran dimulai dari 1.


# 5. ISDIGIT()
# isdigit() digunakan untuk memeriksa apakah seluruh
# karakter dalam string merupakan angka.


# 6. STRIP()
# strip() digunakan untuk menghapus spasi di awal dan
# akhir teks.


# 7. NONE
# None menunjukkan bahwa suatu variabel belum memiliki nilai.
# Pada modul ini digunakan untuk memeriksa apakah nilai
# mahasiswa sudah diinput secara lengkap.


# 8. DICTIONARY
# Dictionary menyimpan data dalam pasangan key dan value.
# Contoh: mahasiswa["nilai"]["proyek"].


# 9. IF, ELIF, DAN ELSE
# if digunakan untuk memeriksa suatu kondisi.
# elif digunakan untuk memeriksa kondisi lainnya.
# else dijalankan jika kondisi sebelumnya tidak terpenuhi.


# 10. OPERATOR LOGIKA AND DAN OR
# and digunakan jika seluruh kondisi harus bernilai True.
# or digunakan jika salah satu kondisi bernilai True.


# 11. WHILE
# while digunakan untuk menjalankan perintah berulang
# selama kondisi yang ditentukan masih bernilai True.
# while True digunakan untuk membuat perulangan terus berjalan
# sampai dihentikan menggunakan break atau return.


# 12. BREAK
# break digunakan untuk menghentikan perulangan.


# 13. RETURN
# return digunakan untuk menghentikan fungsi dan
# mengembalikan nilai jika diperlukan.
# Contoh: return nilai_akhir.


# 14. STR()
# str() digunakan untuk mengubah suatu nilai menjadi string.


# 15. ROUND()
# round() digunakan untuk membulatkan angka.
# Contoh: round(nilai_akhir, 2) membulatkan hingga
# dua angka di belakang koma.


# 16. OPERATOR ARITMATIKA
# * digunakan untuk perkalian.
# / digunakan untuk pembagian.
# + digunakan untuk penjumlahan.
# Contoh: nilai * bobot / 100.


# 17. ENUMERATE DAN INDEKS LIST
# enumerate() menghasilkan nomor urut dan data.
# Indeks list dimulai dari 0.
# Contoh: data.daftar_mahasiswa[int(pilihan) - 1].
# Angka 1 dikurangi karena nomor pilihan dimulai dari 1,
# sedangkan indeks list dimulai dari 0.


# 18. SLICING STRING
# [:17] digunakan untuk mengambil 17 karakter pertama
# dari sebuah string.
# Contoh: nama[:17] + "...".


# 19. F-STRING DAN FORMAT TABEL
# f-string digunakan untuk memasukkan nilai variabel
# ke dalam teks menggunakan tanda {}.
# Simbol < digunakan untuk mengatur teks rata kiri.
# Angka setelahnya menunjukkan lebar kolom.


# 20. ALUR MODUL NILAI
# input_nilai() meminta pengguna memilih mahasiswa,
# memasukkan nilai, memeriksa, mengubah, atau menyimpan nilai.
#
# hitung_nilai_akhir() memeriksa kelengkapan nilai,
# kemudian menghitung nilai berdasarkan bobot komponennya.
#
# rekap_nilai() menampilkan nilai setiap komponen,
# nilai akhir, dan predikat mahasiswa.
#
# Modul ini menggunakan data mahasiswa dari data.py
# serta fungsi tampilan dan validasi angka dari helper.py.
