# BAB II   Driver arsitektur

## 2.1 Kebutuhan fungsional utama

Kebutuhan dipilih bila mengubah batas layanan, konsistensi transaksi atau integrasi [2]. Prioritas pertama adalah peminjaman dan pengembalian karena kedua transaksi tersebut mengubah informasi yang dibaca pengguna katalog. Nomor UC dipertahankan pada diagram dan catatan keputusan.

**Tabel 2.1  Kasus penggunaan dan dampaknya terhadap struktur sistem**

| ID | Fungsi | Skenario ringkas | Alasan arsitektural |
| --- | --- | --- | --- |
| UC-01 | Cari buku | Pengguna mencari judul, status dan rak. Metadata luar dapat melengkapi katalog. | Pencarian membaca indeks tanpa mengubah catatan pinjaman. |
| UC-02 | Pinjam buku | Petugas memindai anggota dan eksemplar lalu menerima bukti atau alasan penolakan. | Kuota, status dan transaksi harus diperiksa secara konsisten. |
| UC-03 | Kembalikan | Petugas menutup pinjaman aktif. | Perubahan status memicu pembaruan indeks dan pembatalan pengingat lama. |
| UC-04 | Perpanjang | Pengguna mengajukan tambahan waktu satu kali sesuai aturan. | Layanan memeriksa hak dan riwayat perpanjangan. |
| UC-05 | Akses digital | Pengguna membuka konten yang diizinkan penyedia. | Pemeriksaan hak dipisahkan dari pencarian katalog. |
| UC-06 | Validasi anggota | Layanan memeriksa keaktifan anggota untuk proses pinjam. | Adaptor memisahkan format identitas eksternal dari aturan lokal. |
| UC-07 | Koreksi rak | Staf berwenang mencatat koreksi lokasi koleksi. | Lokasi fisik dapat berubah tanpa transaksi pinjam. |
| UC-08 | Pantau layanan | Tim TI memeriksa kegagalan dan pesan tertunda. | Metrik akses dan usia pesan memerlukan sumber data berbeda. |
| UC-09 | Atur kebijakan | Pengelola menentukan aturan setiap unit dan melihat ringkasan. | Aturan PUBA dan FIKOM harus dapat dibedakan. |

### Skenario acuan

Saat pengguna mencari judul dengan dua eksemplar, sistem menampilkan unit, lokasi dan status masing-masing. Bila satu eksemplar dipinjam, salinan lain tetap terlihat sesuai kondisinya. Petugas memeriksa ulang status di sumber transaksi sebelum mengesahkan pinjaman. Dengan demikian, hasil pencarian yang terlambat diperbarui tidak otomatis mengizinkan pinjaman kedua.

## 2.2 Skenario atribut kualitas dan pohon utilitas

Atribut mengikuti istilah ISO/IEC 25010:2011 yang dipakai pada Tugas 1 [3]. Edisi 2023 menjadi rujukan pembaruan model mutu produk [4]. Istilah usability dipertahankan agar pembandingan dengan UTS konsisten. Target di bawah berasal dari B2 dan skenario UTS. Angka ini harus dibuktikan melalui pengujian.

### QA-01   Ketersediaan layanan

**Tabel 2.2  Skenario QA-01 yang melanjutkan SK-01**

| Unsur | Isi skenario |
| --- | --- |
| Sumber | Kegagalan satu instans layanan utama. |
| Stimulus | Instans Catalog Service atau Circulation Service berhenti merespons. |
| Artefak | API Gateway, dua instans tiap layanan dan akses PostgreSQL. |
| Lingkungan | Katalog dan loket beroperasi pada lingkungan uji. Instans lain tersedia. |
| Respons | Gateway memeriksa kesehatan tiap lima detik, mengeluarkan instans bermasalah dari rute dan mengalihkan permintaan yang aman untuk diulang. |
| Ukuran respons | Sedikitnya 99% pemeriksaan berhasil untuk masing-masing jalur selama tujuh hari, dengan pemeriksaan eksternal tiap menit. |

Bedakan pemeriksaan internal lima detik dari sampel eksternal per menit. Dengan 10.080 sampel per jalur, sedikitnya 9.980 harus berhasil. Catat sampel hilang dan jangan menyatakannya berhasil. Gunakan akun uji serta operasi yang tidak mengubah pinjaman nyata.

### QA-02   Ketepatan informasi koleksi

**Tabel 2.3  Skenario QA-02 yang melanjutkan SK-02**

| Unsur | Isi skenario |
| --- | --- |
| Sumber | Staf PUBA melalui Panel Sirkulasi. |
| Stimulus | Peminjaman atau pengembalian eksemplar berhasil dicatat. |
| Artefak | Circulation Service, PostgreSQL, relay, RabbitMQ, Index Updater, Elasticsearch dan Catalog Service. |
| Lingkungan | Transaksi normal pada koleksi terdata, dengan catatan acuan petugas dan jam pengukuran yang selaras. |
| Respons | Sistem menyimpan transaksi dan peristiwa secara atomik, lalu memperbarui indeks tanpa menimpa versi yang lebih baru. |
| Ukuran respons | Minimal 95 dari 100 sampel cocok untuk judul, status serta rak. Setiap perubahan yang diuji harus terlihat dalam paling lama lima detik sejak commit. |

### Pengukuran ketepatan dan jeda

Pilih 100 eksemplar terdata dan konfirmasikan ketiga atribut dengan petugas pada waktu acuan yang sama. Hitung satu sampel tepat hanya jika ketiganya cocok. Ukur jeda dari commit sampai pembacaan pertama versi baru melalui katalog. Catat perubahan yang belum muncul sebagai kegagalan setelah batas lima detik. Akurasi dan jeda dilaporkan terpisah.

### QA-03   Kemudahan pencarian mandiri

**Tabel 2.4  Skenario QA-03 yang melanjutkan SK-03**

| Unsur | Isi skenario |
| --- | --- |
| Sumber | Mahasiswa atau dosen yang mencari buku. |
| Stimulus | Pengguna ingin mengetahui judul, ketersediaan dan letak eksemplar tertentu. |
| Artefak | Katalog Web, API Gateway, Catalog Service dan indeks Elasticsearch. |
| Lingkungan | Sepuluh mahasiswa mengerjakan tugas sebanding tanpa bantuan pada prototipe dan jaringan uji yang dicatat. |
| Respons | Sistem menyajikan kolom pencarian, filter, status tiap eksemplar dan petunjuk rak. |
| Ukuran respons | Sedikitnya sembilan dari sepuluh peserta benar dalam waktu maksimal dua menit. Waktu respons permintaan pencarian ditargetkan di bawah dua detik. |

Catat durasi dari pemberian tugas sampai jawaban lengkap dan benar. Ukur waktu respons dari pengiriman permintaan sampai hasil diterima. Durasi pengguna berbeda dari waktu respons teknis. Catat perangkat, jaringan, beban, dan ukuran indeks saat uji.

### Pohon utilitas

![Gambar 2.1  Pohon utilitas dan prioritas](../diagram/svg/02-utility-tree.svg)

**Gambar 2.1  Pohon utilitas dan prioritas** · QA-01, QA-02, QA-03  
[Sumber Draw.io](../diagram/sumber/02-utility-tree.drawio) · [PNG HD](../diagram/png/02-utility-tree.png) · Acuan: UTS 5.1 dan B2 Tugas 1.

Ketepatan status menjadi prioritas pertama. Katalog dan transaksi harus tetap selaras ketika satu komponen tertunda. Urutan nilai adalah kepentingan dan kesulitan teknis. H tinggi, M sedang, L rendah.

## 2.2 Prioritas skenario

**Tabel 2.5  Nilai kepentingan dan kesulitan berdasarkan skenario UTS**

| Atribut | Penyempurnaan | ID | Nilai | Alasan |
| --- | --- | --- | --- | --- |
| Ketepatan | Sinkronisasi status | QA-02 | H, H | Langsung menjawab R3 dan melintasi beberapa penyimpanan. |
| Ketersediaan | Pemulihan akses | QA-01 | H, M | Gangguan R1–R2 memerlukan redundansi dan dana. |
| Kemudahan | Pencarian mandiri | QA-03 | H, L | Filter dan tata letak dapat diubah secara lokal. |

## 2.3 Kendala

**Tabel 2.6  Kendala yang memengaruhi keputusan desain**

| ID | Batasan | Sumber | Dampak |
| --- | --- | --- | --- |
| CON-01 | PUBA menetapkan maksimal lima buku selama satu minggu, satu perpanjangan dan denda Rp1.000 per hari keterlambatan. | R1 | Validasi berdasarkan unit. Pembayaran berada di luar cakupan. |
| CON-02 | Koleksi fisik FIKOM untuk baca di tempat. Pendataan belum lengkap. | R2 | Jangan tawarkan pinjam pulang. Tandai data yang belum diverifikasi. |
| CON-03 | Akses digital bergantung pada jaringan dan server. | R1, R2 | Kelola kegagalan dan beri informasi saat akses terganggu. |

## 2.4 Concern arsitektural

**Tabel 2.7  Perhatian lintas layanan**

| ID | Jenis dan perhatian | Penanganan |
| --- | --- | --- |
| CRN-01 | Internal · pesan duplikat atau terlambat | ID peristiwa, versi eksemplar, antrean gagal dan pemantauan. |
| CRN-02 | Umum · akses dan privasi | Pisahkan peran pengguna dan staf. Catat ID teknis tanpa identitas pembaca. |

## 2.5 Daftar driver terpilih

**Tabel 2.8  Prioritas awal sebelum iterasi**

| ID | Jenis dan fokus | Prioritas | Status awal |
| --- | --- | --- | --- |
| UC-01–UC-03 | Fungsi cari dan sirkulasi | Tinggi | Belum |
| QA-02 | Mutu informasi | Utama | Belum |
| QA-01, QA-03 | Akses dan kemudahan | Tinggi | Belum |
| CON-01–CON-03 | Batas operasional | Wajib | Belum |
| CRN-01, CRN-02 | Integritas pesan dan akses | Tinggi | Belum |
| UC-04–UC-09 | Fungsi pendukung | Menengah | Belum |

Anggaran belum terukur. Dua host dan integrasi eksternal merupakan asumsi desain yang perlu dikonfirmasi. Status setelah iterasi dibahas pada BAB III.

---

[Indeks laporan](README.md) · [Diagram](../diagram/README.md) · [Referensi](../referensi/README.md) · [Beranda](../README.md)
