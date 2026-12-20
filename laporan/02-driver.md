# BAB II – DRIVER ARSITEKTUR

**Penanggung Jawab:** Besse Armelya Cindy Damayanti M.

---

Driver arsitektur merupakan sekumpulan kebutuhan, batasan, dan pertimbangan yang memengaruhi pengambilan keputusan dalam proses perancangan arsitektur perangkat lunak. Dalam metode Attribute-Driven Design (ADD) 3.0, identifikasi driver arsitektur dilakukan pada langkah pertama, yaitu meninjau masukan (*Review Inputs*) sebelum memulai iterasi desain [6].

Pada layanan perpustakaan Universitas Muslim Indonesia (UMI), identifikasi driver arsitektur dilakukan berdasarkan hasil wawancara dengan lima responden, hasil analisis Tugas Kelompok 1 [3], serta pengembangan rancangan arsitektur pada dokumen UTS [7].

Permasalahan utama yang mendasari perancangan adalah ketidaksesuaian informasi ketersediaan koleksi pada katalog dengan kondisi aktual ketika pengguna hendak melakukan peminjaman. Selain itu, ketersediaan layanan dan kemudahan penggunaan menjadi pertimbangan penting dalam mendukung kegiatan akademik mahasiswa dan dosen.

## 2.1 Kebutuhan Fungsional Utama (*Primary Functionality*)

Kebutuhan fungsional utama merupakan fungsi sistem yang memiliki pengaruh signifikan terhadap struktur arsitektur, interaksi antarkomponen, pengelolaan data, dan integrasi layanan.

Berdasarkan hasil identifikasi kebutuhan pengguna dan proses bisnis perpustakaan UMI, terdapat lima use case utama yang menjadi dasar perancangan arsitektur.

**Tabel 2.1 Kebutuhan Fungsional Utama Layanan Perpustakaan UMI**

| ID | Use Case Utama | Aktor | Deskripsi Singkat | Alasan Penting bagi Arsitektur |
|---|---|---|---|---|
| UC-01 | Pencarian koleksi | Mahasiswa dan dosen | Pengguna melakukan pencarian koleksi berdasarkan judul atau pengarang serta melihat status ketersediaan, lokasi rak, unit perpustakaan, dan aturan akses. | Memerlukan mekanisme pencarian yang cepat serta sinkronisasi data antara katalog dan transaksi sirkulasi. |
| UC-02 | Peminjaman buku | Mahasiswa dan staf PUBA | Petugas melakukan pemeriksaan data peminjam, batas peminjaman, dan ketersediaan eksemplar sebelum mencatat transaksi. | Memerlukan validasi aturan peminjaman dan konsistensi transaksi untuk mencegah peminjaman ganda. |
| UC-03 | Pengembalian buku | Mahasiswa dan staf PUBA | Petugas mencatat pengembalian buku, memeriksa keterlambatan, dan memperbarui status eksemplar. | Memerlukan pembaruan data transaksi dan sinkronisasi status dengan layanan katalog. |
| UC-04 | Perpanjangan masa peminjaman | Mahasiswa | Pengguna melakukan perpanjangan masa peminjaman melalui akun MyLibrary sesuai ketentuan perpustakaan. | Memerlukan autentikasi, validasi masa peminjaman, dan pemeriksaan riwayat perpanjangan. |
| UC-05 | Akses koleksi digital | Mahasiswa dan dosen | Pengguna mengakses koleksi digital melalui layanan yang tersedia, termasuk Moco PUBA UMI. | Memerlukan integrasi dengan penyedia layanan digital dan pengendalian akses berdasarkan hak pengguna. |

*Sumber — Hasil wawancara R1–R5, Tugas Kelompok 1 [3], dan dokumen UTS [7].*

UC-01, UC-02, dan UC-03 menjadi fungsi yang paling berpengaruh terhadap perancangan arsitektur karena memiliki keterkaitan langsung dengan permasalahan ketepatan informasi koleksi. Setiap transaksi peminjaman dan pengembalian harus menghasilkan perubahan status eksemplar yang dapat diketahui oleh pengguna melalui katalog.

Sementara itu, UC-04 dan UC-05 mendukung kemudahan akses layanan serta memerlukan mekanisme validasi dan integrasi dengan layanan yang telah tersedia.

## 2.2 Skenario Atribut Kualitas dan Pohon Utilitas

Skenario atribut kualitas (*Quality Attribute Scenario*) digunakan untuk mendefinisikan respons sistem terhadap suatu kondisi tertentu secara terukur. Setiap skenario terdiri atas enam unsur, yaitu sumber stimulus, stimulus, artefak, lingkungan, respons, dan ukuran respons [5].

Berdasarkan hasil wawancara, analisis karakteristik arsitektur pada Tugas Kelompok 1 [3], serta identifikasi Architecture Significant Requirements (ASR) pada dokumen UTS [7], ditetapkan tiga atribut kualitas utama dengan mengacu pada ISO/IEC 25010:2011 [4].

1. **Availability**, yaitu ketersediaan layanan.
2. **Functional Correctness**, yaitu ketepatan informasi koleksi.
3. **Usability**, yaitu kemudahan penggunaan.

Kode QA-01, QA-02, dan QA-03 merupakan kelanjutan dari skenario SK-01, SK-02, dan SK-03 pada dokumen UTS.

Target kuantitatif yang digunakan merupakan sasaran perancangan arsitektur yang akan dievaluasi pada tahap pengujian.

### 2.2.1 QA-01 – Ketersediaan Layanan (*Availability*)

Berdasarkan hasil wawancara dengan R1, gangguan server dan jaringan dapat menghambat proses pelayanan perpustakaan. R2 juga menekankan pentingnya ketersediaan layanan dalam mendukung aktivitas perpustakaan.

Kondisi tersebut menunjukkan perlunya rancangan arsitektur yang mampu mempertahankan keberlangsungan layanan ketika terjadi gangguan pada salah satu komponen sistem.

| Atribut ISO/IEC 25010 | Sumber Target | Asumsi |
|---|---|---|
| Reliability – Availability | SK-01 dokumen UTS [7] dan wawancara R1–R2 | Tersedia instans layanan cadangan dan basis data yang dapat diakses selama simulasi gangguan. |

**Tabel 2.2 Skenario Atribut Kualitas QA-01**

| Aspek | Deskripsi |
|---|---|
| Sumber Stimulus (*Source of Stimulus*) | Gangguan atau kegagalan pada salah satu instans layanan. |
| Stimulus (*Stimulus*) | Salah satu instans Catalog Service atau Circulation Service berhenti merespons permintaan. |
| Artefak (*Artifact*) | API Gateway, Catalog Service, Circulation Service, dan PostgreSQL. |
| Lingkungan (*Environment*) | Sistem sedang beroperasi ketika mahasiswa melakukan pencarian katalog atau petugas melakukan transaksi peminjaman. |
| Respons (*Response*) | API Gateway melakukan pemeriksaan kondisi layanan (*health check*) dan mengalihkan permintaan menuju instans layanan yang masih berfungsi. |
| Ukuran Respons (*Response Measure*) | Ketersediaan masing-masing layanan minimal 99% selama tujuh hari pengamatan dengan pemeriksaan setiap satu menit. Health check internal dilakukan setiap 5 detik. |

**Metode Pengukuran dan Kondisi Pengujian**

Pengujian direncanakan melalui pemantauan berkala terhadap layanan katalog dan peminjaman. Setiap pemeriksaan akan dicatat sebagai berhasil atau gagal berdasarkan respons yang diterima.

Simulasi gangguan dilakukan dengan menghentikan salah satu instans layanan pada lingkungan pengujian untuk mengetahui kemampuan sistem dalam mempertahankan akses layanan.

Rumus pengukuran ketersediaan layanan adalah

**Availability (%) = (Jumlah pemeriksaan berhasil / Jumlah pemeriksaan terjadwal) × 100%**

Dalam tujuh hari pengamatan dengan interval pemeriksaan satu menit, terdapat 10.080 pemeriksaan terjadwal untuk setiap layanan. Target ketersediaan minimal 99% tercapai apabila sekurang-kurangnya 9.980 pemeriksaan pada masing-masing layanan berhasil.

### 2.2.2 QA-02 – Ketepatan Informasi Koleksi (*Functional Correctness*)

Functional Correctness merupakan atribut kualitas yang menjadi prioritas utama dalam perancangan layanan perpustakaan UMI.

Berdasarkan hasil wawancara, R3 pernah menemukan informasi buku pada katalog yang ternyata tidak tersedia ketika hendak dipinjam. R4 membutuhkan informasi ketersediaan buku yang lebih jelas sebelum melakukan kunjungan ke perpustakaan.

Selain itu, perbedaan aturan akses koleksi antara PUBA dan FIKOM perlu diperhatikan agar pengguna dapat membedakan koleksi yang dapat dipinjam dengan koleksi yang hanya dapat dibaca di tempat.

| Atribut ISO/IEC 25010 | Sumber Target | Asumsi |
|---|---|---|
| Functional Suitability – Functional Correctness | SK-02 dokumen UTS [7] dan wawancara R2–R4 | Data acuan koleksi telah dikonfirmasi oleh petugas perpustakaan dan waktu antarkomponen sistem telah disinkronkan. |

**Tabel 2.3 Skenario Atribut Kualitas QA-02**

| Aspek | Deskripsi |
|---|---|
| Sumber Stimulus (*Source of Stimulus*) | Staf Perpustakaan PUBA UMI melalui panel sirkulasi. |
| Stimulus (*Stimulus*) | Petugas berhasil mencatat transaksi peminjaman atau pengembalian yang menyebabkan perubahan status suatu eksemplar buku. |
| Artefak (*Artifact*) | Circulation Service, PostgreSQL, RabbitMQ, Index Updater, Elasticsearch, dan Catalog Service. |
| Lingkungan (*Environment*) | Sistem berada dalam kondisi operasional normal ketika transaksi sirkulasi dan pencarian katalog berlangsung. |
| Respons (*Response*) | Circulation Service menyimpan perubahan transaksi dan menghasilkan event StatusBukuBerubah. Event diteruskan melalui RabbitMQ kepada Index Updater untuk memperbarui status eksemplar pada Elasticsearch agar informasi terbaru dapat ditampilkan melalui katalog. |
| Ukuran Respons (*Response Measure*) | Minimal 95 dari 100 sampel memiliki informasi judul, status, dan lokasi rak yang sesuai dengan data acuan. Setiap perubahan status ditampilkan pada katalog maksimal 5 detik setelah transaksi berhasil dicatat. |

**Metode Pengukuran dan Kondisi Pengujian**

Pengujian direncanakan dengan membandingkan 100 sampel informasi koleksi pada katalog dengan data acuan yang telah dikonfirmasi oleh petugas perpustakaan.

Setiap sampel dinyatakan sesuai apabila ketiga informasi berikut memenuhi data acuan.

1. Judul koleksi.
2. Status ketersediaan eksemplar.
3. Lokasi rak koleksi.

Rumus pengukuran ketepatan informasi adalah

**Functional Correctness (%) = (Jumlah sampel sesuai / Jumlah seluruh sampel) × 100%**

Selain ketepatan informasi, dilakukan pengukuran waktu sinkronisasi sejak transaksi berhasil dicatat hingga perubahan status dapat dilihat melalui katalog.

**Waktu sinkronisasi = Waktu status tampil pada katalog − Waktu transaksi berhasil dicatat**

Kedua ukuran tersebut harus memenuhi target yang ditetapkan. Apabila terdapat ketidaksesuaian lokasi rak, petugas perlu melakukan pemeriksaan fisik dan koreksi data koleksi.

### 2.2.3 QA-03 – Kemudahan Penggunaan (*Usability*)

Kemudahan penggunaan merupakan salah satu kebutuhan penting dalam mendukung aktivitas pencarian koleksi perpustakaan.

Berdasarkan wawancara dengan R1 dan R5, pengguna membutuhkan mekanisme pencarian yang sederhana serta informasi status ketersediaan dan lokasi rak yang mudah dipahami.

| Atribut ISO/IEC 25010 | Sumber Target | Asumsi |
|---|---|---|
| Usability – Operability dan Learnability | SK-03 dokumen UTS [7] dan wawancara R1 serta R5 | Peserta pengujian memiliki kemampuan dasar menggunakan perangkat dan memperoleh tugas pencarian dengan tingkat kesulitan yang setara. |

**Tabel 2.4 Skenario Atribut Kualitas QA-03**

| Aspek | Deskripsi |
|---|---|
| Sumber Stimulus (*Source of Stimulus*) | Mahasiswa atau dosen sebagai pengguna layanan perpustakaan. |
| Stimulus (*Stimulus*) | Pengguna memasukkan kata kunci untuk mencari koleksi serta mengetahui status ketersediaan dan lokasi rak buku. |
| Artefak (*Artifact*) | Antarmuka Katalog Web, API Gateway, Catalog Service, dan Elasticsearch. |
| Lingkungan (*Environment*) | Sistem beroperasi dalam kondisi normal dan pengguna melakukan pencarian secara mandiri. |
| Respons (*Response*) | Sistem menampilkan hasil pencarian yang relevan, filter lokasi, status ketersediaan, lokasi rak, dan aturan akses koleksi. |
| Ukuran Respons (*Response Measure*) | Minimal 9 dari 10 mahasiswa berhasil menemukan judul, status, dan lokasi rak buku dalam waktu maksimal 2 menit tanpa bantuan. Waktu respons setiap permintaan pencarian kurang dari 2 detik. |

**Metode Pengukuran dan Kondisi Pengujian**

Pengujian direncanakan dengan melibatkan 10 mahasiswa yang diminta menyelesaikan tugas pencarian koleksi secara mandiri.

Waktu penyelesaian dihitung sejak peserta memulai pencarian hingga berhasil menemukan informasi judul, status ketersediaan, dan lokasi rak buku dengan benar.

Rumus pengukuran keberhasilan tugas adalah

**Task Success Rate (%) = (Jumlah peserta berhasil / Jumlah seluruh peserta) × 100%**

Target keberhasilan tugas ditetapkan minimal 90%. Waktu respons pencarian diukur secara terpisah sebagai ukuran pendukung kinerja sistem, sejak permintaan pencarian dikirim hingga hasil pencarian ditampilkan pada antarmuka pengguna.

Kondisi perangkat dan jaringan dicatat selama proses pengujian.

### 2.2.4 Pohon Utilitas (*Utility Tree*)

Utility Tree merupakan representasi hierarkis yang digunakan untuk mengidentifikasi dan memprioritaskan atribut kualitas berdasarkan kebutuhan pemangku kepentingan dan tingkat kesulitan teknis dalam perancangan arsitektur.

Penyusunan Utility Tree pada layanan perpustakaan UMI terdiri atas empat tingkatan berikut.

1. **Utility**, merupakan akar yang mewakili tujuan kualitas sistem secara keseluruhan.
2. **Quality Attribute**, merupakan atribut kualitas utama yang telah diidentifikasi.
3. **Quality Attribute Refinement**, merupakan penyempurnaan atribut kualitas menjadi kebutuhan yang lebih spesifik.
4. **Architecture Significant Requirement (ASR)**, merupakan kebutuhan signifikan terhadap arsitektur yang dijabarkan melalui skenario dan ukuran respons.

![Utility Tree Layanan Perpustakaan UMI](../diagram/png/02-utility-tree.png)

**Gambar 2.1 Utility Tree Layanan Perpustakaan UMI**

*Driver terkait — QA-01, QA-02, dan QA-03.*

*Sumber — Dikembangkan berdasarkan hasil analisis atribut kualitas Tugas Kelompok 1 [3] dan prioritas skenario pada dokumen UTS [7].*

**Keterangan Warna**

| Warna | Keterangan |
|---|---|
| Biru | Utility |
| Ungu | Quality Attribute |
| Merah muda | Quality Attribute Refinement |
| Oranye | Skenario dan target ASR |

**Keterangan Tingkat Prioritas**

- H (*High*) berarti tinggi.
- M (*Medium*) berarti sedang.
- L (*Low*) berarti rendah.

Pasangan nilai pada setiap skenario menunjukkan tingkat kepentingan bagi layanan (*Business Importance*) dan tingkat kesulitan teknis (*Technical Difficulty*).

Berdasarkan Gambar 2.1, atribut Functional Correctness dikembangkan menjadi ketepatan data koleksi dan sinkronisasi status buku. Atribut Usability dikembangkan menjadi kemudahan pencarian secara mandiri, sedangkan atribut Availability dikembangkan menjadi ketersediaan akses katalog dan peminjaman.

Kelima target terukur pada diagram merupakan penjabaran dari tiga skenario atribut kualitas yang telah ditetapkan.

**Berkas Diagram**

- [Sumber Diagram Draw.io](../diagram/sumber/02-utility-tree.drawio)
- [Diagram Format SVG](../diagram/svg/02-utility-tree.svg)
- [Diagram Format PNG](../diagram/png/02-utility-tree.png)

### 2.2.5 Prioritas Skenario Atribut Kualitas

Penentuan prioritas dilakukan dengan mempertimbangkan dampak atribut kualitas terhadap kebutuhan pengguna, keberlangsungan layanan, dan kompleksitas penerapan solusi teknis.

**Tabel 2.5 Prioritas Skenario Atribut Kualitas**

| Atribut Kualitas | Penyempurnaan | ID Skenario | Kepentingan | Kesulitan | Alasan |
|---|---|---|:---:|:---:|---|
| Functional Correctness | Ketepatan data koleksi dan sinkronisasi status buku | QA-02 | H | H | Menjawab permasalahan utama pengguna dan memerlukan konsistensi data antara transaksi sirkulasi dengan indeks pencarian. |
| Availability | Ketersediaan akses katalog dan peminjaman | QA-01 | H | M | Gangguan layanan dapat menghambat kegiatan perpustakaan. Penanganannya memerlukan mekanisme pemantauan dan instans cadangan. |
| Usability | Kemudahan pencarian koleksi secara mandiri | QA-03 | H | L | Pencarian merupakan aktivitas utama pengguna. Penyempurnaan antarmuka dan filter relatif lebih sederhana apabila data katalog telah tersedia dengan benar. |

*Sumber — Adaptasi prioritas skenario atribut kualitas pada dokumen UTS [7].*

Berdasarkan hasil penilaian tersebut, QA-02 ditetapkan sebagai **Architecturally Significant Requirement (ASR) utama** karena memiliki tingkat kepentingan dan kesulitan teknis yang sama-sama tinggi (H, H).

Ketepatan informasi koleksi membutuhkan koordinasi antara layanan sirkulasi, basis data, mekanisme penyampaian perubahan status, dan indeks pencarian.

QA-01 mendukung keberlangsungan operasional layanan, sedangkan QA-03 mendukung kemudahan pengguna dalam memperoleh informasi koleksi secara mandiri.

## 2.3 Kendala (*Constraints*)

Kendala merupakan batasan yang harus dipertimbangkan dalam perancangan arsitektur karena berasal dari aturan operasional, kondisi lingkungan, atau ketergantungan terhadap layanan yang telah tersedia.

Identifikasi kendala dilakukan berdasarkan hasil wawancara dan analisis proses bisnis perpustakaan UMI.

**Tabel 2.6 Kendala Arsitektur Layanan Perpustakaan UMI**

| ID | Kendala | Sumber | Dampak pada Desain |
|---|---|---|---|
| CON-01 | Peminjaman di PUBA dibatasi maksimal 5 buku dengan masa peminjaman 7 hari, perpanjangan satu kali, dan denda keterlambatan Rp1.000 per hari. | Wawancara R1 dan dokumen UTS [7] | Circulation Service harus menyediakan validasi jumlah buku, masa peminjaman, riwayat perpanjangan, dan perhitungan keterlambatan. |
| CON-02 | Koleksi fisik FIKOM hanya dapat dibaca di tempat dan pendataan koleksi masih berlangsung saat wawancara dilakukan. | Wawancara R2 | Katalog harus membedakan unit perpustakaan, aturan akses, dan kelengkapan data koleksi. |
| CON-03 | Akses layanan bergantung pada kondisi jaringan dan ketersediaan layanan eksternal, termasuk penyedia koleksi digital. | Wawancara R1–R2 dan analisis batasan Tugas Kelompok 1 [3] | Sistem memerlukan penanganan kegagalan koneksi dan pemberitahuan ketika layanan tidak dapat diakses. |

Kendala tersebut memengaruhi pembagian tanggung jawab komponen, mekanisme validasi, dan pengelolaan data koleksi.

Sebagai contoh, sistem harus dapat membedakan buku yang sedang dipinjam, buku yang hanya dapat dibaca di tempat, serta informasi koleksi yang belum dapat diperoleh akibat gangguan layanan.

Pemilihan teknologi seperti PostgreSQL, RabbitMQ, dan Elasticsearch merupakan bagian dari usulan rancangan arsitektur yang masih dapat dievaluasi pada tahap iterasi desain.

## 2.4 Concern Arsitektural (*Architectural Concerns*)

Concern arsitektural merupakan persoalan yang perlu diperhatikan oleh perancang dalam menentukan struktur, mekanisme interaksi, keamanan, dan pemeliharaan sistem.

Concern arsitektural dikelompokkan menjadi dua jenis.

1. **Concern umum**, berkaitan dengan kebutuhan operasional, keamanan, dan penggunaan sistem.
2. **Concern internal**, berkaitan dengan kebutuhan teknis perancang dan pengembang dalam memastikan sistem dapat dikembangkan, diuji, dan dipelihara.

**Tabel 2.7 Concern Arsitektural Layanan Perpustakaan UMI**

| ID | Concern | Jenis | Catatan |
|---|---|---|---|
| CRN-01 | Konsistensi data dan penanganan duplikasi perubahan status | Internal | Setiap perubahan status perlu memiliki identitas dan urutan versi agar pesan yang diterima lebih dari satu kali atau terlambat tidak menyebabkan kesalahan status koleksi. |
| CRN-02 | Keamanan dan pengendalian hak akses | Umum | Hak akses mahasiswa, dosen, petugas perpustakaan, dan administrator perlu dibedakan untuk melindungi data pengguna dan transaksi peminjaman. |
| CRN-03 | Pemantauan layanan dan penanganan kesalahan | Internal | Sistem memerlukan pencatatan kesalahan (*logging*), pemantauan kondisi layanan, dan pemantauan keterlambatan sinkronisasi tanpa mencatat data pribadi yang tidak diperlukan. |

CRN-01 memiliki keterkaitan langsung dengan pencapaian QA-02 karena ketepatan informasi koleksi bergantung pada konsistensi data transaksi.

CRN-02 mendukung perlindungan informasi pengguna dan pembatasan tindakan berdasarkan peran. CRN-03 membantu pengelola mendeteksi gangguan yang dapat memengaruhi QA-01 dan QA-02.

Ketiga concern tersebut menjadi pertimbangan dalam pemilihan konsep desain dan pembagian tanggung jawab komponen pada tahap iterasi ADD.

## 2.5 Daftar Driver Terpilih

Driver terpilih merupakan hasil penggabungan kebutuhan fungsional utama, skenario atribut kualitas, kendala, dan concern arsitektural yang memiliki pengaruh paling besar terhadap perancangan sistem.

Pemilihan driver mempertimbangkan permasalahan utama, kebutuhan pemangku kepentingan, tingkat kesulitan teknis, dan dampaknya terhadap struktur arsitektur.

**Tabel 2.8 Daftar Driver Arsitektur Terpilih**

| ID Driver | Jenis | Ringkasan | Prioritas | Status Awal |
|---|---|---|:---:|---|
| QA-02 | Skenario atribut kualitas | Ketepatan informasi minimal 95 dari 100 sampel dan pembaruan status maksimal 5 detik setelah transaksi. | 1 | Belum ditangani |
| UC-01 | Kebutuhan fungsional | Pencarian koleksi beserta status, lokasi rak, dan aturan akses. | 2 | Belum ditangani |
| UC-02 | Kebutuhan fungsional | Pencatatan peminjaman dan validasi ketersediaan eksemplar. | 3 | Belum ditangani |
| UC-03 | Kebutuhan fungsional | Pencatatan pengembalian dan pembaruan status eksemplar. | 4 | Belum ditangani |
| CRN-01 | Concern internal | Pencegahan duplikasi dan ketidakkonsistenan perubahan status koleksi. | 5 | Belum ditangani |
| QA-01 | Skenario atribut kualitas | Ketersediaan layanan katalog dan peminjaman minimal 99% selama tujuh hari. | 6 | Belum ditangani |
| CON-01 | Kendala | Penerapan aturan peminjaman dan perpanjangan PUBA. | 7 | Belum ditangani |
| CON-02 | Kendala | Pembedaan aturan akses koleksi fisik PUBA dan FIKOM. | 8 | Belum ditangani |
| QA-03 | Skenario atribut kualitas | Minimal 90% peserta berhasil melakukan pencarian mandiri dalam waktu maksimal 2 menit dengan respons pencarian kurang dari 2 detik. | 9 | Belum ditangani |

Prioritas 1 menunjukkan driver yang mendapatkan perhatian paling awal dalam proses perancangan. Driver lainnya tetap menjadi pertimbangan dalam penyempurnaan desain sesuai kebutuhan dan ruang lingkup sistem.

### 2.5.1 Status Penanganan Driver

Daftar driver terpilih digunakan sebagai papan status (*Design Driver Status Board*) yang diperbarui pada setiap iterasi ADD.

Status penanganan driver dikelompokkan menjadi tiga kategori.

| Status | Keterangan |
|---|---|
| Belum ditangani | Driver belum memperoleh keputusan desain pada iterasi yang dilakukan. |
| Sebagian ditangani | Keputusan desain telah memenuhi sebagian kebutuhan driver dan masih memerlukan penyempurnaan. |
| Selesai ditangani | Driver telah memperoleh penyelesaian pada tingkat rancangan yang ditetapkan. |

Status awal seluruh driver ditetapkan sebagai belum ditangani sebelum dimulainya iterasi desain ADD pada proyek final.

### 2.5.2 Dasar Penentuan Prioritas Driver

Ketepatan informasi koleksi menjadi fokus utama karena berkaitan langsung dengan permasalahan yang ditemukan melalui wawancara. Ketidaksesuaian status ketersediaan buku dapat menyebabkan pengguna melakukan pencarian ulang dan mengurangi kepercayaan terhadap informasi katalog.

Perancangan arsitektur perlu mempertimbangkan keseimbangan antara ketepatan informasi, ketersediaan layanan, dan kecepatan pencarian. Penggunaan indeks pencarian dapat mempercepat proses penelusuran koleksi, tetapi memerlukan mekanisme sinkronisasi agar perubahan transaksi dapat segera diketahui oleh pengguna.

Oleh karena itu, keputusan desain pada tahap berikutnya harus dapat ditelusuri kembali kepada driver yang mendasarinya. Daftar driver terpilih menjadi masukan dalam pelaksanaan iterasi Attribute-Driven Design (ADD) 3.0 yang dibahas pada BAB III.

---

## Sumber Data Pendukung

- [Lampiran B – Hasil Wawancara R1–R5](../lampiran/B-wawancara.md)
- [Daftar Pustaka](../referensi/README.md)
- [Dokumentasi Diagram](../diagram/README.md)

---

[← BAB I – Pendahuluan](01-pendahuluan.md) | [Daftar Isi](README.md) | [BAB III – Iterasi ADD →](03-iterasi-add.md)
