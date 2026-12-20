# BAB I – PENDAHULUAN
**Penanggung Jawab:** Besse Armelya Cindy Damayanti M.

## 1.1 Latar Belakang dan Masalah Utama

### Layanan, Pengguna, dan Proses Saat Ini

Perpustakaan merupakan salah satu fasilitas pendukung kegiatan akademik yang memiliki peran penting dalam menyediakan sumber informasi dan referensi bagi mahasiswa maupun dosen. Seiring dengan perkembangan teknologi informasi, layanan perpustakaan dituntut untuk menyediakan informasi koleksi yang akurat, mudah diakses, dan sesuai dengan kebutuhan pengguna.

Dalam proyek *Student Learning Platform* pada lingkungan Smart Campus Universitas Muslim Indonesia (UMI), salah satu layanan inti yang dikembangkan adalah Layanan Perpustakaan. Layanan ini mencakup pencarian katalog, peminjaman buku, pengembalian buku, perpanjangan masa peminjaman, serta akses terhadap koleksi digital.

Pengguna utama layanan perpustakaan terdiri atas mahasiswa dan dosen yang membutuhkan referensi akademik. Selain itu, terdapat petugas perpustakaan yang bertanggung jawab dalam pengelolaan koleksi dan pencatatan transaksi, pengelola perpustakaan yang menetapkan kebijakan layanan, serta tim teknologi informasi yang mendukung pengoperasian sistem.

Berdasarkan hasil wawancara dengan staf bagian peminjaman Perpustakaan Utsman bin Affan (PUBA) UMI pada tanggal 26 Oktober 2026, proses pencarian koleksi buku telah memanfaatkan sistem berbasis komputer melalui *Online Public Access Catalog* (OPAC). Setelah menemukan buku yang dibutuhkan, mahasiswa mengambil buku tersebut di rak dan membawanya ke bagian pelayanan peminjaman untuk diproses oleh petugas.

Proses peminjaman buku fisik masih melibatkan pelayanan langsung oleh petugas, termasuk pemberian stempel sebagai bagian dari administrasi peminjaman. Sementara itu, mahasiswa dapat mengajukan perpanjangan masa peminjaman melalui akun MyLibrary dengan ketentuan maksimal satu kali perpanjangan.

Perpustakaan UMI juga menyediakan akses terhadap koleksi digital, salah satunya melalui aplikasi Moco PUBA UMI yang memungkinkan pengguna menelusuri, meminjam, dan membaca buku elektronik.

Berdasarkan hasil wawancara dengan staf Perpustakaan Fakultas Ilmu Komputer (FIKOM) UMI pada tanggal 30 Oktober 2026, diketahui bahwa proses pendataan koleksi perpustakaan fakultas masih berlangsung sehingga katalog belum tersedia secara lengkap. Mahasiswa yang membutuhkan pencarian koleksi lebih luas masih diarahkan ke perpustakaan pusat.

Selain itu, koleksi buku fisik di Perpustakaan FIKOM UMI hanya dapat digunakan untuk membaca di tempat. Perbedaan mekanisme pelayanan antara perpustakaan pusat dan perpustakaan fakultas tersebut perlu dipertimbangkan dalam perancangan arsitektur perangkat lunak.

### Masalah Utama dan Dampak

Masalah utama yang diangkat dalam perancangan arsitektur perangkat lunak ini adalah **ketidaksesuaian informasi ketersediaan buku pada katalog dengan kondisi aktual koleksi yang dibutuhkan pengguna**.

Berdasarkan hasil wawancara langsung dengan mahasiswa pengguna layanan Perpustakaan PUBA UMI pada tanggal 26 Oktober 2026, salah satu responden (R3) menyampaikan bahwa buku yang tercantum dalam sistem pencarian ternyata tidak tersedia ketika hendak dipinjam. Responden juga mengalami kesulitan dalam memperoleh informasi mengenai lokasi rak dan status peminjaman buku.

Kondisi tersebut menyebabkan mahasiswa harus melakukan pencarian secara manual sehingga membutuhkan waktu yang lebih lama untuk memperoleh buku yang dibutuhkan.

Responden lainnya (R4) menyampaikan bahwa informasi mengenai ketersediaan koleksi belum selalu jelas sehingga pengguna mengalami kesulitan dalam memastikan keberadaan buku sebelum datang ke perpustakaan. Sementara itu, responden R5 menyampaikan bahwa penggunaan katalog digital masih membingungkan dan membutuhkan mekanisme pencarian yang lebih sederhana.

Permasalahan tersebut juga perlu ditinjau dari sisi operasional. Berdasarkan hasil wawancara dengan staf perpustakaan, terdapat kendala pada server dan jaringan yang dapat menghambat kelancaran pelayanan digital.

Ketidaksesuaian informasi koleksi dapat memberikan beberapa dampak terhadap pelayanan perpustakaan, antara lain:

1. Meningkatnya waktu yang dibutuhkan pengguna untuk menemukan buku.
2. Kesulitan dalam memastikan status ketersediaan dan lokasi buku.
3. Meningkatnya ketergantungan pengguna terhadap bantuan petugas perpustakaan.
4. Berpotensi menurunkan kepercayaan pengguna terhadap informasi yang ditampilkan pada katalog digital.
5. Berpotensi menghambat efisiensi pelayanan peminjaman dan pengembalian buku.

Berdasarkan permasalahan tersebut, diperlukan rancangan arsitektur perangkat lunak yang mampu mendukung ketepatan informasi koleksi, pembaruan status buku setelah transaksi, ketersediaan layanan, serta kemudahan penggunaan katalog digital.

### Data Pendukung

Pengumpulan data dilakukan melalui wawancara langsung terhadap lima responden yang terdiri atas staf perpustakaan pusat, staf perpustakaan fakultas, dan mahasiswa pengguna layanan perpustakaan. Identitas responden disamarkan menggunakan kode R1 sampai R5.

**Tabel 1.1 Hasil Wawancara dan Implikasi terhadap Rancangan Arsitektur**

| Responden | Waktu | Metode | Temuan Utama | Implikasi terhadap Rancangan |
|---|---|---|---|---|
| R1 – Staf PUBA UMI | 26 Oktober 2026 | Wawancara langsung | Gangguan server dan jaringan dapat menghambat pelayanan perpustakaan. | Diperlukan pemantauan ketersediaan layanan dan mekanisme penanganan gangguan. |
| R2 – Staf Perpustakaan FIKOM UMI | 30 Oktober 2026 | Wawancara langsung | Katalog belum lengkap, koleksi fisik dibaca di tempat, dan pencarian koleksi yang lebih luas masih diarahkan ke perpustakaan pusat. | Diperlukan pengelolaan informasi koleksi berdasarkan unit perpustakaan serta aturan akses yang berlaku. |
| R3 – Mahasiswa | 26 Oktober 2026 | Wawancara langsung | Buku yang tercantum pada katalog tidak tersedia saat hendak dipinjam dan informasi lokasi rak belum memadai. | Diperlukan pembaruan status ketersediaan dan informasi lokasi rak yang akurat. |
| R4 – Mahasiswa | 26 Oktober 2026 | Wawancara langsung | Informasi ketersediaan buku belum selalu jelas dan pengguna membutuhkan pengingat batas waktu pengembalian. | Diperlukan informasi status koleksi yang jelas serta dukungan notifikasi peminjaman. |
| R5 – Mahasiswa | 26 Oktober 2026 | Wawancara langsung | Pengguna mengalami kebingungan dalam menggunakan katalog digital dan membutuhkan pencarian yang lebih sederhana. | Diperlukan rancangan antarmuka pencarian yang mudah dipahami serta penyajian informasi koleksi yang jelas. |

*Sumber: Hasil wawancara langsung responden R1–R5 pada Tugas Kelompok I, Oktober 2026.*

Dokumentasi pendukung wawancara dapat dilihat pada [Lampiran B – Bukti Studi Kasus](../lampiran/B-wawancara.md).

Hasil wawancara menunjukkan adanya kebutuhan terhadap tiga atribut kualitas utama, yaitu *Functional Correctness*, *Availability*, dan *Usability*. Ketiga atribut tersebut menjadi dasar dalam menentukan kebutuhan signifikan arsitektur dan penyusunan skenario atribut kualitas pada BAB II.

Penyebab teknis ketidaksesuaian informasi koleksi serta frekuensi terjadinya gangguan masih memerlukan verifikasi lebih lanjut melalui pemeriksaan data dan pengujian sistem.

## 1.2 Tujuan Desain dan Jenis Proyek (Design Purpose)

Perancangan arsitektur perangkat lunak Layanan Perpustakaan UMI bertujuan menghasilkan rancangan yang dapat digunakan sebagai dasar pengembangan dan penyempurnaan layanan perpustakaan dengan mempertimbangkan kebutuhan fungsional, atribut kualitas, kendala, serta kepentingan para pemangku kepentingan.

Metode yang digunakan dalam perancangan ini adalah *Attribute-Driven Design* (ADD) versi 3.0. Metode tersebut digunakan untuk menyusun rancangan arsitektur secara iteratif berdasarkan kebutuhan yang memiliki pengaruh signifikan terhadap keputusan arsitektur.

Perancangan ini merupakan kelanjutan dari hasil analisis Tugas Kelompok I dan Ujian Tengah Semester (UTS), khususnya pada identifikasi konteks layanan, kebutuhan signifikan arsitektur, dan skenario atribut kualitas.

### Tujuan Desain

Tujuan perancangan arsitektur perangkat lunak Layanan Perpustakaan UMI adalah sebagai berikut:

1. Menghasilkan rancangan arsitektur yang mendukung ketepatan informasi ketersediaan buku dan lokasi rak.
2. Mendukung pembaruan status koleksi berdasarkan transaksi peminjaman dan pengembalian buku.
3. Meningkatkan ketersediaan layanan katalog dan peminjaman melalui mekanisme pemantauan serta pemulihan layanan.
4. Mendukung kemudahan penggunaan sistem pencarian katalog bagi mahasiswa dan dosen.
5. Menyediakan dasar perancangan hubungan antarkomponen layanan perpustakaan.
6. Menghasilkan dokumentasi arsitektur yang dapat digunakan sebagai acuan pengembangan, pengujian, dan pemeliharaan sistem.

### Jenis Proyek dan Kedalaman Desain

**Tabel 1.2 Tujuan Desain dan Jenis Proyek**

| Aspek | Isian |
|---|---|
| Tujuan desain | Menghasilkan rancangan arsitektur perangkat lunak yang mendukung ketepatan informasi koleksi, ketersediaan layanan, kemudahan pencarian katalog, serta pengelolaan transaksi perpustakaan. |
| Jenis proyek | *Brownfield* atau penyempurnaan layanan yang sudah berjalan. |
| Alasan pemilihan | Perpustakaan UMI telah menggunakan OPAC, MyLibrary, dan Moco PUBA UMI serta memiliki mekanisme pelayanan peminjaman yang sudah berjalan. Rancangan perlu mempertimbangkan sistem, prosedur, serta kebijakan yang telah tersedia. |
| Tingkat kedalaman desain | Perancangan mencakup struktur arsitektur, pembagian komponen dan tanggung jawab, hubungan antarkomponen, antarmuka layanan, alur interaksi, pengelolaan data, serta rancangan deployment. |
| Kriteria keberhasilan | Rancangan mampu menjelaskan mekanisme pemenuhan kebutuhan fungsional utama serta menyediakan dasar pengujian terhadap target ketepatan informasi, ketersediaan layanan, dan kemudahan penggunaan. |

Pemilihan jenis proyek *brownfield* didasarkan pada kondisi layanan perpustakaan yang telah memiliki sistem dan prosedur operasional. Oleh karena itu, rancangan arsitektur perlu mempertimbangkan keterbatasan sistem yang telah tersedia, kebutuhan pengembangan, serta kemungkinan integrasi dengan layanan yang sudah digunakan.

### Kriteria Keberhasilan Desain

Kriteria keberhasilan desain mengacu pada kebutuhan signifikan arsitektur yang telah diidentifikasi dalam dokumen UTS dan disesuaikan dengan kebutuhan Final Project.

| ID | Atribut Kualitas | Target Keberhasilan |
|---|---|---|
| QA-01 | Availability | Ketersediaan layanan katalog dan peminjaman minimal 99% pada masing-masing layanan selama periode pengamatan tujuh hari. |
| QA-02 | Functional Correctness | Minimal 95 dari 100 sampel informasi koleksi sesuai dengan data acuan yang dikonfirmasi petugas. Perubahan status buku ditampilkan pada katalog maksimal 5 detik setelah transaksi berhasil dicatat. |
| QA-03 | Usability | Minimal 9 dari 10 mahasiswa mampu menemukan informasi judul, status ketersediaan, dan lokasi rak dalam waktu maksimal 2 menit tanpa bantuan petugas. Waktu respons pencarian ditargetkan kurang dari 2 detik. |

Ketiga kriteria tersebut merupakan target rancangan yang akan digunakan dalam proses evaluasi arsitektur. Pencapaian target perlu dibuktikan melalui pengujian atau pengukuran yang sesuai.

Atribut kualitas *Functional Correctness* menjadi prioritas utama karena berkaitan langsung dengan permasalahan ketidaksesuaian informasi ketersediaan buku yang ditemukan berdasarkan hasil wawancara.

Penjabaran skenario dan metode pengukuran masing-masing atribut kualitas dapat dilihat pada [BAB II – Driver Arsitektur](02-driver.md).

## 1.3 Ruang Lingkup dan Stakeholder

### Ruang Lingkup Sistem

Ruang lingkup perancangan ditetapkan untuk memberikan batasan yang jelas terhadap layanan yang dirancang agar proses pengembangan arsitektur tetap berfokus pada kebutuhan utama pengguna dan permasalahan yang telah diidentifikasi.

Perancangan difokuskan pada Layanan Perpustakaan dalam subsistem *Student Learning Platform* Universitas Muslim Indonesia, khususnya pada pengelolaan informasi koleksi dan transaksi perpustakaan.

**Tabel 1.3 Ruang Lingkup Perancangan Sistem**

| No. | Dalam Ruang Lingkup (In Scope) | Di Luar Ruang Lingkup (Out of Scope) |
|:---:|---|---|
| 1 | Pencarian katalog buku berdasarkan judul dan informasi koleksi. | Pengadaan buku dan koleksi baru. |
| 2 | Penyajian informasi status ketersediaan dan lokasi rak buku. | Penataan rak dan inventarisasi fisik seluruh koleksi. |
| 3 | Pengelolaan transaksi peminjaman dan pengembalian buku di PUBA UMI. | Pengembangan sistem pembayaran denda secara daring. |
| 4 | Pengajuan perpanjangan masa peminjaman sesuai kebijakan perpustakaan. | Perubahan kebijakan dan ketentuan resmi perpustakaan. |
| 5 | Akses terhadap koleksi digital sesuai hak akses yang tersedia. | Pengembangan platform penyedia buku elektronik pihak ketiga. |
| 6 | Pembaruan dan sinkronisasi informasi status koleksi. | Pengadaan perangkat keras dan infrastruktur fisik kampus. |
| 7 | Rancangan pemberitahuan batas waktu pengembalian buku. | Pengembangan sistem gerbang otomatis menggunakan KTM. |
| 8 | Pemantauan ketersediaan layanan dan penanganan gangguan. | Implementasi penuh dan migrasi sistem ke lingkungan produksi. |

Rancangan memperhatikan perbedaan layanan antara Perpustakaan PUBA UMI dan Perpustakaan FIKOM UMI. Peminjaman buku untuk dibawa pulang difokuskan pada layanan PUBA, sedangkan koleksi fisik FIKOM mengikuti ketentuan penggunaan di tempat berdasarkan hasil wawancara.

### Identifikasi Stakeholder

*Stakeholder* merupakan pihak yang terlibat atau memiliki kepentingan terhadap penggunaan, pengelolaan, dan pengembangan sistem. Identifikasi stakeholder dilakukan untuk mengetahui kebutuhan masing-masing pihak serta pengaruhnya terhadap keputusan arsitektur.

Analisis stakeholder mengacu pada hasil pemetaan *Power/Interest* dalam Tugas Kelompok I dan identifikasi stakeholder pada dokumen UTS.

Penilaian dilakukan berdasarkan dua aspek berikut:

- **Power (Pengaruh)** merupakan tingkat kewenangan suatu pihak dalam menentukan kebijakan, keputusan teknis, dan arah pengembangan sistem.
- **Interest (Kepentingan)** merupakan tingkat keterlibatan dan kepentingan suatu pihak terhadap keberhasilan layanan perpustakaan.

Keterangan:

- **T** = Tinggi
- **R** = Rendah

**Tabel 1.4 Identifikasi Stakeholder dan Kebutuhan Utama**

| Stakeholder | Peran | Power (T/R) | Interest (T/R) | Concern Utama |
|---|---|:---:|:---:|---|
| Pengelola Perpustakaan UMI | Menetapkan kebijakan dan mengawasi pelaksanaan layanan perpustakaan. | T | T | Konsistensi kebijakan, keakuratan data, dan efektivitas pelayanan. |
| Tim Pengembang Sistem dan Tim TI UMI | Merancang, mengembangkan, memantau, dan memelihara sistem. | T | T | Ketersediaan layanan, keamanan, kemudahan pemeliharaan, dan pemulihan gangguan. |
| Staf Perpustakaan PUBA UMI | Mengelola transaksi peminjaman, pengembalian, dan perpanjangan buku. | R | T | Ketepatan status koleksi, kemudahan pencatatan transaksi, dan kelancaran pelayanan. |
| Staf Perpustakaan FIKOM UMI | Mengelola informasi koleksi dan pelayanan perpustakaan fakultas. | R | T | Kelengkapan informasi koleksi, kejelasan lokasi, serta keterhubungan dengan perpustakaan pusat. |
| Mahasiswa dan Dosen | Menelusuri katalog, menggunakan koleksi, dan mengakses bahan pustaka digital. | R | T | Kemudahan pencarian, keakuratan status buku, informasi lokasi rak, dan kemudahan akses. |
| Penyedia Koleksi Digital | Menyediakan akses terhadap buku elektronik dan sumber referensi digital. | R | T | Kesesuaian hak akses, ketersediaan konten, dan keterhubungan layanan digital. |

### Peta Power/Interest Stakeholder

Pemetaan *Power/Interest* digunakan untuk mengelompokkan stakeholder berdasarkan tingkat pengaruh dan kepentingannya terhadap pengembangan Layanan Perpustakaan UMI.

| Power / Interest | Kepentingan Rendah (Low Interest) | Kepentingan Tinggi (High Interest) |
|---|---|---|
| **Pengaruh Tinggi (High Power)** | **Keep Satisfied**<br><br>Belum terdapat stakeholder yang teridentifikasi. | **Manage Closely**<br><br>1. Pengelola Perpustakaan UMI<br>2. Tim Pengembang Sistem dan Tim TI UMI |
| **Pengaruh Rendah (Low Power)** | **Monitor**<br><br>Belum terdapat stakeholder yang teridentifikasi. | **Keep Informed**<br><br>1. Staf Perpustakaan PUBA UMI<br>2. Staf Perpustakaan FIKOM UMI<br>3. Mahasiswa dan Dosen<br>4. Penyedia Koleksi Digital |

**Gambar 1.1 Peta Power/Interest Stakeholder Layanan Perpustakaan UMI**

*Sumber: Adaptasi hasil analisis stakeholder A2 Tugas Kelompok I dan identifikasi stakeholder pada dokumen UTS.*

*ID driver terkait: QA-01, QA-02, dan QA-03.*

### Analisis Pemetaan Stakeholder

Berdasarkan hasil pemetaan Power/Interest, stakeholder dikelompokkan ke dalam empat kategori berikut.

#### 1. Manage Closely (Pengaruh Tinggi dan Kepentingan Tinggi)

Kategori ini terdiri atas Pengelola Perpustakaan UMI serta Tim Pengembang Sistem dan Tim TI UMI.

Pengelola perpustakaan memiliki kewenangan dalam menentukan kebijakan layanan, sedangkan tim pengembang dan tim TI memiliki pengaruh terhadap keputusan teknis, struktur arsitektur, serta pengelolaan sistem.

Kedua pihak tersebut perlu dilibatkan secara langsung dalam proses perancangan, pengambilan keputusan, dan evaluasi arsitektur.

#### 2. Keep Satisfied (Pengaruh Tinggi dan Kepentingan Rendah)

Berdasarkan ruang lingkup dan hasil identifikasi stakeholder saat ini, belum terdapat pihak yang termasuk dalam kategori ini.

Apabila pada tahap pengembangan selanjutnya terdapat pihak yang memiliki kewenangan tinggi dengan keterlibatan operasional yang terbatas, pihak tersebut perlu memperoleh informasi strategis sesuai kebutuhannya.

#### 3. Keep Informed (Pengaruh Rendah dan Kepentingan Tinggi)

Kategori ini terdiri atas staf Perpustakaan PUBA UMI, staf Perpustakaan FIKOM UMI, mahasiswa dan dosen, serta penyedia koleksi digital.

Staf perpustakaan memiliki kepentingan tinggi karena menggunakan layanan dalam kegiatan operasional sehari-hari. Mahasiswa dan dosen memiliki kepentingan tinggi karena bergantung pada informasi koleksi untuk memenuhi kebutuhan akademik.

Penyedia koleksi digital memiliki kepentingan terhadap ketersediaan dan kesesuaian akses konten. Pengaruhnya terhadap keputusan arsitektur internal UMI dikategorikan rendah, dengan tetap memperhatikan kewenangannya terhadap lisensi dan akses koleksi digital.

Pihak-pihak tersebut perlu memperoleh informasi perkembangan sistem serta dilibatkan dalam validasi kebutuhan dan evaluasi layanan sesuai perannya.

#### 4. Monitor (Pengaruh Rendah dan Kepentingan Rendah)

Berdasarkan hasil identifikasi yang dilakukan, belum terdapat stakeholder yang termasuk dalam kategori ini karena seluruh pihak yang teridentifikasi memiliki kepentingan langsung terhadap layanan perpustakaan.

Hasil identifikasi dan pemetaan stakeholder tersebut digunakan sebagai dasar dalam menentukan kebutuhan fungsional utama, skenario atribut kualitas, kendala, dan concern arsitektural yang akan dibahas pada BAB II.

---

[Daftar Isi](README.md) | [Beranda](../README.md) | [BAB II – Driver Arsitektur →](02-driver.md)
