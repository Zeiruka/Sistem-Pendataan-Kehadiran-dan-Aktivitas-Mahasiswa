
# Data mahasiswa dan ketentuan program

daftar_mahasiswa = [
    {
        "nim": "261712046",
        "nama": "Cinta Nora Hutasoit",
        "kehadiran": [],
        "aktivitas": [],
        "nilai": {
            "proyek": [],
            "tugas": [],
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
            "proyek": [],
            "tugas": [],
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
            "proyek": [],
            "tugas": [],
            "uts": None,
            "uas": None
        }
    },
    {
        "nim": "261712055",
        "nama": "Elvira Natalia Angraini Hutabarat",
        "kehadiran": [],
        "aktivitas": [],
        "nilai": {
            "proyek": [],
            "tugas": [],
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
            "proyek": [],
            "tugas": [],
            "uts": None,
            "uas": None
        }
    }
]

batas_kehadiran = 80


def cari_mahasiswa(nim):
    for mahasiswa in daftar_mahasiswa:
        if mahasiswa["nim"] == nim:
            return mahasiswa

    return None


def pilih_mahasiswa():
    nim = input("Masukkan NIM: ")
    mahasiswa = cari_mahasiswa(nim)

    if mahasiswa == None:
        print("NIM tidak ditemukan.")

    return mahasiswa
