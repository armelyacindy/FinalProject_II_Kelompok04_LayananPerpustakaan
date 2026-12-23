# Lampiran A · Catatan keputusan arsitektur


# Lampiran A. ADR Lengkap

**Kelompok 04 Bagian II – Layanan Perpustakaan UMI**

**Tautan repository:** [isi tautan folder /adr]

---

## ADR-001: Sinkronisasi Status Eksemplar dengan Transactional Outbox dan RabbitMQ

### Status dan Tanggal
Diterima pada tingkat rancangan (belum diuji) – 22 Desember 2026.

### Konteks
Status katalog tidak selalu sesuai dengan kondisi sebenarnya. QA-02 menuntut minimal 95 dari 100 sampel sesuai dan pembaruan status maksimal 5 detik. Melanjutkan ADR-UTS-001.

### Alternatif
- A. Panggilan langsung Circulation ke Catalog setelah transaksi.
- B. Polling basis data secara berkala.
- C. Publish–subscribe RabbitMQ dengan outbox (dipilih).

### Keputusan
Perubahan status dan baris outbox disimpan dalam satu transaksi PostgreSQL. Outbox Relay menerbitkan event StatusBukuBerubah ke RabbitMQ. Index Updater memperbarui Elasticsearch secara idempoten.

### Rasional
Menghindari dual write. Event tetap tersimpan saat broker mati dan pesan ganda tidak menimpa versi terbaru.

### Konsekuensi
- Positif: transaksi tidak menunggu pembaruan indeks.
- Negatif: konsistensi indeks bersifat eventual.
- Risiko: target 5 detik gagal jika relay, broker, atau indeks berhenti.
- Tindak lanjut: mengukur jeda dengan prototipe dan menguji pesan ganda.

### Rujukan
[7], [12]; Gambar 3.2, 4.7, 4.13; Tabel 3.14–3.19.

---

## ADR-002: Arsitektur Service-Based dengan Layanan Catalog dan Circulation Terpisah

### Status dan Tanggal
Diterima pada tingkat rancangan (belum diuji) – 22 Desember 2026.

### Konteks
Pencarian dan transaksi sirkulasi memiliki beban serta tanggung jawab berbeda. Sistem bersifat brownfield (OPAC dan MyLibrary).

### Alternatif
- A. Monolit modular.
- B. Service-based dengan Catalog dan Circulation terpisah (dipilih).

### Keputusan
Catalog Service menangani pencarian dan Circulation Service menangani transaksi. Keduanya berada di belakang API Gateway. PostgreSQL digunakan bersama.

### Rasional
Tanggung jawab menjadi lebih jelas dan pencarian dapat tetap berjalan saat Circulation Service terganggu.

### Konsekuensi
- Positif: perubahan dan penambahan instans dapat dilakukan per layanan.
- Negatif: biaya operasi dan pemantauan bertambah.
- Risiko: basis data bersama membatasi isolasi.

### Rujukan
[5], [11]; Gambar 3.1, 4.11; Tabel 3.5–3.9.

---

## ADR-003: PostgreSQL sebagai Sumber Kebenaran dan Elasticsearch sebagai Salinan Baca

### Status dan Tanggal
Diterima pada tingkat rancangan (belum diuji) – 22 Desember 2026.

### Konteks
Pengguna membutuhkan pencarian cepat beserta status dan lokasi rak tanpa membebani transaksi.

### Alternatif
- A. Kueri langsung ke PostgreSQL.
- B. Indeks Elasticsearch (dipilih).

### Keputusan
PostgreSQL menjadi sumber data utama transaksi. Elasticsearch hanya digunakan sebagai salinan baca untuk pencarian dan dapat dibangun ulang dari PostgreSQL.

### Rasional
Memisahkan beban baca dan tulis dengan sumber kebenaran yang jelas.

### Konsekuensi
- Positif: mendukung pencarian dan filter unit/status.
- Negatif: salinan data dapat tertinggal.
- Risiko: lokasi rak bisa salah apabila buku dipindahkan tanpa dicatat.
- Tindak lanjut: rekonsiliasi barcode minimal mingguan.

### Rujukan
[7], [11]; Gambar 3.1, 4.2; Tabel 3.5, 3.9.

---

## ADR-004: Pencegahan Peminjaman Ganda dengan Pembaruan Bersyarat dan Indeks Unik

### Status dan Tanggal
Diterima pada tingkat rancangan (belum diuji) – 22 Desember 2026.

### Konteks
Dua transaksi secara bersamaan dapat meminjam eksemplar yang sama.

### Alternatif
- A. Cek status lalu simpan.
- B. Penguncian eksplisit per baris.
- C. Pembaruan bersyarat dan indeks unik parsial (dipilih).

### Keputusan
Status diubah hanya apabila masih TERSEDIA. Jika tidak ada baris yang berubah, peminjaman ditolak. Indeks unik pada peminjaman berdasarkan eksemplar_id digunakan sebagai pengaman kedua untuk peminjaman aktif.

### Rasional
Lebih ringkas dan aturan tetap berlaku untuk semua instans Circulation Service.

### Konsekuensi
- Positif: mencegah dua peminjaman aktif pada satu eksemplar.
- Negatif: aplikasi harus menampilkan pesan konflik.
- Risiko: setiap eksemplar wajib memiliki ID unik.
- Tindak lanjut: menguji transaksi secara bersamaan.

### Rujukan
[7]; Gambar 4.7, 4.9; Tabel 3.14, 3.18.

---

## ADR-005: Redundansi Layanan, Basis Data Primer–Replika, dan Pemantauan Terpusat

### Status dan Tanggal
Diterima pada tingkat rancangan (belum diuji) – 22 Desember 2026.

### Konteks
Terdapat laporan gangguan server dan jaringan. QA-01 menuntut ketersediaan minimal 99% selama 7 hari.

### Alternatif
- A. Satu instans dengan restart otomatis dan backup.
- B. Dua instans, health check, dan replika standby (dipilih).
- Pemantauan log, metrik, dan peringatan terpusat (dipilih).

### Keputusan
Catalog dan Circulation Service berjalan stateless dengan dua instans pada node berbeda. API Gateway memeriksa `/health` setiap 5 detik. PostgreSQL menggunakan replikasi streaming dengan failover awal manual.

### Rasional
Mengurangi titik kegagalan tunggal pada layanan utama.

### Konsekuensi
- Positif: gangguan satu instans tidak menghentikan layanan.
- Negatif: biaya server dan pemeliharaan meningkat.
- Risiko: gateway, RabbitMQ, dan Elasticsearch masih satu instans.
- Tindak lanjut: simulasi penghentian instans dan pengujian replika.

### Rujukan
[5], [7]; Gambar 3.3, 4.10; Tabel 3.23–3.28.

---

## ADR-006: Aturan Peminjaman Terpusat dengan Pola Strategy

### Status dan Tanggal
Diterima pada tingkat rancangan (belum diuji) – 22 Desember 2026.

### Konteks
Aturan PUBA maksimal 5 buku, 7 hari, perpanjangan satu kali, dan denda Rp1.000 per hari. Aturan tersebut berbeda dengan FIKOM yang menggunakan sistem baca di tempat.

### Alternatif
- A. Aturan ditulis pada setiap operasi.
- B. Komponen aturan terpusat (LoanPolicy) dengan pola Strategy (dipilih).

### Keputusan
Circulation Service menggunakan antarmuka AturanPinjam dengan implementasi AturanPuba dan AturanFikom. Koleksi diberi atribut unit dan aturanAkses.

### Rasional
Aturan setiap unit dapat diubah dan diuji tanpa mengubah alur transaksi.

### Konsekuensi
- Positif: validasi aturan lebih konsisten.
- Negatif: membutuhkan tambahan abstraksi.
- Risiko: pendataan FIKOM belum selesai.
- Tindak lanjut: melengkapi data unit dan aturan akses.

### Rujukan
[7], [10]; Gambar 4.14; Tabel 2.6, 3.29, 3.30.

---

## ADR-007: Pengendalian Akses Berbasis Token dan RBAC Berlapis

### Status dan Tanggal
Diusulkan (menunggu konfirmasi integrasi akun UMI) – 22 Desember 2026.

### Konteks
Mahasiswa, dosen, petugas, dan administrator memiliki hak akses yang berbeda.

### Alternatif
- A. Pemeriksaan peran hanya pada antarmuka.
- B. Token dan RBAC pada API Gateway serta layanan (dipilih).

### Keputusan
Auth Service memetakan akun SIAKAD ke peran. API Gateway memeriksa token dan setiap layanan memeriksa izin operasinya.

### Rasional
Operasi sirkulasi tetap terlindungi meskipun antarmuka dilewati.

### Konsekuensi
- Positif: melindungi data dan transaksi pengguna.
- Negatif: bergantung pada SIAKAD dan Auth Service.
- Risiko: kegagalan Auth Service dapat menghambat login.
- Tindak lanjut: konfirmasi mekanisme integrasi dan menguji akses setiap peran.

### Rujukan
[7]; Gambar 3.4, 4.2; Tabel 2.7, 3.30.

---

**Kelompok 04 Bagian II**  
**Layanan Perpustakaan UMI**


[Bab V](../laporan/05-evaluasi.md) · [Beranda](../README.md)
