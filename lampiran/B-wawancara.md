# LAMPIRAN B – BUKTI STUDI KASUS DAN HASIL WAWANCARA

**Penanggung Jawab:** Besse Armelya Cindy Damayanti M.

---

## B.1 Sumber Data

Pengumpulan data dilakukan melalui wawancara langsung dengan staf perpustakaan dan mahasiswa pengguna layanan perpustakaan Universitas Muslim Indonesia (UMI).

Wawancara dilakukan untuk mengetahui proses pelayanan yang sedang berjalan, kendala yang dihadapi, kebutuhan pengguna, serta prioritas pengembangan sistem yang menjadi dasar dalam perancangan arsitektur perangkat lunak layanan perpustakaan.

Data yang digunakan merupakan hasil pengumpulan data pada Tugas Kelompok I yang dilanjutkan dalam dokumen UTS dan Final Project mata kuliah Arsitektur Perangkat Lunak [3], [7].

Identitas responden disamarkan menggunakan kode R1 sampai R5 untuk menjaga kerahasiaan informasi pribadi.

**Tabel B.1 Identifikasi Sumber Data Wawancara**

| Kode | Peran Responden | Metode | Tanggal | Lokasi | Bukti Wawancara |
|---|---|---|---|---|---|
| R1 | Staf Bagian Peminjaman Buku | Wawancara langsung | 26 Oktober 2026 | Perpustakaan Utsman bin Affan (PUBA) UMI | [Hasil Wawancara R1](#b21-responden-r1) |
| R2 | Staf Perpustakaan Fakultas Ilmu Komputer | Wawancara langsung | 30 Oktober 2026 | Perpustakaan FIKOM UMI | [Hasil Wawancara R2](#b22-responden-r2) |
| R3 | Mahasiswa | Wawancara langsung | 26 Oktober 2026 | Perpustakaan PUBA UMI | [Hasil Wawancara R3](#b23-responden-r3) |
| R4 | Mahasiswa | Wawancara langsung | 26 Oktober 2026 | Perpustakaan PUBA UMI | [Hasil Wawancara R4](#b24-responden-r4) |
| R5 | Mahasiswa | Wawancara langsung | 26 Oktober 2026 | Perpustakaan PUBA UMI | [Hasil Wawancara R5](#b25-responden-r5) |

*Sumber: Dokumentasi wawancara langsung Kelompok 04 Bagian II, Oktober 2026.*

---

## B.2 Hasil Wawancara Responden

Bagian ini menyajikan ringkasan pertanyaan dan jawaban berdasarkan dokumentasi wawancara yang telah dilakukan. Jawaban disajikan dalam bentuk parafrasa dengan mempertahankan makna informasi yang disampaikan oleh masing-masing responden.

### B.2.1 Responden R1

**Staf Bagian Peminjaman Buku Perpustakaan PUBA UMI**

| Keterangan | Informasi |
|---|---|
| Kode responden | R1 |
| Peran | Staf bagian peminjaman buku |
| Tanggal | 26 Oktober 2026 |
| Lokasi | Perpustakaan Utsman bin Affan UMI |
| Metode | Wawancara langsung |
| Dokumentasi | [Lihat PDF Wawancara R1](HASIL%20WAWANCARA%20Apl%20R1.pdf) |

**Tabel B.2 Hasil Wawancara Responden R1**

| No. | Pertanyaan | Ringkasan Jawaban |
|---|---|---|
| 1 | Bagaimana proses pencarian katalog, peminjaman, dan perpanjangan buku yang berlaku saat ini? | Mahasiswa mencari buku melalui komputer yang tersedia di perpustakaan. Setelah menemukan buku, mahasiswa membawanya ke bagian pelayanan peminjaman untuk diproses dan diberikan stempel. Perpanjangan dapat dilakukan melalui akun MyLibrary maksimal satu kali. |
| 2 | Apakah pencarian katalog, peminjaman, dan perpanjangan buku sudah dapat dilakukan secara online? | Pencarian katalog menggunakan OPAC (*Online Public Access Catalog*). Peminjaman buku fisik masih melibatkan petugas, sedangkan perpanjangan dapat dilakukan melalui MyLibrary. |
| 3 | Apakah perpustakaan menyediakan e-book atau jurnal digital? Bagaimana cara mahasiswa mengaksesnya? | Perpustakaan menyediakan koleksi digital melalui Moco PUBA UMI yang memungkinkan mahasiswa menjelajahi, meminjam, dan membaca buku elektronik secara daring maupun luring. Jurnal ilmiah dapat diakses melalui layanan elektronik pada situs resmi perpustakaan. |
| 4 | Apa kendala yang paling sering terjadi dalam pelayanan perpustakaan? | Kendala yang sering terjadi berkaitan dengan gangguan server dan jaringan sehingga dapat menghambat pelayanan digital. |
| 5 | Apa saja keterbatasan dari segi teknologi, biaya, dan operasional? | Terdapat kendala pada server, jaringan, dan pencetakan dokumen. Peminjaman dibatasi maksimal lima buku per mahasiswa dengan masa peminjaman satu minggu serta denda keterlambatan sebesar Rp1.000 per hari. |
| 6 | Siapa saja pihak yang bertanggung jawab terhadap pengelolaan perpustakaan dan sistem digitalnya? | Pengelolaan teknologi informasi melibatkan tim TI yang bertanggung jawab terhadap sistem pendukung pelayanan perpustakaan. |
| 7 | Apa yang paling diprioritaskan dalam layanan digital? | Kemudahan penggunaan (*Usability*) menjadi salah satu prioritas agar sistem mudah dipahami oleh mahasiswa maupun petugas. |
| 8 | Fitur atau perbaikan apa yang paling dibutuhkan? | Peningkatan kestabilan server dan jaringan serta penyederhanaan proses pencarian katalog, peminjaman, dan perpanjangan buku. |

**Kesimpulan R1**

Hasil wawancara menunjukkan bahwa kestabilan infrastruktur dan kemudahan penggunaan menjadi kebutuhan penting dalam pelayanan perpustakaan. Gangguan server dan jaringan dapat menghambat proses pelayanan, sedangkan sistem yang sulit digunakan dapat memengaruhi kelancaran aktivitas mahasiswa maupun petugas.

Temuan ini mendukung penetapan atribut kualitas *Availability* (QA-01) dan *Usability* (QA-03).

---

### B.2.2 Responden R2

**Staf Perpustakaan Fakultas Ilmu Komputer UMI**

| Keterangan | Informasi |
|---|---|
| Kode responden | R2 |
| Peran | Staf perpustakaan fakultas |
| Tanggal | 30 Oktober 2026 |
| Lokasi | Perpustakaan Fakultas Ilmu Komputer UMI |
| Metode | Wawancara langsung |
| Dokumentasi | [Lihat PDF Wawancara R2](Wawancara%20R2%20FIKOM.pdf) |

**Tabel B.3 Hasil Wawancara Responden R2**

| No. | Pertanyaan | Ringkasan Jawaban |
|---|---|---|
| 1 | Bagaimana proses pencarian katalog, peminjaman, dan perpanjangan buku yang berlaku saat ini? | Katalog perpustakaan fakultas belum lengkap karena pendataan koleksi masih berlangsung. Mahasiswa yang membutuhkan koleksi lebih luas diarahkan ke perpustakaan pusat. |
| 2 | Apakah pencarian katalog, peminjaman, dan perpanjangan buku sudah dapat dilakukan secara online? | Perpustakaan FIKOM belum menyediakan layanan daring tersendiri untuk pencarian katalog, peminjaman, dan perpanjangan buku. Mahasiswa diarahkan menggunakan layanan perpustakaan pusat. |
| 3 | Apakah perpustakaan menyediakan e-book atau jurnal digital? | Informasi koleksi digital dapat ditelusuri melalui OPAC. Terdapat buku daring dan skripsi yang dapat diakses secara online sesuai dengan ketersediaan dan ketentuan akses. |
| 4 | Apa kendala yang paling sering terjadi dalam pelayanan perpustakaan? | Terdapat perbedaan ketersediaan antara koleksi fisik dan digital. Akses koleksi digital juga terkadang mengalami gangguan jaringan atau server. |
| 5 | Apa saja keterbatasan fasilitas dan operasional perpustakaan? | Fasilitas pendukung masih terbatas. Koleksi buku fisik hanya dapat dibaca di lingkungan fakultas dan belum tersedia layanan peminjaman untuk dibawa pulang. Ketentuan denda keterlambatan juga belum diterapkan. |
| 6 | Siapa yang bertanggung jawab terhadap pengelolaan perpustakaan dan sistem digitalnya? | Pengelolaan melibatkan petugas perpustakaan fakultas serta koordinasi dengan pihak perpustakaan pusat untuk layanan yang berkaitan. |
| 7 | Apa yang paling diprioritaskan dalam layanan digital? | Ketersediaan layanan (*Availability*) menjadi prioritas agar proses pelayanan dapat berlangsung ketika dibutuhkan. |
| 8 | Fitur atau perbaikan apa yang paling dibutuhkan? | Diperlukan katalog yang lengkap, tertata, serta fitur pencarian yang mudah digunakan. Pemanfaatan kecerdasan buatan juga disebut sebagai salah satu kemungkinan pengembangan. |

**Kesimpulan R2**

Hasil wawancara menunjukkan adanya kebutuhan terhadap ketersediaan layanan, kelengkapan informasi katalog, dan kejelasan aturan penggunaan koleksi pada setiap unit perpustakaan.

Perbedaan layanan antara perpustakaan pusat dan perpustakaan fakultas perlu dipertimbangkan dalam perancangan arsitektur agar informasi yang ditampilkan sesuai dengan kondisi dan kebijakan masing-masing unit.

Temuan ini mendukung penetapan atribut kualitas *Availability* (QA-01), *Functional Correctness* (QA-02), dan *Usability* (QA-03).

---

### B.2.3 Responden R3

**Mahasiswa Pengguna Layanan Perpustakaan PUBA UMI**

| Keterangan | Informasi |
|---|---|
| Kode responden | R3 |
| Peran | Mahasiswa |
| Tanggal | 26 Oktober 2026 |
| Lokasi | Perpustakaan PUBA UMI |
| Metode | Wawancara langsung |
| Dokumentasi | [Lihat PDF Wawancara R3–R5](Hasil%20Wawancara%20Mahasiswa%20R3,R4,R5.pdf) |

**Tabel B.4 Hasil Wawancara Responden R3**

| No. | Pertanyaan | Ringkasan Jawaban |
|---|---|---|
| 1 | Bagaimana pengalaman menggunakan perpustakaan? | Perpustakaan cukup membantu mahasiswa dalam memperoleh buku dan referensi perkuliahan. Namun, mahasiswa terkadang mengalami kesulitan menemukan buku yang sesuai dengan kebutuhan atau topik yang sedang dicari. |
| 2 | Apa kendala yang dialami selama menggunakan layanan perpustakaan? | Informasi mengenai lokasi rak, posisi buku, dan status peminjaman belum cukup jelas. Responden pernah menemukan buku yang tercantum dalam sistem pencarian, tetapi buku tersebut ternyata tidak tersedia ketika hendak dipinjam sehingga pencarian harus dilanjutkan secara manual. |
| 3 | Fitur apa yang paling dibutuhkan? | Responden mengharapkan fitur pencarian daring yang menampilkan status ketersediaan buku, informasi peminjaman, serta nomor atau posisi rak secara lebih rinci agar mahasiswa tidak perlu mencari buku satu per satu. |

**Kesimpulan R3**

Hasil wawancara menunjukkan adanya ketidaksesuaian informasi katalog dengan kondisi ketersediaan buku serta kurangnya informasi mengenai lokasi rak.

Permasalahan tersebut menyebabkan mahasiswa membutuhkan waktu lebih lama dalam memperoleh buku yang diperlukan.

Temuan responden R3 menjadi bukti utama dalam penetapan masalah yang diangkat pada BAB I dan mendukung prioritas atribut kualitas *Functional Correctness* (QA-02) serta *Usability* (QA-03).

---

### B.2.4 Responden R4

**Mahasiswa Pengguna Layanan Perpustakaan PUBA UMI**

| Keterangan | Informasi |
|---|---|
| Kode responden | R4 |
| Peran | Mahasiswa |
| Tanggal | 26 Oktober 2026 |
| Lokasi | Perpustakaan PUBA UMI |
| Metode | Wawancara langsung |
| Dokumentasi | [Lihat PDF Wawancara R3–R5](Hasil%20Wawancara%20Mahasiswa%20R3,R4,R5.pdf) |

**Tabel B.5 Hasil Wawancara Responden R4**

| No. | Pertanyaan | Ringkasan Jawaban |
|---|---|---|
| 1 | Bagaimana pengalaman menggunakan perpustakaan? | Pengalaman menggunakan perpustakaan tergolong cukup baik karena tersedia beragam buku dan sumber informasi yang membantu kegiatan pembelajaran, pencarian referensi, serta penyelesaian tugas perkuliahan. |
| 2 | Apa kendala yang dialami selama menggunakan layanan perpustakaan? | Responden terkadang mengalami kesulitan mencari buku tertentu. Informasi ketersediaan koleksi belum selalu jelas sehingga mahasiswa sulit memastikan keberadaan buku sebelum mengunjungi perpustakaan. |
| 3 | Fitur apa yang paling dibutuhkan? | Responden mengusulkan fitur pencarian berdasarkan judul serta notifikasi atau pengingat menjelang batas waktu pengembalian buku agar mahasiswa dapat menghindari keterlambatan. |

**Kesimpulan R4**

Hasil wawancara menunjukkan bahwa mahasiswa membutuhkan informasi ketersediaan buku yang dapat diandalkan, proses pencarian yang sederhana, serta dukungan pengingat pengembalian buku.

Temuan ini mendukung penetapan atribut kualitas *Functional Correctness* (QA-02) dan *Usability* (QA-03). Fitur pengingat pengembalian menjadi usulan pengembangan tambahan.

---

### B.2.5 Responden R5

**Mahasiswa Pengguna Layanan Perpustakaan PUBA UMI**

| Keterangan | Informasi |
|---|---|
| Kode responden | R5 |
| Peran | Mahasiswa |
| Tanggal | 26 Oktober 2026 |
| Lokasi | Perpustakaan PUBA UMI |
| Metode | Wawancara langsung |
| Dokumentasi | [Lihat PDF Wawancara R3–R5](Hasil%20Wawancara%20Mahasiswa%20R3,R4,R5.pdf) |

**Tabel B.6 Hasil Wawancara Responden R5**

| No. | Pertanyaan | Ringkasan Jawaban |
|---|---|---|
| 1 | Bagaimana pengalaman menggunakan perpustakaan? | Perpustakaan dinilai cukup nyaman karena memiliki ruang baca yang luas dan kondusif untuk belajar, mengerjakan tugas, serta berdiskusi. Fasilitas loker dan penitipan barang juga membantu mahasiswa. |
| 2 | Apa kendala yang dialami selama menggunakan layanan perpustakaan? | Kendala berkaitan dengan akses masuk melalui gerbang otomatis menggunakan Kartu Tanda Mahasiswa (KTM). Ketika mahasiswa lupa membawa KTM atau kartu belum terdaftar, mahasiswa perlu mengisi formulir kunjungan melalui situs web sebagai prosedur alternatif. |
| 3 | Fitur apa yang paling dibutuhkan? | Responden masih mengalami kebingungan ketika menggunakan katalog digital. Responden mengharapkan fitur pencarian yang lebih sederhana serta dilengkapi informasi ketersediaan buku dan lokasi rak. |

**Kesimpulan R5**

Hasil wawancara menunjukkan perlunya peningkatan kemudahan penggunaan katalog digital dan penyajian informasi koleksi yang lebih jelas agar mahasiswa dapat menemukan buku tanpa harus memeriksa setiap rak secara manual.

Temuan ini mendukung penetapan atribut kualitas *Usability* (QA-03). Permasalahan akses gerbang otomatis menggunakan KTM dicatat sebagai temuan tambahan yang berada di luar ruang lingkup rancangan.

---

## B.3 Ringkasan Temuan dan Implikasi terhadap Arsitektur

Berdasarkan hasil wawancara terhadap lima responden, dilakukan analisis terhadap permasalahan dan kebutuhan pengguna yang dapat memengaruhi keputusan perancangan arsitektur perangkat lunak.

**Tabel B.7 Ringkasan Temuan dan Keterkaitan dengan Kebutuhan Arsitektur**

| Kode | Aspek yang Dikaji | Ringkasan Temuan | Implikasi terhadap Arsitektur | ID Driver |
|---|---|---|---|---|
| R1 | Kestabilan sistem dan kemudahan pelayanan | Gangguan server dan jaringan menghambat pelayanan. Sistem perlu lebih mudah digunakan. | Diperlukan mekanisme pemantauan, pemulihan gangguan, dan antarmuka yang sederhana. | QA-01, QA-03 |
| R2 | Ketersediaan layanan dan kelengkapan katalog | Pendataan koleksi belum lengkap, akses digital terkadang terganggu, dan aturan penggunaan koleksi berbeda antarunit. | Diperlukan pengelolaan informasi koleksi berdasarkan lokasi, jenis akses, dan ketersediaan layanan. | QA-01, QA-02, QA-03 |
| R3 | Ketepatan informasi koleksi | Informasi katalog belum selalu sesuai dengan ketersediaan buku yang sebenarnya. | Diperlukan mekanisme sinkronisasi status buku berdasarkan transaksi dan penyediaan informasi lokasi rak. | QA-02, QA-03 |
| R4 | Pencarian dan informasi peminjaman | Ketersediaan buku sulit dipastikan dan pengguna membutuhkan pencarian berdasarkan judul. | Diperlukan pencarian yang informatif serta pembaruan status koleksi. | QA-02, QA-03 |
| R5 | Kemudahan penggunaan katalog | Pengguna mengalami kebingungan dalam menggunakan katalog digital. | Diperlukan penyederhanaan antarmuka dan penyajian status serta lokasi buku secara jelas. | QA-03 |

*Sumber: Hasil analisis kelompok berdasarkan wawancara responden R1–R5 [3].*

Hasil analisis tersebut digunakan sebagai dasar dalam menentukan kebutuhan fungsional utama, skenario atribut kualitas, kendala, dan perhatian arsitektural pada perancangan sistem layanan perpustakaan UMI.

---

## B.4 Keterkaitan Hasil Wawancara dengan Atribut Kualitas

Hasil wawancara digunakan sebagai dasar dalam penentuan atribut kualitas yang memengaruhi perancangan arsitektur layanan perpustakaan. Pengelompokan atribut kualitas mengacu pada ISO/IEC 25010:2011 [4].

**Tabel B.8 Pemetaan Hasil Wawancara terhadap Atribut Kualitas**

| ID | Atribut Kualitas | Sumber Temuan | Kebutuhan yang Diidentifikasi |
|---|---|---|---|
| QA-01 | Availability | R1, R2 | Layanan katalog dan peminjaman dapat diakses ketika dibutuhkan serta mampu menangani gangguan layanan. |
| QA-02 | Functional Correctness | R2, R3, R4 | Informasi judul, status ketersediaan, lokasi, dan ketentuan akses koleksi sesuai dengan data acuan. |
| QA-03 | Usability | R1, R2, R3, R4, R5 | Pengguna dapat melakukan pencarian serta memahami informasi koleksi dengan mudah. |

Penetapan atribut kualitas merupakan hasil analisis kelompok terhadap kebutuhan yang disampaikan oleh responden.

Berdasarkan hasil analisis tersebut, *Functional Correctness* (QA-02) ditetapkan sebagai prioritas utama karena berhubungan langsung dengan masalah ketidaksesuaian informasi ketersediaan buku pada katalog digital.

Sementara itu, *Availability* (QA-01) dan *Usability* (QA-03) menjadi atribut kualitas pendukung dalam menjaga keberlangsungan pelayanan serta meningkatkan kemudahan penggunaan sistem.

Target pengukuran setiap atribut kualitas dikembangkan berdasarkan dokumen UTS [7] dan dijabarkan lebih lanjut dalam BAB II.

---

## B.5 Dokumentasi Sumber Wawancara

Dokumentasi wawancara yang digunakan sebagai bukti pendukung studi kasus dan dasar perancangan arsitektur perangkat lunak layanan perpustakaan Universitas Muslim Indonesia dapat diakses melalui tautan berikut.

**Tabel B.9 Daftar Dokumen Bukti Wawancara**

| No. | Dokumen | Responden | Tanggal | Berkas |
|---|---|---|---|---|
| 1 | Wawancara Staf Perpustakaan PUBA UMI | R1 | 26 Oktober 2026 | [Lihat PDF](HASIL%20WAWANCARA%20Apl%20R1.pdf) |
| 2 | Wawancara Staf Perpustakaan FIKOM UMI | R2 | 30 Oktober 2026 | [Lihat PDF](Wawancara%20R2%20FIKOM.pdf) |
| 3 | Wawancara Mahasiswa Pengguna Perpustakaan PUBA UMI | R3, R4, R5 | 26 Oktober 2026 | [Lihat PDF](Hasil%20Wawancara%20Mahasiswa%20R3,R4,R5.pdf) |

Dokumentasi wawancara tersebut memuat pertanyaan, jawaban, serta kesimpulan hasil wawancara yang digunakan dalam proses identifikasi kebutuhan dan penentuan prioritas atribut kualitas.

Identitas responden disamarkan menggunakan kode R1–R5 untuk menjaga kerahasiaan informasi pribadi.

---

## B.6 Kesimpulan Hasil Wawancara

Berdasarkan hasil wawancara dengan dua staf perpustakaan dan tiga mahasiswa, dapat disimpulkan bahwa layanan perpustakaan Universitas Muslim Indonesia telah memanfaatkan teknologi informasi dalam mendukung kegiatan pencarian katalog, peminjaman, perpanjangan buku, serta penyediaan koleksi digital.

Dalam pelaksanaannya, masih ditemukan beberapa kendala berupa gangguan server dan jaringan, keterbatasan informasi koleksi, ketidaksesuaian status ketersediaan buku, serta kesulitan dalam penggunaan katalog digital.

Permasalahan utama yang menjadi fokus perancangan adalah ketepatan informasi ketersediaan buku pada katalog digital. Permasalahan tersebut didukung oleh pengalaman mahasiswa yang menemukan buku pada sistem pencarian, tetapi tidak dapat memperoleh buku tersebut ketika hendak melakukan peminjaman.

Berdasarkan temuan tersebut, perancangan arsitektur perangkat lunak layanan perpustakaan UMI difokuskan pada tiga atribut kualitas utama, yaitu:

1. *Availability* (QA-01), untuk mendukung ketersediaan dan keberlangsungan layanan.
2. *Functional Correctness* (QA-02), untuk mendukung ketepatan dan konsistensi informasi koleksi.
3. *Usability* (QA-03), untuk meningkatkan kemudahan penggunaan sistem.

Hasil wawancara memberikan bukti kualitatif mengenai pengalaman dan kebutuhan pengguna. Frekuensi terjadinya gangguan serta penyebab teknis ketidaksesuaian informasi masih memerlukan pengukuran dan pemeriksaan lebih lanjut.

Seluruh temuan yang relevan digunakan sebagai dasar dalam penyusunan driver arsitektur dan pengambilan keputusan desain menggunakan metode Attribute-Driven Design (ADD) 3.0.

---

[BAB I – Pendahuluan](../laporan/01-pendahuluan.md) | [BAB II – Driver Arsitektur](../laporan/02-driver.md) | [Daftar Pustaka](../referensi/README.md) | [Beranda](../README.md)
