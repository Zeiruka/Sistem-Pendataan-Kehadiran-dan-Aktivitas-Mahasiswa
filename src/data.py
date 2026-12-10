# Modul data: penyimpanan data dan fungsi pencarian


# Data mahasiswa
daftar_mahasiswa = [
    {
        "nim": "261712046",
        "nama": "Cinta Nora Hutasoit",
        "kehadiran": [],
        "nilai": {
            "proyek": None,
            "tugas": None,
            "uts": None,
            "uas": None
        }
    },
    {
        "nim": "261712065",
        "nama": "Muhammad Raihan Ikrimah Siregar",
        "kehadiran": [],
        "nilai": {
            "proyek": None,
            "tugas": None,
            "uts": None,
            "uas": None
        }
    },
    {
        "nim": "261712051",
        "nama": "Dance Trisindo Sianturi",
        "kehadiran": [],
        "nilai": {
            "proyek": None,
            "tugas": None,
            "uts": None,
            "uas": None
        }
    },
    {
        "nim": "261712055",
        "nama": "Elvira Natalia Anggraini Hutabarat",
        "kehadiran": [],
        "nilai": {
            "proyek": None,
            "tugas": None,
            "uts": None,
            "uas": None
        }
    },
    {
        "nim": "261712058",
        "nama": "Taqiyya Mafaza",
        "kehadiran": [],
        "nilai": {
            "proyek": None,
            "tugas": None,
            "uts": None,
            "uas": None
        }
    }
]


# Data aktivitas akademik
daftar_aktivitas = []


# Batas minimal kehadiran
batas_kehadiran = 80


# Fungsi mencari mahasiswa berdasarkan NIM
def cari_mahasiswa(nim):
    for mahasiswa in daftar_mahasiswa:
        if mahasiswa["nim"] == nim:
            return mahasiswa

    return None


# Fungsi memilih mahasiswa berdasarkan NIM
def pilih_mahasiswa():
    if len(daftar_mahasiswa) == 0:
        print("Belum ada data mahasiswa.")
        return None

    print("\nDaftar Mahasiswa:")

    for mahasiswa in daftar_mahasiswa:
        print(mahasiswa["nim"], "-", mahasiswa["nama"])

    nim = input("\nMasukkan NIM mahasiswa: ").strip()

    mahasiswa = cari_mahasiswa(nim)

    if mahasiswa is None:
        print("Mahasiswa tidak ditemukan.")
        return None

    return mahasiswa




# ============================================================
#                          CATATAN 
# ============================================================

# 1. LIST
# List digunakan untuk menyimpan kumpulan data dalam satu variabel.
# Ditandai dengan tanda kurung siku [].
# Data di dalam list memiliki urutan dan dapat diubah.
# Contoh: daftar_mahasiswa = []


# 2. DICTIONARY
# Dictionary digunakan untuk menyimpan data dalam pasangan
# key dan value.
# Ditandai dengan tanda kurung kurawal {}.
# Data diambil menggunakan key.
# Contoh: mahasiswa["nama"]


# 3. PERBEDAAN LIST DAN DICTIONARY
# List mengambil data berdasarkan indeks atau urutan.
# Dictionary mengambil data berdasarkan key.
# Contoh list: daftar_nama[0]
# Contoh dictionary: mahasiswa["nama"]


# 4. NESTED DICTIONARY DAN LIST
# Nested adalah struktur data yang berada di dalam
# struktur data lainnya.
# Pada modul ini, daftar_mahasiswa merupakan list
# yang berisi beberapa dictionary.
# Di dalam dictionary mahasiswa terdapat dictionary "nilai".


# 5. NONE
# None menunjukkan bahwa suatu variabel belum memiliki nilai.
# Pada modul ini, None digunakan sebagai nilai awal
# komponen nilai mahasiswa yang belum diinput.


# 6. FUNGSI APPEND()
# append() digunakan untuk menambahkan data baru
# ke bagian akhir sebuah list.
# Contoh: daftar_mahasiswa.append(mahasiswa_baru)


# 7. LEN()
# len() digunakan untuk menghitung jumlah data
# atau panjang suatu list.
# Contoh: len(daftar_mahasiswa)


# 8. STRUKTUR DATA MODUL INI
# daftar_mahasiswa : Menyimpan data seluruh mahasiswa.
# daftar_aktivitas : Menyimpan data aktivitas akademik.
# batas_kehadiran  : Menyimpan batas minimal kehadiran,
#                    yaitu 80 persen.