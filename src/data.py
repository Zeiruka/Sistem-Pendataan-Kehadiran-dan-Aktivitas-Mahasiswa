
# Modul data: penyimpanan data, konstanta, dan fungsi pencarian

# Data mahasiswa
daftar_mahasiswa = [
    {
        "nim": "261712046",
        "nama": "Cinta Nora Hutasoit",
        "kehadiran": [],
        "aktivitas": [],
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
        "aktivitas": [],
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
        "aktivitas": [],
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
        "aktivitas": [],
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
        "aktivitas": [],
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


# Jenis aktivitas akademik
jenis_aktivitas = [
    "Praktikum",
    "Proyek",
    "Seminar",
    "Lainnya"
]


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

    nim = input("\nMasukkan NIM mahasiswa: ")

    mahasiswa = cari_mahasiswa(nim)

    if mahasiswa is None:
        print("Mahasiswa tidak ditemukan.")
        return None

    return mahasiswa
