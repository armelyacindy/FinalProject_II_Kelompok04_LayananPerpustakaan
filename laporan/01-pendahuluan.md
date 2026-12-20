# BAB I – PENDAHULUAN

**Penanggung Jawab:** Besse Armelya Cindy Damayanti M.

---

## 1.1 Latar Belakang dan Masalah Utama

### 1.1.1 Latar Belakang

Perpustakaan merupakan salah satu fasilitas pendukung kegiatan akademik yang berperan dalam menyediakan sumber informasi, referensi pembelajaran, serta bahan penelitian bagi mahasiswa dan dosen. Universitas Muslim Indonesia (UMI) menyediakan layanan perpustakaan melalui Perpustakaan Utsman bin Affan (PUBA) UMI sebagai perpustakaan pusat serta perpustakaan yang terdapat di lingkungan fakultas [1].

Dalam proyek *Student Learning Platform* yang merupakan bagian dari Smart Campus UMI, Kelompok 04 Bagian II berfokus pada perancangan arsitektur perangkat lunak untuk layanan perpustakaan. Layanan ini mencakup pencarian katalog, peminjaman buku, pengembalian buku, perpanjangan masa peminjaman, serta akses terhadap koleksi digital.

Perpustakaan UMI telah memanfaatkan teknologi informasi untuk mendukung kegiatan pelayanan melalui *Online Public Access Catalog* (OPAC), layanan MyLibrary, serta aplikasi perpustakaan digital Moco PUBA UMI [1], [2].

Berdasarkan hasil wawancara pada Tugas Kelompok I, proses pencarian buku dilakukan melalui katalog digital yang tersedia. Setelah menemukan buku yang dibutuhkan, mahasiswa mengambil buku pada rak dan membawanya ke bagian pelayanan peminjaman. Petugas kemudian melakukan pencatatan transaksi serta memberikan stempel pada buku sebagai bagian dari prosedur administrasi. Perpanjangan masa peminjaman dapat dilakukan melalui akun MyLibrary sesuai dengan ketentuan yang berlaku [3].

Sementara itu, Perpustakaan Fakultas Ilmu Komputer (FIKOM) UMI masih berada dalam tahap pendataan koleksi. Berdasarkan keterangan staf perpustakaan fakultas, koleksi buku fisik yang tersedia hanya diperuntukkan bagi kegiatan membaca di tempat. Mahasiswa yang membutuhkan koleksi lebih lengkap diarahkan ke perpustakaan pusat [3].

### 1.1.2 Masalah Utama dan Dampak

Berdasarkan hasil wawancara dengan staf perpustakaan dan mahasiswa, masalah utama yang diangkat dalam perancangan arsitektur ini adalah **ketidaksesuaian informasi ketersediaan buku pada katalog digital dengan kondisi sebenarnya**.

Salah satu responden mahasiswa (R3) menyampaikan bahwa buku yang tercantum dalam hasil pencarian katalog ternyata tidak tersedia ketika hendak dipinjam. Selain itu, informasi mengenai lokasi rak dan status peminjaman buku dinilai belum cukup jelas sehingga mahasiswa harus melanjutkan pencarian secara manual [3].

Permasalahan tersebut menimbulkan beberapa dampak terhadap pelayanan perpustakaan, antara lain:

1. Mahasiswa membutuhkan waktu lebih lama untuk menemukan buku yang diperlukan.
2. Mahasiswa kesulitan memastikan ketersediaan buku sebelum mengunjungi perpustakaan.
3. Informasi lokasi rak yang kurang jelas menyebabkan pencarian buku kurang efisien.
4. Ketidaksesuaian informasi berpotensi mengurangi kepercayaan pengguna terhadap katalog digital.
5. Gangguan server dan jaringan dapat menghambat proses pencarian maupun transaksi peminjaman buku.

Oleh karena itu, diperlukan rancangan arsitektur perangkat lunak yang mampu mendukung ketepatan informasi koleksi, pembaruan status buku berdasarkan transaksi, ketersediaan layanan, serta kemudahan penggunaan katalog digital.

### 1.1.3 Data dan Bukti Pendukung

Pengumpulan data dilakukan melalui metode wawancara langsung terhadap lima responden yang terdiri atas dua staf perpustakaan dan tiga mahasiswa pengguna layanan perpustakaan.

Wawancara dilaksanakan pada tanggal 26 dan 30 Oktober 2026 di lingkungan Universitas Muslim Indonesia.

**Tabel 1.1 Hasil Wawancara dan Implikasi terhadap Rancangan Arsitektur**

| Kode | Responden | Tanggal | Metode | Temuan Utama | Implikasi terhadap Rancangan |
|---|---|---|---|---|---|
| R1 | Staf Peminjaman PUBA UMI | 26 Oktober 2026 | Wawancara langsung | Terdapat gangguan server dan jaringan yang dapat menghambat pelayanan. | Diperlukan pemantauan ketersediaan layanan dan mekanisme pemulihan gangguan. |
| R2 | Staf Perpustakaan FIKOM UMI | 30 Oktober 2026 | Wawancara langsung | Pendataan koleksi belum lengkap dan buku fisik hanya dapat dibaca di tempat. | Diperlukan informasi unit perpustakaan, lokasi koleksi, serta ketentuan akses yang jelas. |
| R3 | Mahasiswa pengguna PUBA UMI | 26 Oktober 2026 | Wawancara langsung | Informasi ketersediaan buku pada katalog belum selalu sesuai dengan kondisi sebenarnya dan lokasi rak belum cukup jelas. | Diperlukan pembaruan status buku dan informasi lokasi rak yang akurat. |
| R4 | Mahasiswa pengguna PUBA UMI | 26 Oktober 2026 | Wawancara langsung | Ketersediaan buku sulit dipastikan sebelum berkunjung. Pengguna membutuhkan pencarian berdasarkan judul dan pengingat pengembalian. | Diperlukan pencarian berdasarkan judul, informasi status koleksi, dan pertimbangan fitur pengingat. |
| R5 | Mahasiswa pengguna PUBA UMI | 26 Oktober 2026 | Wawancara langsung | Pengguna mengalami kebingungan dalam menggunakan katalog digital untuk mencari buku. | Diperlukan antarmuka pencarian yang sederhana, informatif, dan mudah dipahami. |

*Sumber: Hasil wawancara langsung pada Tugas Kelompok I [3] terhadap responden R1, R3, R4, dan R5 tanggal 26 Oktober 2026 serta R2 tanggal 30 Oktober 2026.*

[Lampiran B – Bukti Studi Kasus dan Hasil Wawancara](../lampiran/B-wawancara.md)

Berdasarkan hasil wawancara tersebut, kelompok mengidentifikasi tiga atribut kualitas utama yang menjadi dasar perancangan arsitektur dengan mengacu pada model kualitas ISO/IEC 25010:2011 [3], [4].

Ketiga atribut kualitas tersebut meliputi:

1. **Functional Correctness (Ketepatan Fungsional)**  
   Memastikan informasi mengenai judul buku, status ketersediaan, dan lokasi rak sesuai dengan data koleksi yang sebenarnya.

2. **Availability (Ketersediaan Layanan)**  
   Memastikan layanan katalog dan peminjaman dapat diakses serta digunakan ketika dibutuhkan.

3. **Usability (Kemudahan Penggunaan)**  
   Memastikan mahasiswa dan staf perpustakaan dapat menggunakan sistem dengan mudah dan memahami informasi yang ditampilkan.

Ketiga atribut kualitas tersebut menjadi dasar dalam menentukan kebutuhan yang signifikan terhadap arsitektur atau *Architecturally Significant Requirements* (ASR) serta penyusunan skenario atribut kualitas pada BAB II [5].

---

## 1.2 Tujuan Desain dan Jenis Proyek (Design Purpose)

Perancangan arsitektur perangkat lunak layanan perpustakaan UMI menggunakan metode *Attribute-Driven Design* (ADD) versi 3.0. Metode ADD merupakan pendekatan perancangan arsitektur yang dilakukan secara iteratif dengan mempertimbangkan kebutuhan fungsional utama, atribut kualitas, kendala, serta perhatian arsitektural yang memengaruhi keputusan desain [6].

Tujuan utama perancangan ini adalah menghasilkan rancangan arsitektur perangkat lunak yang dapat meningkatkan ketepatan informasi koleksi, menjaga ketersediaan layanan, serta memberikan kemudahan bagi pengguna dalam mengakses layanan perpustakaan.

**Tabel 1.2 Tujuan Desain dan Jenis Proyek**

| Aspek | Isian |
|---|---|
| Tujuan desain | Menghasilkan rancangan arsitektur perangkat lunak sebagai dasar pengembangan layanan perpustakaan UMI yang akurat, tersedia, dan mudah digunakan. |
| Jenis proyek | *Brownfield* (penyempurnaan sistem yang telah tersedia). |
| Alasan pemilihan | Perpustakaan UMI telah memiliki layanan OPAC, MyLibrary, Moco PUBA UMI, serta proses pelayanan peminjaman yang telah berjalan. Pengembangan dilakukan dengan mempertimbangkan sistem dan prosedur yang sudah ada. |
| Tingkat kedalaman desain | Mencakup struktur arsitektur, pembagian komponen, tanggung jawab setiap komponen, antarmuka, interaksi antarkomponen, pengelolaan data, dan rancangan deployment. |
| Kriteria keberhasilan | Terpenuhinya target ketepatan informasi koleksi, ketersediaan layanan, dan kemudahan penggunaan berdasarkan skenario atribut kualitas yang ditetapkan. |

### 1.2.1 Kriteria Keberhasilan Desain

Kriteria keberhasilan desain mengacu pada kebutuhan signifikan arsitektur yang telah diidentifikasi dalam dokumen UTS dan disesuaikan dengan kebutuhan Final Project [7].

| ID | Atribut Kualitas | Target Keberhasilan |
|---|---|---|
| QA-01 | Availability | Tingkat ketersediaan layanan katalog dan peminjaman minimal 99% selama periode pengamatan tujuh hari dengan pemeriksaan setiap satu menit. |
| QA-02 | Functional Correctness | Minimal 95 dari 100 sampel informasi buku sesuai dengan data acuan yang dikonfirmasi petugas. Perubahan status buku ditampilkan pada katalog maksimal 5 detik setelah transaksi berhasil dicatat. |
| QA-03 | Usability | Minimal 9 dari 10 mahasiswa berhasil menemukan judul, status ketersediaan, dan lokasi rak buku dalam waktu maksimal 2 menit tanpa bantuan. Waktu respons pencarian kurang dari 2 detik. |

*Sumber: Adaptasi kebutuhan signifikan arsitektur (ASR) dan skenario atribut kualitas pada dokumen UTS [7].*

Dalam perancangan ini, **QA-02 (Functional Correctness)** menjadi prioritas utama karena berkaitan langsung dengan permasalahan ketidaksesuaian informasi ketersediaan buku yang ditemukan dalam hasil wawancara.

QA-01 mendukung keberlangsungan pelayanan perpustakaan, sedangkan QA-03 mendukung kemudahan mahasiswa dalam memperoleh informasi koleksi.

Seluruh nilai pada tabel tersebut merupakan target keberhasilan desain yang akan dievaluasi melalui pengujian sesuai dengan skenario atribut kualitas pada BAB II.

---

## 1.3 Ruang Lingkup dan Stakeholder

### 1.3.1 Ruang Lingkup

Ruang lingkup perancangan arsitektur perangkat lunak difokuskan pada layanan perpustakaan Universitas Muslim Indonesia yang termasuk dalam subsistem *Student Learning Platform*.

Penetapan ruang lingkup dilakukan untuk menentukan batasan pengembangan sistem sehingga proses perancangan tetap sesuai dengan kebutuhan pengguna dan tujuan desain yang telah ditetapkan.

**Tabel 1.3 Ruang Lingkup Perancangan Sistem**

| No. | Termasuk dalam Ruang Lingkup (In Scope) | Tidak Termasuk dalam Ruang Lingkup (Out of Scope) |
|---|---|---|
| 1 | Pencarian katalog buku berdasarkan judul, pengarang, dan lokasi koleksi. | Pengadaan dan pembelian koleksi buku baru. |
| 2 | Penyediaan informasi status ketersediaan buku dan lokasi rak. | Penataan fisik rak dan renovasi gedung perpustakaan. |
| 3 | Pencatatan transaksi peminjaman dan pengembalian buku di PUBA UMI. | Penerapan layanan peminjaman buku untuk dibawa pulang di Perpustakaan FIKOM. |
| 4 | Perpanjangan masa peminjaman buku sesuai dengan ketentuan perpustakaan. | Pengembangan sistem pembayaran denda secara elektronik. |
| 5 | Pembaruan status ketersediaan buku berdasarkan transaksi peminjaman dan pengembalian. | Penggantian seluruh infrastruktur perangkat keras perpustakaan. |
| 6 | Penyediaan akses terhadap koleksi digital sesuai dengan hak akses pengguna. | Pengelolaan lisensi dan pengembangan platform milik penyedia koleksi digital. |
| 7 | Pemantauan ketersediaan layanan dan penanganan gangguan sistem. | Pengendalian perangkat gerbang otomatis menggunakan KTM. |
| 8 | Perancangan arsitektur, komponen, antarmuka, dan deployment sistem. | Implementasi penuh dan migrasi sistem pada lingkungan produksi. |

### 1.3.2 Identifikasi Stakeholder

*Stakeholder* merupakan pihak yang memiliki kepentingan, kewenangan, atau keterlibatan dalam penggunaan, pengelolaan, dan pengembangan suatu sistem perangkat lunak.

Identifikasi stakeholder dilakukan untuk mengetahui kebutuhan setiap pihak serta pengaruhnya terhadap keputusan arsitektur. Analisis ini merupakan pengembangan dari hasil identifikasi stakeholder pada Tugas Kelompok I dan dokumen UTS [3], [7].

**Tabel 1.4 Identifikasi Stakeholder dan Kebutuhan Utama**

| Stakeholder | Peran | Power (T/R) | Interest (T/R) | Concern Utama | Alasan Penempatan |
|---|---|:---:|:---:|---|---|
| Pengelola Perpustakaan UMI | Menetapkan kebijakan dan mengawasi pelayanan perpustakaan. | T | T | Konsistensi kebijakan, ketepatan informasi, dan kualitas pelayanan. | Memiliki kewenangan dalam menentukan kebijakan serta bertanggung jawab terhadap keberhasilan layanan. |
| Tim Pengembang Sistem dan Tim TI UMI | Merancang, mengembangkan, memantau, dan memelihara sistem. | T | T | Ketersediaan sistem, keamanan, kemudahan pemeliharaan, dan pemulihan gangguan. | Memiliki pengaruh langsung terhadap keputusan teknis dan pengembangan arsitektur. |
| Staf Perpustakaan PUBA UMI | Melayani dan mencatat transaksi peminjaman, pengembalian, serta perpanjangan buku. | R | T | Ketepatan status buku dan kelancaran proses transaksi. | Menggunakan sistem secara langsung dalam kegiatan operasional dengan kewenangan kebijakan yang terbatas. |
| Staf Perpustakaan FIKOM UMI | Mengelola dan mendata koleksi perpustakaan fakultas. | R | T | Kelengkapan katalog, kejelasan lokasi koleksi, dan ketentuan akses. | Memiliki kepentingan terhadap pengelolaan koleksi fakultas dengan kewenangan terbatas terhadap sistem pusat. |
| Mahasiswa dan Dosen | Menggunakan layanan pencarian katalog, peminjaman, dan akses koleksi digital. | R | T | Kemudahan penggunaan, ketepatan informasi, dan kecepatan pencarian. | Merupakan pengguna layanan yang terdampak langsung oleh kualitas sistem dan dapat memberikan masukan. |
| Penyedia Koleksi Digital | Menyediakan akses terhadap buku elektronik, jurnal, dan sumber informasi digital. | R | T | Kesesuaian hak akses, lisensi, serta integrasi layanan digital. | Berkepentingan terhadap pemanfaatan koleksi digital dengan pengaruh terbatas terhadap keputusan arsitektur internal UMI. |

*Keterangan:*

- **Power** merupakan tingkat pengaruh atau kewenangan stakeholder terhadap keputusan sistem.
- **Interest** merupakan tingkat kepentingan stakeholder terhadap keberhasilan sistem.
- **T** berarti Tinggi (*High*).
- **R** berarti Rendah (*Low*).
- **Concern** merupakan kebutuhan atau perhatian utama stakeholder terhadap sistem.

*Sumber: Adaptasi hasil analisis stakeholder A2 Tugas Kelompok I [3] dan identifikasi stakeholder pada dokumen UTS [7].*

### 1.3.3 Peta Power/Interest Stakeholder

Pemetaan *Power/Interest* dilakukan untuk mengelompokkan stakeholder berdasarkan tingkat pengaruh dan kepentingannya terhadap perancangan arsitektur layanan perpustakaan UMI.

| Power / Interest | Kepentingan Rendah (Low Interest) | Kepentingan Tinggi (High Interest) |
|---|---|---|
| **Pengaruh Tinggi (High Power)** | **Keep Satisfied**<br>Belum terdapat stakeholder pada kategori ini. | **Manage Closely**<br>1. Pengelola Perpustakaan UMI<br>2. Tim Pengembang Sistem dan Tim TI UMI |
| **Pengaruh Rendah (Low Power)** | **Monitor**<br>Belum terdapat stakeholder pada kategori ini. | **Keep Informed**<br>1. Staf Perpustakaan PUBA UMI<br>2. Staf Perpustakaan FIKOM UMI<br>3. Mahasiswa dan Dosen<br>4. Penyedia Koleksi Digital |

![Power Interest Matrix](../diagram/png/01-pemangku-kepentingan.png)
**Gambar 1.1 Peta Power/Interest Stakeholder Layanan Perpustakaan UMI**

*ID Driver terkait: QA-01, QA-02, dan QA-03.*

*Sumber: Adaptasi matriks Power/Interest Tugas Kelompok I [3] dan dokumen UTS [7].*

Berdasarkan Gambar 1.1, stakeholder dikelompokkan ke dalam empat kategori sebagai berikut.

1. **Manage Closely (Dikelola Secara Intensif)**  
   Pengelola Perpustakaan UMI serta Tim Pengembang Sistem dan Tim TI UMI memiliki tingkat pengaruh dan kepentingan yang tinggi. Kedua pihak perlu dilibatkan secara aktif dalam pengambilan keputusan, penetapan kebutuhan, serta evaluasi rancangan arsitektur.

2. **Keep Satisfied (Menjaga Kepuasan)**  
   Kategori ini mencakup stakeholder dengan tingkat pengaruh tinggi dan kepentingan rendah. Berdasarkan hasil identifikasi, belum terdapat stakeholder yang termasuk dalam kategori ini.

3. **Keep Informed (Diberikan Informasi Secara Berkala)**  
   Staf Perpustakaan PUBA UMI, staf Perpustakaan FIKOM UMI, mahasiswa, dosen, serta penyedia koleksi digital memiliki kepentingan tinggi terhadap keberhasilan layanan. Pihak-pihak tersebut perlu memperoleh informasi mengenai pengembangan sistem serta dilibatkan dalam pengumpulan kebutuhan dan pemberian masukan.

4. **Monitor (Dipantau)**  
   Kategori ini mencakup stakeholder dengan tingkat pengaruh dan kepentingan rendah. Berdasarkan hasil identifikasi, belum terdapat stakeholder dalam kategori ini.

Hasil pemetaan stakeholder menunjukkan bahwa kebutuhan terhadap ketepatan informasi koleksi, ketersediaan layanan, dan kemudahan penggunaan menjadi perhatian utama dalam perancangan arsitektur perangkat lunak layanan perpustakaan UMI.

Kebutuhan tersebut selanjutnya digunakan sebagai dasar dalam menentukan driver arsitektur, kebutuhan fungsional utama, skenario atribut kualitas, kendala, dan concern arsitektural pada BAB II.

---

[Daftar Isi](README.md) | [Beranda](../README.md) | [Daftar Pustaka](../referensi/README.md) | [BAB II – Driver Arsitektur →](02-driver.md)
