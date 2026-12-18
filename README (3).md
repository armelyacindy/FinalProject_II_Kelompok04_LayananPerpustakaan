# Layanan Perpustakaan UMI

**Student Learning Platform · Arsitektur Perangkat Lunak · C3 · Bagian II · Kelompok 04**

[Enam bab](laporan/README.md) · [20 diagram](diagram/README.md) · [Keputusan](adr/README.md) · [Evaluasi](bukti-evaluasi/README.md) · [Kontribusi](lampiran/C-pekerjaan.md)

Bagaimana mahasiswa dapat memastikan buku masih tersedia ketika transaksi di loket baru saja selesai? Rancangan ADD 3.0 ini memisahkan catatan pinjaman dari indeks pencarian. Perubahan status dikirim dari PostgreSQL melalui RabbitMQ ke Elasticsearch. Di loket, keputusan tetap memakai data transaksi terbaru.

![Arsitektur layanan perpustakaan UMI](diagram/svg/07-arsitektur.svg)

**Status proyek** · Draf kelompok untuk peninjauan. Lima kasus pada model lokal lulus. Ketercapaian target layanan dan hasil uji pengguna belum terverifikasi. Sistem yang digambarkan merupakan usulan akademik.

## Navigasi laporan

| BAB | Isi | Fokus |
| --- | --- | --- |
| I | [Pendahuluan](laporan/01-pendahuluan.md) | Bukti wawancara, batas dan stakeholder |
| II | [Driver arsitektur](laporan/02-driver.md) | Fungsi, skenario dan prioritas |
| III | [Tiga iterasi ADD](laporan/03-iterasi-add.md) | Alternatif, kontrak dan tiga sketsa |
| IV | [Desain dan views](laporan/04-desain.md) | 4+1, UML, pola dan cloud |
| V | [Evaluasi dan keputusan](laporan/05-evaluasi.md) | ATAM, ADR dan pelacakan |
| VI | [Penutup](laporan/06-penutup.md) | Simpulan dan tindak lanjut |

## Sasaran kualitas

| ID | Target yang diusulkan | Prioritas |
|---|---|---|
| QA-02 | Judul, status dan lokasi sesuai pada ≥95 dari 100 sampel. Perubahan tampil ≤5 detik. | H, H |
| QA-01 | ≥99% pemeriksaan berhasil per jalur selama tujuh hari. | H, M |
| QA-03 | ≥9 dari 10 peserta berhasil tanpa bantuan dalam ≤2 menit. Respons pencarian <2 detik. | H, L |

![Pohon utilitas](diagram/svg/02-utility-tree.svg)

## Bukti desain

- [Lampiran A · Tiga ADR lengkap](lampiran/A-adr.md) dan [sumber keputusan](adr/README.md)
- [Lampiran B · Wawancara teranonimkan](lampiran/B-wawancara.md)
- [Lampiran C · T01–T30](lampiran/C-pekerjaan.md) dan [matriks CSV](kontribusi/matriks.csv)
- [Protokol T28](pengujian/README.md), [kode model](pengujian/uji_model.py), [hasil lokal](bukti-evaluasi/log-model.txt) dan [pelacakan](bukti-evaluasi/pelacakan.csv)
- [Daftar pustaka IEEE](referensi/README.md)

## Akses penilaian

Pemilik mengatur visibilitas **Private** di GitHub. Hanya pemilik dan kolaborator yang telah menerima undangan yang bisa mengakses repo pribadi ini. Bagikan tautan melalui Kalam setelah akun dosen dapat membuka README, diagram dan riwayat perubahan. Jangan membagikan kata sandi atau token akses.

## Kontribusi

Mulai dari [pembagian kerja](kontribusi/README.md), baca [cara menyunting melalui GitHub](CONTRIBUTING.md), lalu periksa [daftar persiapan pengumpulan](CHECKLIST.md). Identitas lengkap, transkrip sumber dan PDF bernomor induk disimpan di luar repositori privat ini. Gunakan identitas A1–A4 sesuai urutan sampul.
