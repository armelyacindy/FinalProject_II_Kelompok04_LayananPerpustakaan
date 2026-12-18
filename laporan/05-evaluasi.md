# BAB V   Evaluasi arsitektur

## 5.1 Evaluasi arsitektur dengan ATAM

ATAM dipilih untuk membandingkan konsekuensi keputusan pada beberapa atribut mutu sekaligus [8]. Evaluasi ini berupa telaah dokumen dan eksperimen model lokal pada 18 Desember 2026. Belum ada lokakarya ATAM atau daftar peserta terverifikasi. R1–R5 adalah sumber kebutuhan, bukan peserta evaluasi. Persetujuan pemangku kepentingan masih diperlukan.

**Tabel 5.1  Ruang lingkup evaluasi**

| Aspek | Pelaksanaan |
| --- | --- |
| Artefak | Pohon utilitas, alternatif I1–I3, D07, D12, D15, D17, tiga usulan ADR dan log model. |
| Urutan | QA-02 menjadi prioritas pertama, diikuti QA-01 dan QA-03. |
| Metode | Telusuri respons pada jalur normal dan gangguan. Uji sebagian invarian QA-02 dengan data sintetis. |
| Batasan | Tidak ada data produksi, pengukuran tujuh hari, audit fisik 100 buku atau uji dengan sepuluh mahasiswa. |

### Alternatif sinkronisasi status

Matriks berikut meneruskan perbandingan UTS bagian 5.2. A memanggil katalog secara langsung setelah commit. B menyimpan outbox lalu meneruskan event melalui RabbitMQ. Skor 1 sampai 5 menunjukkan preferensi rancangan. Skor kompleksitas yang tinggi berarti lebih sederhana.

**Tabel 5.2  Penilaian alternatif dari dokumen UTS**

| Kriteria | Bobot | A | B | Alasan |
| --- | --- | --- | --- | --- |
| Ketepatan | 40% | 3 | 4 | Outbox dapat dicoba ulang, tetapi sinkronisasi tetap tertunda. |
| Ketersediaan | 25% | 2 | 5 | Loket dapat beroperasi saat indeks gagal. |
| Pemeliharaan | 15% | 3 | 4 | Pelanggan baru tidak mengubah penulis transaksi. |
| Kesederhanaan | 20% | 4 | 2 | A memerlukan lebih sedikit komponen. |
| Skor tertimbang | 100% | 2,95 | 3,85 | Pilihan B unggul pada bobot awal. |

Nilai B diperoleh dari (40 × 4 + 25 × 5 + 15 × 4 + 20 × 2) / 100. Jika bobot kesederhanaan dinaikkan dan tiga bobot lainnya diskalakan secara proporsional, kedua alternatif seimbang pada sekitar 44,8%. Bobot perlu dikonfirmasi oleh kelompok.

### Risiko, sensitivitas dan konsekuensi

**Tabel 5.3  Analisis skenario prioritas**

| Skenario | Pendekatan | Sensitivitas dan kompromi | Risiko serta tindak lanjut |
| --- | --- | --- | --- |
| QA-02 | Transaksi atomik, outbox dan versi. | Jeda relay, panjang antrean dan waktu penyegaran indeks menentukan jeda total. Loket lebih mandiri tetapi katalog dapat tertinggal. | Broker tunggal dapat berhenti. Pantau umur pesan tertua, simpan outbox hingga konfirmasi, lalu ulangi pengiriman. |
| QA-01 | Pemeriksaan kesehatan dan instans cadangan. | Interval terlalu pendek menambah beban. Interval panjang memperlambat deteksi. | Gangguan jaringan bersama atau kegagalan autentikasi menghambat kedua host. Uji pemulihan tiap jalur. |
| QA-03 | Ringkasan status, filter dan lokasi rak. | Banyak detail meningkatkan beban baca. Terlalu sedikit detail menghilangkan informasi penting. | Tampilan status yang kedaluwarsa menyesatkan pengguna. Tampilkan waktu pembaruan dan jalankan uji tugas. |

### Kondisi yang dinilai memadai

Model lokal menolak permintaan pinjam kedua yang diajukan berurutan untuk eksemplar yang sama. Model juga mempertahankan versi terbaru saat pesan lama datang belakangan. Dalam dua keadaan terbatas tersebut, pengulangan pesan atau permintaan berurutan tidak mengubah hasil akhir secara keliru.

### Risiko yang berada di luar transaksi

Jika buku berpindah rak tanpa dipindai, pembaruan event sirkulasi tidak memberi tahu sistem. Langkah koreksi UC-07 dan pemeriksaan fisik berkala oleh petugas diperlukan. Hasil audit perlu memisahkan kesalahan lokasi dari kesalahan status agar tindakan perbaikan sesuai penyebabnya.

### Analisis batas waktu

Jeda lima detik mencakup tunggu relay, pengiriman broker, proses konsumen, penyegaran indeks dan pembacaan pengguna. Pengamatan terhadap satu bagian saja tidak membuktikan keseluruhan batas. Jika frekuensi pengambilan relay sepuluh detik, pesan yang masuk sesaat setelah satu putaran sudah dapat melampaui sasaran sebelum mencapai indeks.

### Bukti dan hasil per skenario

**Tabel 5.4  Hasil yang tersedia dan tindak lanjut**

| ID | Target | Metode dan bukti | Hasil serta tindak lanjut |
| --- | --- | --- | --- |
| QA-01 | ≥99% per jalur selama tujuh hari | Telaah D05, D15 dan rencana ukur. | Belum diukur. Kumpulkan 10.080 sampel per jalur dan laporkan sampel yang hilang. |
| QA-02 | ≥95/100 cocok dan setiap jeda ≤5 detik | Model lokal SQLite dan proyeksi dalam memori. Log tersimpan di bukti-evaluasi. | Sebagian mekanisme lulus uji model. Lakukan pencocokan petugas dan ukur waktu sampai indeks terbaca. |
| QA-03 | ≥9/10 mandiri dalam ≤120 detik dan respons <2 detik | Telaah alur D08 dan D20. | Belum diukur. Lakukan uji pengguna dan rekam waktu respons teknis secara terpisah. |

### Eksperimen model pada QA-02

Lima uji otomatis dijalankan dengan Python 3.12 dan SQLite pada satu eksemplar sintetis. Kode tersimpan di pengujian/uji_model.py dan hasil di bukti-evaluasi/log-model.txt. Eksperimen ini tidak menggunakan data perpustakaan asli.

**Tabel 5.5  Lima kasus pada model lokal**

| Kasus | Hasil yang diamati | Putusan |
| --- | --- | --- |
| Dua pinjaman berurutan | Hanya permintaan pertama diterima. | Lulus |
| Gangguan sebelum outbox ditulis | Perubahan status ikut dibatalkan. | Lulus |
| Pesan yang sama diterima dua kali | Proyeksi tetap pada versi yang sama. | Lulus |
| Pesan lama diterima belakangan | Versi baru tetap tersimpan. | Lulus |
| Pengiriman ditunda | Status baru terlihat setelah pesan diterima. | Lulus |

Model menggunakan satu koneksi dan tidak menjalankan PostgreSQL, RabbitMQ atau Elasticsearch. Hasilnya tidak membuktikan konkurensi, ketahanan broker, latensi produksi, atau kesesuaian data fisik. Bukti tersebut perlu dilengkapi dengan prototipe terintegrasi dan pengukuran sesuai protokol.

## 5.2 Architecture Decision Record

Ringkasan keputusan di bawah disusun pada 18 Desember 2026. Ketiganya berstatus usulan untuk final project. Keputusan penting didokumentasikan terpisah agar konteks, pilihan dan konsekuensinya dapat ditinjau [9]. Teks lengkap tersedia di Lampiran A dan direktori adr.

**Tabel 5.6  Keputusan desain utama**

| ID | Konteks dan alternatif | Keputusan dan alasan | Konsekuensi |
| --- | --- | --- | --- |
| ADR-001 | Aturan tiap unit berbeda. Pertimbangkan aplikasi tunggal atau layanan domain. | Pisahkan katalog, sirkulasi, akses dan aturan agar batas tulis jelas. | Perlu kontrak antarlayanan. |
| ADR-002 | Katalog dapat tertinggal. Pilih panggilan sinkron atau pesan setelah commit. | Gunakan outbox dan konsumen berversi agar dapat mencoba ulang. | Butuh broker dan pemantauan jeda. |
| ADR-003 | Gangguan dan kesulitan pencarian. Bandingkan satu instans dengan dua instans. | Gunakan pengalihan permintaan dan tampilan status ringkas. | Biaya tambahan dan risiko kegagalan bersama. |

## 5.3 Pelacakan driver ke keputusan

**Tabel 5.7  Penelusuran kebutuhan utama hingga evaluasi**

| Driver | Iterasi | ADR | Diagram | Status dan bukti lanjutan |
| --- | --- | --- | --- | --- |
| UC-01, QA-03 | I1, I3 | 001, 003 | D08, D20 | Uji peserta dan respons tertunda. |
| UC-02, UC-03 | I1, I2 | 001, 002 | D09, D12, D13 | Model berurutan lulus. Uji transaksi paralel. |
| QA-02, CRN-01 | I2, I3 | 002, 003 | D04, D14, D17 | Model sebagian. Audit rak dan jeda diperlukan. |
| QA-01, CON-03 | I1, I3 | 001, 003 | D05, D15 | Pengalihan dirancang. Pantau tujuh hari. |
| CON-01, CON-02 | I1 | 001 | D18 | Aturan dimodelkan. Uji batas dan validasi unit. |
| CRN-02 | I1 | 001 | D10, D19 | Konfirmasi akses mitra dan pembatasan peran. |

---

[Indeks laporan](README.md) · [Diagram](../diagram/README.md) · [Referensi](../referensi/README.md) · [Beranda](../README.md)
