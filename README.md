
# SISTEM PENDATAAN KEHADIRAN DAN AKTIVITAS SISWA

## Deskripsi Proyek

Sistem Pendataan Kehadiran dan Aktivitas Siswa merupakan program sederhana berbasis Python yang dibuat untuk membantu proses pengelolaan data siswa, pencatatan kehadiran, serta pendataan aktivitas akademik. Proyek ini disusun sebagai bagian dari tugas mata kuliah **Dasar Pemrograman** dengan mengangkat tema **Sustainable Development Goals (SDGs) 4: Pendidikan Berkualitas**.

Program ini menyediakan beberapa fitur yang dapat digunakan untuk menambahkan, menampilkan, dan menghapus data siswa, mencatat kehadiran, serta mendokumentasikan aktivitas akademik siswa.

## Identitas Kelompok

**Mata Kuliah:** Dasar Pemrograman

**Anggota Kelompok:**
1. Cinta Nora Hutasoit (261712046)
2. Muhammad Raihan Ikrimah Siregar (261712065)
3. Dance Trisindo Sianturi (261712051)
4. Elvira Natalia Angraini Hutabarat (261712055)
5. Taqiyya Mafaza (261712058)

## Keterkaitan dengan SDGs 4: Pendidikan Berkualitas

SDGs 4 merupakan tujuan pembangunan berkelanjutan yang berfokus pada upaya menjamin pendidikan yang inklusif, merata, dan berkualitas serta mendukung kesempatan belajar sepanjang hayat bagi semua orang.

Proyek ini mendukung SDGs 4 melalui pemanfaatan teknologi untuk membantu pengelolaan data pendidikan. Keterkaitan tersebut diwujudkan melalui beberapa fungsi program, yaitu:

1. **Pendataan Kehadiran Siswa**  
   Membantu mencatat dan merekap kehadiran siswa sehingga tingkat kehadiran dapat dipantau dengan lebih teratur.

2. **Pendataan Aktivitas Akademik**  
   Memungkinkan aktivitas akademik siswa terdokumentasi sehingga kegiatan yang berkaitan dengan proses pembelajaran dapat dipantau.

3. **Pemanfaatan Teknologi dalam Pendidikan**  
   Menggunakan bahasa pemrograman Python sebagai alat bantu dalam pengelolaan dan pengolahan data pendidikan.

4. **Mendukung Evaluasi Pendidikan**  
   Menyediakan rekapitulasi kehadiran dan laporan aktivitas yang dapat menjadi bahan pendukung evaluasi keterlibatan siswa dalam kegiatan pembelajaran.

Dengan demikian, program ini menjadi salah satu bentuk penerapan teknologi sederhana yang dapat mendukung pengelolaan pendidikan secara lebih tertib dan terorganisasi.

## Fitur Program

Program ini memiliki beberapa fitur utama, yaitu:

1. **Tambah Data Siswa** — Menambahkan data siswa ke dalam sistem.
2. **Tampilkan Data Siswa** — Menampilkan seluruh data siswa yang tersedia.
3. **Hapus Data Siswa** — Menghapus data siswa berdasarkan NIM.
4. **Catat Kehadiran** — Mencatat status kehadiran siswa.
5. **Catat Aktivitas Akademik** — Mencatat aktivitas akademik yang dilakukan siswa.
6. **Rekap Kehadiran** — Menampilkan rekapitulasi kehadiran siswa.
7. **Laporan Aktivitas** — Menampilkan catatan aktivitas akademik siswa.

## Struktur File

Berikut merupakan susunan file dalam proyek:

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

**Keterangan:**
- `main.py` : File utama untuk menjalankan program dan menampilkan menu.
- `data.py` : Mengelola data siswa dan fungsi pencarian data.
- `mahasiswa.py` : Mengelola proses pendataan siswa.
- `kehadiran.py` : Mengelola pencatatan dan rekapitulasi kehadiran.
- `aktivitas.py` : Mengelola pencatatan dan laporan aktivitas akademik.
- `helper.py` : Menyediakan fungsi bantuan untuk tampilan dan proses input.
- `README.md` : Berisi informasi dan petunjuk penggunaan program.

## Konsep Pemrograman yang Digunakan

Dalam pembuatan program ini, diterapkan beberapa konsep dasar pemrograman Python, antara lain:

- Variabel dan tipe data.
- List dan dictionary untuk menyimpan data.
- Percabangan menggunakan `if`, `elif`, dan `else`.
- Perulangan menggunakan `for` dan `while`.
- Fungsi menggunakan `def` dan `return`.
- Penggunaan modul dengan `import`.
- Pengelolaan data menggunakan `append()` dan `remove()`.

## Cara Menjalankan Program

1. Pastikan Python telah terpasang pada komputer.
2. Simpan seluruh file program dalam satu folder.
3. Buka folder proyek menggunakan Visual Studio Code atau terminal.
4. Jalankan file utama dengan perintah berikut:

```bash
python main.py
```

5. Setelah program berjalan, pilih menu yang tersedia sesuai kebutuhan.

## Penyimpanan Data

Program menggunakan struktur data berupa list dan dictionary untuk menyimpan informasi siswa selama program berjalan. Data awal siswa telah disediakan di dalam file `data.py`.

Pengguna dapat menambahkan, menampilkan, dan menghapus data serta mencatat kehadiran dan aktivitas akademik. Namun, program ini belum menggunakan database maupun penyimpanan permanen ke dalam file. Oleh karena itu, data yang ditambahkan selama program berjalan hanya bersifat sementara dan akan kembali ke data awal ketika program ditutup dan dijalankan ulang.

## Tujuan Proyek

Pembuatan program ini bertujuan untuk menerapkan konsep dasar pemrograman Python dalam sebuah sistem sederhana yang memiliki fungsi pengelolaan data pendidikan. Selain itu, proyek ini diharapkan dapat memberikan gambaran mengenai pemanfaatan teknologi sebagai alat bantu dalam mendukung pencatatan, pemantauan, dan evaluasi kegiatan pendidikan yang sejalan dengan tujuan SDGs 4.
