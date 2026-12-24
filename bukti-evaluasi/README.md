# Pengujian skenario kualitas

## 5.1 Rencana Pengujian

### Tabel 5.1 Rencana Pengujian QA-01

| Aspek | Isian |
|---|---|
| ID skenario | QA-01 |
| Tujuan | Menguji ketersediaan layanan ketika salah satu instans Catalog atau Circulation Service mengalami gangguan. |
| Target | Ketersediaan masing-masing layanan (Catalog dan Circulation) minimal 99% selama 7 hari. |
| Metode | Pengujian availability dan simulasi kegagalan instans. |
| Prasyarat | Dua instans Catalog Service dan dua instans Circulation Service tersedia dan API Gateway telah dikonfigurasi. |
| Lingkungan | API Gateway, Catalog Service, Circulation Service, dan PostgreSQL. |
| Data uji | Permintaan akses katalog dan kondisi salah satu instans tidak aktif. |
| Alat ukur | Monitoring layanan, health check, dan pencatatan waktu respons. |
| Pelaksana dan tanggal | Tim pengembang, rencana 28 Desember 2026 – 3 Januari 2027. |

### Tabel 5.2 Rencana Pengujian QA-02

| Aspek | Isian |
|---|---|
| ID skenario | QA-02 |
| Tujuan | Menguji kesesuaian status buku antara PostgreSQL, RabbitMQ, Elasticsearch, dan katalog. |
| Target | Minimal 95 dari 100 data sesuai dan sinkronisasi maksimal 5 detik. |
| Metode | Pengujian fungsional dan pengujian sinkronisasi data. |
| Prasyarat | PostgreSQL, RabbitMQ, Elasticsearch, dan Catalog Service tersedia. |
| Lingkungan | Sistem layanan perpustakaan dan basis data. |
| Data uji | 100 data buku dengan perubahan status ketersediaan. |
| Alat ukur | Pemeriksaan data, pencatatan waktu sinkronisasi, dan log sistem. |
| Pelaksana dan tanggal | Tim pengembang, rencana 28 Desember 2026. |

### Tabel 5.3 Rencana Pengujian QA-03

| Aspek | Isian |
|---|---|
| ID skenario | QA-03 |
| Tujuan | Menguji kemudahan mahasiswa dalam mencari buku berdasarkan judul, status, dan lokasi rak. |
| Target | Minimal 9 dari 10 mahasiswa berhasil menemukan buku dalam waktu maksimal 2 menit; respons pencarian kurang dari 2 detik. |
| Metode | Pengujian usability melalui penyelesaian tugas pencarian buku. |
| Prasyarat | Halaman katalog dan data buku tersedia. |
| Lingkungan | Prototipe atau aplikasi layanan perpustakaan berbasis web. |
| Data uji | Kata kunci judul buku, status ketersediaan, dan lokasi rak. |
| Alat ukur | Stopwatch dan lembar pengamatan pengujian. |
| Pelaksana dan tanggal | Tim pengembang dan 10 mahasiswa, rencana 29 Desember 2026. |

## 5.2 Langkah Pengujian

### Tabel 5.4 Langkah Pengujian QA-01

| Langkah | Tindakan | Hasil yang Diharapkan | Ukuran Respons |
|---|---|---|---|
| 1 | Menjalankan dua instans Catalog Service dan Circulation Service. | Kedua instans dapat berjalan. | Status kedua instans aktif. |
| 2 | Mengaktifkan health check API Gateway setiap 5 detik. | API Gateway dapat memantau kondisi layanan. | Pemeriksaan setiap 5 detik. |
| 3 | Menghentikan salah satu instans Catalog Service, lalu Circulation Service secara bergantian. | API Gateway mendeteksi instans yang mengalami gangguan. | Status instans tidak aktif terdeteksi. |
| 4 | Mengirim permintaan akses katalog dan peminjaman. | Permintaan dialihkan ke instans yang masih aktif. | Layanan tetap dapat diakses. |
| 5 | Melakukan pemantauan selama 7 hari. | Ketersediaan layanan mencapai target minimal 99%. | Minimal 9.980 dari 10.080 pemeriksaan berhasil. |

### Tabel 5.5 Langkah Pengujian QA-02

| Langkah | Tindakan | Hasil yang Diharapkan | Ukuran Respons |
|---|---|---|---|
| 1 | Menyiapkan 100 data buku pada PostgreSQL. | Data buku tersimpan dengan benar. | 100 data tersedia. |
| 2 | Memeriksa data awal pada PostgreSQL. | Data awal dapat dibaca sebagai data referensi. | Data sesuai dengan data uji. |
| 3 | Melakukan perubahan status buku. | Perubahan status berhasil disimpan. | Status pada PostgreSQL berubah. |
| 4 | Memeriksa pesan perubahan pada RabbitMQ. | Pesan perubahan status berhasil dikirim. | Pesan diterima oleh konsumen. |
| 5 | Memeriksa pembaruan pada Elasticsearch. | Data indeks diperbarui sesuai perubahan. | Sinkronisasi maksimal 5 detik. |
| 6 | Membandingkan data katalog dengan PostgreSQL. | Status buku pada katalog sesuai dengan data utama. | Minimal 95 dari 100 data sesuai. |

### Tabel 5.6 Langkah Pengujian QA-03

| Langkah | Tindakan | Hasil yang Diharapkan | Ukuran Respons |
|---|---|---|---|
| 1 | Menyiapkan 10 mahasiswa sebagai responden. | Responden siap mengikuti pengujian. | 10 responden tersedia. |
| 2 | Membuka halaman katalog perpustakaan. | Halaman katalog dapat ditampilkan. | Halaman berhasil dibuka. |
| 3 | Memasukkan kata kunci judul buku. | Sistem menampilkan buku yang sesuai. | Hasil pencarian tampil. |
| 4 | Memeriksa status ketersediaan buku. | Informasi status buku dapat ditemukan. | Status buku terlihat jelas. |
| 5 | Mencari lokasi rak buku. | Lokasi rak dapat diketahui. | Informasi rak ditampilkan. |
| 6 | Mencatat waktu penyelesaian pencarian. | Waktu pencarian dapat diukur. | Maksimal 2 menit per responden; respons pencarian < 2 detik. |

## 5.3 Hasil Pengujian

### Tabel 5.7 Hasil Pengujian QA-01

| ID | Hasil Aktual | Kesesuaian Target | Keterbatasan | Bukti |
|---|---|---|---|---|
| QA-01 | Belum dilakukan pengukuran availability secara langsung. | Belum dapat ditentukan. | Pemantauan selama 7 hari dan simulasi gangguan belum dilaksanakan. | Rancangan arsitektur dan rancangan health check (Gambar 3.3, 4.10). |

### Tabel 5.8 Hasil Pengujian QA-02

| ID | Hasil Aktual | Kesesuaian Target | Keterbatasan | Bukti |
|---|---|---|---|---|
| QA-02 | Pengujian terhadap 100 data buku belum dilakukan secara langsung. | Belum dapat ditentukan. | Integrasi PostgreSQL, RabbitMQ, Elasticsearch, dan katalog belum diuji secara langsung. | Rancangan alur sinkronisasi data dan diagram arsitektur. |

### Tabel 5.9 Hasil Pengujian QA-03

| ID | Hasil Aktual | Kesesuaian Target | Keterbatasan | Bukti |
|---|---|---|---|---|
| QA-03 | Pengujian kepada 10 mahasiswa belum dilaksanakan. | Belum dapat ditentukan. | Belum ada hasil pengamatan langsung dari responden. | Rancangan pencarian katalog (Gambar 3.4). |

## 5.4 Rekapitulasi Hasil Pengujian

### Tabel 5.10 Rekapitulasi Hasil Pengujian

| No. | Kode QA | Atribut Kualitas | Target | Hasil Aktual | Kesimpulan |
|---|---|---|---|---|---|
| 1 | QA-01 | Availability | Minimal 99% selama 7 hari. | Belum diukur. | Belum dapat disimpulkan. |
| 2 | QA-02 | Functional Correctness | Minimal 95 dari 100 data sesuai dan sinkronisasi maksimal 5 detik. | Belum diukur. | Belum dapat disimpulkan. |
| 3 | QA-03 | Usability | Minimal 9 dari 10 mahasiswa berhasil dalam maksimal 2 menit; respons < 2 detik. | Belum diukur. | Belum dapat disimpulkan. |



[Lembar pengukuran](format-pengukuran.csv) · [Kode pengujian](uji_model.py) · [Bukti evaluasi](../bukti-evaluasi/README.md) · [Beranda](../README.md)
