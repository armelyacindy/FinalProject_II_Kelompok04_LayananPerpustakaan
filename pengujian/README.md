# Pengujian skenario kualitas

## Rencana pengujian

## 5.X Pengujian Skenario QA-02 (Functional Correctness)

### A. Skenario Pengujian

| **Aspek** | **Isian** |
|---|---|
| ID skenario | QA-02 |
| Tujuan | Menguji ketepatan informasi judul, status ketersediaan, dan lokasi rak setelah transaksi peminjaman atau pengembalian. |
| Target | Minimal 95 dari 100 sampel sesuai data acuan dan pembaruan status maksimal 5 detik. |
| Metode | Pengujian transaksi dan perbandingan data katalog dengan data acuan. |
| Prasyarat | Data koleksi tersedia, transaksi dapat dilakukan, dan mekanisme sinkronisasi telah dikonfigurasi. |
| Lingkungan | Circulation Service, PostgreSQL, RabbitMQ, Index Updater, Elasticsearch, dan Catalog Service. |
| Data uji | 100 sampel data koleksi yang telah dikonfirmasi petugas. |
| Alat ukur | Database, stopwatch, log transaksi, dan pencatatan perubahan status. |
| Pelaksana dan tanggal | Kelompok 04 Bagian II / [tanggal pengujian]. |

### B. Langkah Pengujian

| **Langkah** | **Tindakan** | **Hasil yang Diharapkan** | **Ukuran Respons** |
|---|---|---|---|
| 1 | Memasukkan dan memeriksa 100 sampel data koleksi berdasarkan data acuan. | Data judul, status, dan lokasi rak tersimpan dengan benar. | 100 sampel diperiksa. |
| 2 | Melakukan transaksi peminjaman dan pengembalian buku melalui Circulation Service. | Status buku berubah sesuai transaksi dan event dikirim melalui RabbitMQ. | Transaksi tercatat dengan benar. |
| 3 | Memeriksa kembali informasi koleksi pada katalog setelah proses sinkronisasi. | Informasi katalog sesuai dengan data acuan. | Minimal 95/100 sampel sesuai dan pembaruan maksimal 5 detik. |


## Hasil pengujian

| ID | Hasil aktual | Kesesuaian target | Keterbatasan | Bukti |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |
|  |  |  |  |  |
|  |  |  |  |  |

[Lembar pengukuran](format-pengukuran.csv) · [Kode pengujian](uji_model.py) · [Bukti evaluasi](../bukti-evaluasi/README.md) · [Beranda](../README.md)
