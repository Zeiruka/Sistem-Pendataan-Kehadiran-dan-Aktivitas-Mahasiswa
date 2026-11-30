
# Data mahasiswa dan aktivitas akademik

daftar_mahasiswa = [
    {
        "nim": "261712046",
        "nama": "Cinta Nora Hutasoit",
        "kehadiran": [],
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
        "nilai": {
            "proyek": [],
            "tugas": [],
            "uts": None,
            "uas": None
        }
    }
]

# Daftar seluruh kegiatan akademik
daftar_aktivitas = []

# Batas minimal persentase kehadiran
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
