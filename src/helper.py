# Modul helper: fungsi bantuan untuk tampilan dan input

from datetime import datetime


# Menampilkan garis pembatas sepanjang 55 karakter
def garis():
    print("=" * 55)


# Menampilkan judul di tengah dengan garis pembatas
# Parameter teks berisi judul yang ingin ditampilkan
def judul(teks):
    garis()
    print(teks.center(55))
    garis()


# Meminta input teks dan memastikan input tidak kosong
def input_teks(pesan):
    teks = input(pesan)

    while teks.strip() == "":
        print("Input tidak boleh kosong.")
        teks = input(pesan)

    return teks.strip()


# Meminta input angka dan memastikan nilainya
# berada dalam rentang minimal sampai maksimal
def input_angka(pesan, minimal, maksimal):
    angka = input(pesan)

    while not angka.isdigit() or int(angka) < minimal or int(angka) > maksimal:
        print("Masukkan angka", minimal, "sampai", maksimal)
        angka = input(pesan)

    return int(angka)


# Meminta input tanggal dan memeriksa kesesuaian formatnya
def input_tanggal(pesan):
    while True:
        tanggal = input(pesan).strip()

        try:
            datetime.strptime(tanggal, "%d-%m-%Y")
            return tanggal

        except ValueError:
            print("Format tanggal tidak valid! Gunakan DD-MM-YYYY.")


# Meminta konfirmasi pengguna dan mengembalikan True atau False
def konfirmasi(pesan):
    jawaban = input(pesan + " (y/n): ")
    return jawaban.lower() == "y"





# ============================================================
#                          CATATAN
# ============================================================

# 1. IMPORT
# from datetime import datetime digunakan untuk mengambil
# datetime dari modul datetime agar dapat digunakan
# untuk memeriksa tanggal.


# 2. FUNGSI (def)
# def digunakan untuk membuat fungsi yang berisi kumpulan
# perintah dan dapat dipanggil kembali ketika dibutuhkan.


# 3. PARAMETER
# Parameter adalah variabel yang menerima nilai ketika
# fungsi dipanggil.
# Contoh: teks pada judul(teks).


# 4. PRINT()
# print() digunakan untuk menampilkan teks atau hasil
# ke layar.


# 5. STRING MULTIPLICATION
# Operator * dapat digunakan untuk mengulang teks.
# Contoh: "=" * 55 menghasilkan 55 karakter tanda sama dengan.


# 6. METHOD CENTER()
# center() digunakan untuk menempatkan teks di tengah
# berdasarkan lebar karakter yang ditentukan.


# 7. METHOD STRIP()
# strip() digunakan untuk menghapus spasi di awal dan
# akhir teks.


# 8. METHOD ISDIGIT()
# isdigit() digunakan untuk memeriksa apakah seluruh
# karakter dalam string merupakan angka.
# Hasilnya berupa True atau False.


# 9. METHOD LOWER() DAN UPPER()
# lower() mengubah huruf menjadi huruf kecil.
# upper() mengubah huruf menjadi huruf kapital.


# 10. RETURN
# return digunakan untuk mengembalikan nilai dari fungsi
# agar dapat digunakan oleh bagian program lainnya.


# 11. WHILE
# while digunakan untuk menjalankan perintah berulang
# selama kondisi yang ditentukan bernilai True.


# 12. TRY DAN EXCEPT
# try digunakan untuk menjalankan perintah yang berpotensi
# menghasilkan error.
# except digunakan untuk menangani error tersebut.


# 13. DATETIME.STRPTIME()
# strptime() digunakan untuk memeriksa teks tanggal
# berdasarkan format yang telah ditentukan.
# "%d-%m-%Y" berarti tanggal-bulan-tahun.


# 14. VALUEERROR
# ValueError merupakan jenis error yang terjadi ketika
# nilai tidak sesuai dengan format yang diharapkan.


# 15. OPERATOR NOT
# not digunakan untuk membalikkan nilai kondisi True
# menjadi False atau sebaliknya.


# 16. OPERATOR PERBANDINGAN
# == digunakan untuk memeriksa apakah dua nilai sama.
# < digunakan untuk memeriksa apakah nilai lebih kecil.
# > digunakan untuk memeriksa apakah nilai lebih besar.
# or digunakan jika salah satu kondisi bernilai True.
# and digunakan jika seluruh kondisi harus bernilai True.


# 17. FUNGSI HELPER
# Modul helper berisi fungsi bantuan yang dapat digunakan
# oleh modul lain agar kode tidak perlu ditulis berulang.
#
# garis()        : Menampilkan garis pembatas.
# judul()        : Menampilkan judul program.
# input_teks()   : Memvalidasi input teks.
# input_angka()  : Memvalidasi input angka.
# input_tanggal(): Memvalidasi tanggal.
# konfirmasi()   : Meminta konfirmasi pengguna.
