# Bukti evaluasi

| ID | Tanggal | Skenario | Metode | Pelaksana | Berkas bukti | Hasil aktual |
| --- | --- | --- | --- | --- | --- | --- |
| EV-01 | 22 Desember 2026 | QA-02: ≥ 95/100 sampel sesuai, pembaruan status ≤ 5 detik | ATAM sederhana (penalaran desain) | Wahyuningsih S. | [Bab V](../laporan/05-evaluasi.md), ADR-001, 003, 004 | Sebagian ditangani. Perkiraan jeda sekitar 3 detik, belum diukur |
| EV-02 | 22 Desember 2026 | QA-01: ketersediaan ≥ 99% selama 7 hari (≥ 9.980 dari 10.080 pemeriksaan) | ATAM sederhana (penalaran desain) | Wahyuningsih S. | [Bab V](../laporan/05-evaluasi.md), ADR-002, 005 | Sebagian ditangani, belum diukur. Gateway, RabbitMQ, dan Elasticsearch masih satu instans |
| EV-03 | 22 Desember 2026 | QA-03: ≥ 9/10 mahasiswa berhasil ≤ 2 menit, respons < 2 detik | ATAM sederhana (penalaran desain) | Wahyuningsih S. | [Bab V](../laporan/05-evaluasi.md), ADR-003, Gambar 3.4 | Sebagian ditangani, belum diuji pengguna |
| EV-04 | - | QA-02: ketepatan dan jeda sinkronisasi | Prototipe, uji 100 sampel, pesan ganda, transaksi serentak | - | - | Belum diuji |
| EV-05 | - | QA-01: kegagalan instans | Pemantauan 7 hari, penghentian instans, promosi replika | - | - | Belum diuji |
| EV-06 | - | QA-03: pencarian mandiri | Uji tugas 10 mahasiswa, ukur waktu respons | - | - | Belum diuji |

Keterbatasan: EV-01 sampai EV-03 berbasis penalaran desain, tanpa prototipe atau pengukuran.

[Catatan uji](log-model.txt) · [Pelacakan driver](pelacakan.csv) · [Bab V](../laporan/05-evaluasi.md) · [Beranda](../README.md)

