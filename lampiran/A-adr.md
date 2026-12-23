# Lampiran A · Catatan keputusan arsitektur

# LAMPIRAN A. ADR LENGKAP

**Kelompok 04 Bagian II – Layanan Perpustakaan UMI**

**Tautan Repository:** [Isi tautan repository]

---

## ADR-001: Sinkronisasi Status Eksemplar dengan Transactional Outbox dan RabbitMQ

| Aspek | Isian |
|---|---|
| Nomor | ADR-001 |
| Status dan Tanggal | Diterima pada tingkat rancangan (belum diuji), 22 Desember 2026 |
| Konteks | Status katalog tidak selalu sesuai kondisi sebenarnya. QA-02 menuntut minimal 95/100 sampel sesuai dan pembaruan status maksimal 5 detik. |
| Alternatif | A. Panggilan langsung Circulation ke Catalog. B. Polling basis data berkala. C. Publish–subscribe RabbitMQ dengan outbox (dipilih). |
| Keputusan | Perubahan status dan baris outbox disimpan dalam satu transaksi PostgreSQL. Outbox Relay menerbitkan event StatusBukuBerubah ke RabbitMQ. Index Updater memperbarui Elasticsearch. |
| Rasional | Menghindari dual write. Event tetap tersimpan saat broker mati dan pesan ganda tidak menimpa versi terbaru. |
| Konsekuensi Positif | Transaksi tidak menunggu pembaruan indeks. |
| Konsekuensi Negatif | Konsistensi indeks bersifat eventual. |
| Risiko | Target 5 detik gagal jika relay, broker, atau indeks berhenti. |
| Tindak Lanjut | Mengukur jeda dengan prototipe dan menguji pesan ganda atau terlambat. |
| Rujukan | [7], [12]; Gambar 3.2, 4.7, 4.13; Tabel 3.14–3.19. |

---

## ADR-002: Arsitektur Service-Based dengan Layanan Catalog dan Circulation Terpisah

| Aspek | Isian |
|---|---|
| Nomor | ADR-002 |
| Status dan Tanggal | Diterima pada tingkat rancangan (belum diuji), 22 Desember 2026 |
| Konteks | Pencarian dan transaksi sirkulasi memiliki beban serta tanggung jawab berbeda. Sistem bersifat brownfield (OPAC dan MyLibrary). |
| Alternatif | A. Monolit modular. B. Service-based dengan Catalog dan Circulation terpisah (dipilih). |
| Keputusan | Catalog Service menangani pencarian dan Circulation Service menangani transaksi. Keduanya berada di belakang API Gateway. PostgreSQL digunakan bersama. |
| Rasional | Tanggung jawab menjadi lebih jelas dan pencarian dapat tetap berjalan saat Circulation Service terganggu. |
| Konsekuensi Positif | Perubahan dan penambahan instans dapat dilakukan per layanan. |
| Konsekuensi Negatif | Biaya operasi, pemantauan, dan sinkronisasi bertambah. |
| Risiko | Basis data bersama membatasi isolasi. |
| Tindak Lanjut | Menjaga disiplin perubahan skema basis data. |
| Rujukan | [5], [11]; Gambar 3.1, 4.11; Tabel 3.5–3.9. |

---

## ADR-003: PostgreSQL sebagai Sumber Kebenaran dan Elasticsearch sebagai Salinan Baca

| Aspek | Isian |
|---|---|
| Nomor | ADR-003 |
| Status dan Tanggal | Diterima pada tingkat rancangan (belum diuji), 22 Desember 2026 |
| Konteks | Pengguna membutuhkan pencarian cepat beserta status dan lokasi rak tanpa membebani transaksi. |
| Alternatif | A. Kueri langsung ke PostgreSQL. B. Indeks Elasticsearch (dipilih). |
| Keputusan | PostgreSQL menjadi sumber data utama transaksi. Elasticsearch hanya digunakan sebagai salinan baca untuk pencarian dan dapat dibangun ulang dari PostgreSQL. |
| Rasional | Memisahkan beban baca dan tulis dengan sumber kebenaran yang jelas. |
| Konsekuensi Positif | Mendukung pencarian dan filter unit/status. |
| Konsekuensi Negatif | Salinan data dapat tertinggal dan menambah penyimpanan. |
| Risiko | Lokasi rak bisa salah apabila buku dipindahkan tanpa dicatat. |
| Tindak Lanjut | Rekonsiliasi barcode minimal mingguan dan pengujian respons pencarian. |
| Rujukan | [7], [11]; Gambar 3.1, 4.2; Tabel 3.5, 3.9. |

---

## ADR-004: Pencegahan Peminjaman Ganda dengan Pembaruan Bersyarat dan Indeks Unik

| Aspek | Isian |
|---|---|
| Nomor | ADR-004 |
| Status dan Tanggal | Diterima pada tingkat rancangan (belum diuji), 22 Desember 2026 |
| Konteks | Dua transaksi secara bersamaan dapat meminjam eksemplar yang sama. |
| Alternatif | A. Cek status lalu simpan. B. Penguncian eksplisit per baris. C. Pembaruan bersyarat dan indeks unik parsial (dipilih). |
| Keputusan | Status diubah hanya apabila masih TERSEDIA. Jika tidak ada baris yang berubah, peminjaman ditolak. Indeks unik pada peminjaman berdasarkan eksemplar_id digunakan sebagai pengaman kedua. |
| Rasional | Lebih ringkas dan aturan berlaku untuk semua instans Circulation Service. |
| Konsekuensi Positif | Mencegah dua peminjaman aktif pada satu eksemplar. |
| Konsekuensi Negatif | Aplikasi harus menampilkan pesan konflik. |
| Risiko | Setiap eksemplar wajib memiliki ID unik. |
| Tindak Lanjut | Menguji transaksi secara bersamaan. |
| Rujukan | [7]; Gambar 4.7, 4.9; Tabel 3.14, 3.18. |

---

## ADR-005: Redundansi Layanan, Basis Data Primer–Replika, dan Pemantauan Terpusat

| Aspek | Isian |
|---|---|
| Nomor | ADR-005 |
| Status dan Tanggal | Diterima pada tingkat rancangan (belum diuji), 22 Desember 2026 |
| Konteks | Terdapat laporan gangguan server dan jaringan. QA-01 menuntut ketersediaan minimal 99% selama 7 hari. |
| Alternatif | A. Satu instans dengan restart otomatis dan backup. B. Dua instans, health check, dan replika standby (dipilih). |
| Keputusan | Catalog dan Circulation Service berjalan stateless dengan dua instans pada node berbeda. API Gateway memeriksa /health setiap 5 detik. PostgreSQL menggunakan replikasi streaming dengan failover awal manual. |
| Rasional | Mengurangi titik kegagalan tunggal pada layanan utama. |
| Konsekuensi Positif | Gangguan satu instans tidak menghentikan layanan. |
| Konsekuensi Negatif | Biaya server dan pemeliharaan meningkat. |
| Risiko | Gateway, RabbitMQ, dan Elasticsearch masih satu instans. |
| Tindak Lanjut | Simulasi penghentian instans dan pengujian promosi replika. |
| Rujukan | [5], [7]; Gambar 3.3, 4.10; Tabel 3.23–3.28. |

---

## ADR-006: Aturan Peminjaman Terpusat dengan Pola Strategy

| Aspek | Isian |
|---|---|
| Nomor | ADR-006 |
| Status dan Tanggal | Diterima pada tingkat rancangan (belum diuji), 22 Desember 2026 |
| Konteks | Aturan PUBA maksimal 5 buku, 7 hari, perpanjangan satu kali, dan denda Rp1.000 per hari. FIKOM menggunakan sistem baca di tempat. |
| Alternatif | A. Aturan ditulis pada setiap operasi. B. Komponen aturan terpusat (LoanPolicy) dengan pola Strategy (dipilih). |
| Keputusan | Circulation Service menggunakan antarmuka AturanPinjam dengan implementasi AturanPuba dan AturanFikom. Koleksi diberi atribut unit dan aturanAkses. |
| Rasional | Aturan setiap unit dapat diubah dan diuji tanpa mengubah alur transaksi. |
| Konsekuensi Positif | Validasi aturan lebih konsisten. |
| Konsekuensi Negatif | Membutuhkan tambahan abstraksi. |
| Risiko | Pendataan FIKOM belum selesai sehingga CON-02 baru sebagian ditangani. |
| Tindak Lanjut | Melengkapi data unit dan aturan akses. |
| Rujukan | [7], [10]; Gambar 4.14; Tabel 2.6, 3.29, 3.30. |

---

## ADR-007: Pengendalian Akses Berbasis Token dan RBAC Berlapis

| Aspek | Isian |
|---|---|
| Nomor | ADR-007 |
| Status dan Tanggal | Diusulkan (menunggu konfirmasi integrasi akun UMI), 22 Desember 2026 |
| Konteks | Mahasiswa, dosen, petugas, dan administrator memiliki hak akses yang berbeda. |
| Alternatif | A. Pemeriksaan peran hanya pada antarmuka. B. Token dan RBAC pada API Gateway serta layanan (dipilih). |
| Keputusan | Auth Service memetakan akun SIAKAD ke peran. API Gateway memeriksa token dan setiap layanan memeriksa izin operasinya. |
| Rasional | Operasi sirkulasi tetap terlindungi meskipun antarmuka dilewati. |
| Konsekuensi Positif | Melindungi data dan transaksi pengguna. |
| Konsekuensi Negatif | Bergantung pada SIAKAD dan Auth Service. |
| Risiko | Kegagalan Auth Service dapat menghambat login. |
| Tindak Lanjut | Konfirmasi mekanisme integrasi dan menguji akses setiap peran. |
| Rujukan | [7]; Gambar 3.4, 4.2; Tabel 2.7, 3.30. |

---

**Kelompok 04 Bagian II**  
**Layanan Perpustakaan UMI**


[Bab V](../laporan/05-evaluasi.md) · [Beranda](../README.md)
