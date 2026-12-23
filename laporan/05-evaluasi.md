# BAB V · Evaluasi arsitektur

## 5.1 Evaluasi Arsitektur (ATAM)

### Tabel 5.1 Rencana dan Ruang Lingkup Evaluasi

| **Aspek** | **Isian** |
|---|---|
| Metode dan alasan | ATAM yang disederhanakan, karena mampu menunjukkan risiko, titik sensitivitas, dan trade-off antar-atribut kualitas. |
| Ruang lingkup | Skenario QA-01, QA-02, dan QA-03 dari utility tree. |
| Peserta / tanggal | [isi nama peserta evaluasi] / [isi tanggal pelaksanaan] |
| Artefak desain | Gambar 3.1–3.4, views pada BAB IV, dan ADR-001 sampai ADR-007. |

### Tabel 5.2 Analisis Skenario

| **Skenario** | **Pendekatan** | **Sensitivitas / Trade-off** | **Risiko / Non-risiko** |
|---|---|---|---|
| QA-02 (H,H) | Outbox, RabbitMQ, konsumen idempoten, versi (ADR-001, 003, 004). | Sensitif terhadap interval relay, jumlah konsumen, dan refresh indeks. Transaksi tidak bergantung pada indeks, tetapi katalog dapat tertinggal. | Risiko: broker satu instans; lokasi rak salah bila perpindahan tidak dicatat. Non-risiko: peminjaman ganda, karena dijaga basis data. |
| QA-01 (H,M) | Dua instans, health check, primer–replika, pemantauan (ADR-002, 005). | Sensitif terhadap interval health check dan lama failover manual. Ketersediaan naik, biaya dan kompleksitas bertambah. | Risiko: gateway, RabbitMQ, dan Elasticsearch satu instans; basis data dipakai bersama. |
| QA-03 (H,L) | Status, rak, dan filter pada daftar hasil; indeks pencarian (ADR-003; Iterasi 4). | Informasi langsung terlihat, tetapi tampilan lebih padat. Indeks cepat, tetapi perlu sinkronisasi. | Risiko: data FIKOM belum lengkap; antarmuka belum diuji pengguna. |

Perbandingan berbobot dari UTS memberi skor 2,95 untuk panggilan langsung dan 3,85 untuk publish–subscribe (bobot: ketepatan 40%, ketersediaan 25%, pemeliharaan 15%, kompleksitas 20%). Keduanya baru seimbang bila bobot kompleksitas sekitar 45% dan bobot lain diskalakan proporsional. Skor ini merupakan penilaian tim, bukan hasil pengukuran.

### Tabel 5.3 Bukti dan Hasil per Skenario

| **ID** | **Target** | **Metode & Bukti** | **Hasil / Status** | **Tindak Lanjut** |
|---|---|---|---|---|
| QA-02 | ≥ 95/100 sampel sesuai; pembaruan ≤ 5 detik. | Penalaran desain; perkiraan jeda sekitar 3 detik. | Sebagian ditangani; belum diukur. | Prototipe, uji 100 sampel, uji pesan ganda dan transaksi serentak. |
| QA-01 | ≥ 99% selama 7 hari (≥ 9.980 dari 10.080 pemeriksaan). | Penalaran desain (Gambar 3.3, 4.10). | Sebagian ditangani; belum diukur. | Simulasi penghentian instans dan promosi replika. |
| QA-03 | ≥ 9/10 mahasiswa ≤ 2 menit; respons < 2 detik. | Penalaran desain (Gambar 3.4). | Sebagian ditangani; belum diuji. | Uji tugas dengan 10 mahasiswa dan ukur respons. |

**Keterbatasan:** Evaluasi ini berbasis penalaran desain tanpa prototipe atau pengukuran. Mitigasi risiko meliputi alarm antrean dan outbox tertunda, rekonsiliasi barcode minimal mingguan, serta perencanaan redundansi gateway, broker, dan indeks.


[Pengujian](../pengujian/README.md) · [Bukti evaluasi](../bukti-evaluasi/README.md)

## 5.2 Architecture Decision Record (ADR)

## 5.2 Architecture Decision Record (ADR)

Keputusan berdampak besar dirangkum pada tabel berikut. ADR-001 ditampilkan lengkap karena menangani ASR utama (QA-02); ADR-002 sampai ADR-007 dimuat pada Lampiran A dan seluruhnya disimpan di folder `/adr`. Format ADR mengacu pada Nygard [13] dan template tugas.

Status diterima berarti disetujui pada tingkat rancangan, bukan terbukti melalui pengujian.

### Tabel 5.4 Ringkasan ADR

| **ID** | **Keputusan** | **Driver** | **Iterasi** | **Status** |
|---|---|---|---|---|
| ADR-001 | Sinkronisasi status eksemplar dengan transactional outbox dan RabbitMQ | QA-02, CRN-01, UC-02, UC-03 | 2 | Diterima (rancangan) |
| ADR-002 | Arsitektur service-based dengan layanan Catalog dan Circulation terpisah | UC-01–03, QA-02 | 1 | Diterima (rancangan) |
| ADR-003 | PostgreSQL sebagai sumber kebenaran dan Elasticsearch sebagai salinan baca | UC-01, QA-02, QA-03 | 1 | Diterima (rancangan) |
| ADR-004 | Pencegahan peminjaman ganda dengan pembaruan bersyarat dan indeks unik | UC-02, CRN-01 | 2 | Diterima (rancangan) |
| ADR-005 | Redundansi layanan, basis data primer–replika, dan pemantauan terpusat | QA-01, CRN-03 | 3 | Diterima (rancangan) |
| ADR-006 | Aturan peminjaman terpusat dengan pola Strategy | CON-01, CON-02 | 4 | Diterima (rancangan) |
| ADR-007 | Pengendalian akses berbasis token dan RBAC berlapis | CRN-02 | 4 | Diusulkan |

### Tabel 5.5 ADR-001

| **Aspek** | **Isian** |
|---|---|
| Judul dan nomor | ADR-001 – Sinkronisasi status eksemplar dengan transactional outbox dan RabbitMQ |
| Status dan tanggal | Diterima pada tingkat rancangan (belum diuji) · 22 Desember 2026 |
| Konteks | Status katalog tidak selalu sesuai kondisi sebenarnya (temuan R3). QA-02 (H,H) menuntut minimal 95/100 sampel sesuai dan pembaruan status ≤ 5 detik. Melanjutkan ADR-UTS-001. Driver: QA-02, CRN-01, UC-02, UC-03; Iterasi 2. |
| Alternatif | A. Panggilan langsung Circulation ke Catalog setelah transaksi: sederhana, tetapi kedua layanan saling bergantung (skor UTS 2,95). B. Polling basis data berkala: tanpa broker, tetapi membebani kueri dan jeda bergantung interval. C. Publish–subscribe RabbitMQ dengan outbox: jeda rendah dan event tidak hilang, tetapi komponen bertambah (dipilih; skor publish–subscribe pada UTS 3,85). |
| Keputusan | Perubahan status dan baris outbox disimpan dalam satu transaksi PostgreSQL. Outbox Relay menerbitkan event StatusBukuBerubah ke RabbitMQ (antrean durable, DLQ). Index Updater memperbarui Elasticsearch secara idempoten dengan versi eksemplar (version_type=external). |
| Rasional | Menghindari dual write. Event tetap tersimpan saat broker mati dan pesan ganda atau terlambat tidak menimpa versi baru. Perkiraan jeda: relay, antrean/konsumen, dan refresh indeks masing-masing ≤ 1 detik, sisa cadangan sekitar 2 detik (belum diukur). Matriks UTS menilai publish–subscribe secara umum; skornya tidak menilai polling. |
| Konsekuensi | Positif: transaksi tidak menunggu pembaruan indeks; pelanggan lain (Notification Service) dapat ditambah. Negatif: konsistensi indeks bersifat eventual; relay dan broker harus dipantau; event dapat terkirim lebih dari sekali. Risiko: target 5 detik gagal bila relay, broker, atau indeks berhenti. RabbitMQ masih satu instans. Tindak lanjut: ukur jeda dengan prototipe, uji pesan ganda/terlambat, tetapkan alarm antrean dan outbox tertunda. Usulan dari UTS: baca status dari PostgreSQL bila jeda terlampaui (belum dirinci). |
| Rujukan | [7], [12]; Gambar 3.2, 4.7, 4.13; Tabel 3.14–3.19. |


[Catatan keputusan](../adr/README.md) · [Lampiran A](../lampiran/A-adr.md)

## 5.3 Pelacakan driver ke keputusan


## 5.3 Pelacakan Driver ke Keputusan

**Tabel 5.6 Matriks Pelacakan Driver**

| **Driver** | **Iterasi** | **Keputusan / ADR** | **Diagram** | **Evaluasi / Status** |
|---|---|---|---|---|
| QA-02 | 1, 2 | ADR-001, 003, 004 | Gambar 3.2, 4.7, 4.13 | Sebagian; ukur jeda dan ketepatan |
| UC-01 | 1, 4 | ADR-002, 003 | Gambar 3.1, 3.4, 4.3 | Selesai (rancangan) |
| UC-02 | 1, 2 | ADR-004, 006 | Gambar 4.7, 4.8 | Selesai (rancangan) |
| UC-03 | 1, 2 | ADR-001 | Gambar 4.9, 4.16 | Selesai (rancangan); buku rusak belum ditangani |
| CRN-01 | 2 | ADR-001, 004 | Gambar 3.2, 4.4 | Selesai (rancangan); perlu uji |
| QA-01 | 3 | ADR-005 | Gambar 3.3, 4.10 | Sebagian; masih ada titik gagal tunggal |
| CON-01 | 4 | ADR-006 | Gambar 4.14 | Selesai (rancangan) |
| CON-02 | 4 | ADR-006 | Gambar 4.14 | Sebagian; data FIKOM belum lengkap |
| QA-03 | 4 | ADR-003 | Gambar 3.4 | Sebagian; belum diuji |


[Matriks pelacakan](../bukti-evaluasi/pelacakan.csv)

---

[← Bab IV](04-desain.md) · [Daftar isi](README.md) · [Beranda](../README.md) · [Bab VI →](06-penutup.md)
