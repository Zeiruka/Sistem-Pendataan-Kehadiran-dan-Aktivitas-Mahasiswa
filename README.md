
# 🎓 SISTEM PENDATAAN KEHADIRAN DAN AKTIVITAS SISWA

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/SDGs%204-Pendidikan%20Berkualitas-red?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Mata%20Kuliah-Dasar%20Pemrograman-green?style=for-the-badge" />
</p>

---

## 📌 Tentang Proyek

**Sistem Pendataan Kehadiran dan Aktivitas Siswa** merupakan program sederhana berbasis Python yang dirancang untuk membantu proses pengelolaan data siswa, pencatatan kehadiran, serta pendataan aktivitas akademik.

Proyek ini dibuat sebagai bagian dari tugas mata kuliah **Dasar Pemrograman** dengan mengangkat tema **Sustainable Development Goals (SDGs) 4: Pendidikan Berkualitas**.

Melalui program ini, proses pendataan dapat dilakukan secara lebih terstruktur sehingga informasi mengenai kehadiran dan aktivitas akademik siswa lebih mudah dikelola dan dipantau.

## 👥 Identitas Kelompok

**Mata Kuliah:** Dasar Pemrograman

**Anggota Kelompok:**

1. Cinta Nora Hutasoit — `261712046`
2. Muhammad Raihan Ikrimah Siregar — `261712065`
3. Dance Trisindo Sianturi — `261712051`
4. Elvira Natalia Angraini Hutabarat — `261712055`
5. Mesakh Jordan — `261712057`
6. Taqiyya Mafaza — `261712058`

---

## 🌍 Keterkaitan dengan SDGs 4: Pendidikan Berkualitas

SDGs 4 merupakan salah satu tujuan pembangunan berkelanjutan yang berfokus pada upaya menjamin pendidikan yang inklusif, merata, dan berkualitas serta mendukung kesempatan belajar sepanjang hayat bagi semua orang.

Proyek ini mendukung tujuan tersebut melalui pemanfaatan teknologi untuk membantu pengelolaan data pendidikan. Keterkaitannya diwujudkan melalui beberapa fungsi program berikut:

- **📝 Pendataan Kehadiran Siswa**  
  Membantu mencatat dan merekap kehadiran siswa sehingga tingkat kehadiran dapat dipantau dengan lebih teratur.

- **📚 Pendataan Aktivitas Akademik**  
  Memungkinkan aktivitas akademik siswa terdokumentasi sehingga kegiatan yang berkaitan dengan proses pembelajaran dapat dipantau.

- **💻 Pemanfaatan Teknologi dalam Pendidikan**  
  Menggunakan bahasa pemrograman Python sebagai alat bantu dalam pengelolaan dan pengolahan data pendidikan.

- **📊 Mendukung Evaluasi Pendidikan**  
  Menyediakan rekapitulasi kehadiran dan laporan aktivitas yang dapat menjadi bahan pendukung evaluasi keterlibatan siswa dalam kegiatan pembelajaran.

Dengan demikian, program ini menjadi salah satu bentuk penerapan teknologi sederhana yang dapat mendukung pengelolaan pendidikan secara lebih tertib dan terorganisasi.

---

## ✨ Fitur Program

| No. | Fitur | Deskripsi |
|:---:|---|---|
| 1 | ➕ Tambah Data Siswa | Menambahkan data siswa ke dalam sistem. |
| 2 | 👨‍🎓 Tampilkan Data Siswa | Menampilkan seluruh data siswa yang tersedia. |
| 3 | 🗑️ Hapus Data Siswa | Menghapus data siswa berdasarkan NIM. |
| 4 | 📝 Catat Kehadiran | Mencatat status kehadiran siswa. |
| 5 | 📖 Catat Aktivitas Akademik | Mencatat aktivitas akademik siswa. |
| 6 | 📊 Rekap Kehadiran | Menampilkan rekapitulasi kehadiran siswa. |
| 7 | 📋 Laporan Aktivitas | Menampilkan catatan aktivitas akademik siswa. |

---

## 📁 Struktur File

```text
Sistem-Pendataan-Siswa/
│
├── main.py
├── data.py
├── mahasiswa.py
├── kehadiran.py
├── aktivitas.py
├── helper.py
└── README.md
```

### 🗂️ Keterangan File

| File | Fungsi |
|---|---|
| `main.py` | File utama untuk menjalankan program dan menampilkan menu. |
| `data.py` | Mengelola data siswa dan fungsi pencarian data. |
| `mahasiswa.py` | Mengelola proses pendataan siswa. |
| `kehadiran.py` | Mengelola pencatatan dan rekapitulasi kehadiran. |
| `aktivitas.py` | Mengelola pencatatan dan laporan aktivitas akademik. |
| `helper.py` | Menyediakan fungsi bantuan untuk tampilan dan proses input. |
| `README.md` | Berisi informasi dan petunjuk penggunaan program. |

---

## 🧩 Konsep Pemrograman yang Digunakan

Dalam pembuatan program ini, diterapkan beberapa konsep dasar pemrograman Python, antara lain:

- **Variabel dan Tipe Data** — Menyimpan informasi yang digunakan dalam program.
- **List dan Dictionary** — Mengelola kumpulan data siswa.
- **Percabangan** — Menggunakan `if`, `elif`, dan `else` untuk menentukan kondisi.
- **Perulangan** — Menggunakan `for` dan `while` untuk menjalankan proses berulang.
- **Fungsi** — Menggunakan `def` dan `return` untuk membagi program menjadi beberapa bagian.
- **Modul** — Menggunakan `import` untuk menghubungkan beberapa file Python.
- **Pengelolaan Data** — Menggunakan `append()` dan `remove()` untuk menambahkan serta menghapus data.

---

## 🚀 Cara Menjalankan Program

**1. Pastikan Python telah terpasang**

Periksa instalasi Python melalui terminal:

```bash
python --version
```

**2. Buka folder proyek**

Simpan seluruh file Python dalam satu folder, kemudian buka folder tersebut menggunakan Visual Studio Code atau terminal.

**3. Jalankan program**

Masukkan perintah berikut pada terminal:

```bash
python main.py
```

**4. Gunakan program**

Setelah program berjalan, pilih menu yang tersedia sesuai kebutuhan.

---

## 💾 Penyimpanan Data

Program menggunakan struktur data berupa **list** dan **dictionary** untuk menyimpan informasi siswa selama program berjalan.

Data awal siswa telah disediakan di dalam file `data.py`. Pengguna dapat menambahkan, menampilkan, dan menghapus data serta mencatat kehadiran dan aktivitas akademik.

Namun, program ini belum menggunakan database maupun penyimpanan permanen ke dalam file. Oleh karena itu, data yang ditambahkan selama program berjalan hanya bersifat sementara dan akan kembali ke data awal ketika program ditutup dan dijalankan ulang.

---

## 🎯 Tujuan Proyek

Pembuatan program ini bertujuan untuk menerapkan konsep dasar pemrograman Python dalam sebuah sistem sederhana yang memiliki fungsi pengelolaan data pendidikan.

Selain itu, proyek ini diharapkan dapat memberikan gambaran mengenai pemanfaatan teknologi sebagai alat bantu dalam mendukung pencatatan, pemantauan, dan evaluasi kegiatan pendidikan yang sejalan dengan tujuan **SDGs 4: Pendidikan Berkualitas**.

---

<p align="center">
  <b>📚 Teknologi untuk Pendidikan yang Lebih Terorganisasi</b>
  <br/>
  <i>Project Tugas Dasar Pemrograman</i>
</p>
