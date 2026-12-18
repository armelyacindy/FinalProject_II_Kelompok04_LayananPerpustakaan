# BAB III   Peta dan catatan iterasi

## 3.1 Peta iterasi ADD 3.0

Langkah 1 mengumpulkan masukan dari BAB I dan II. Tiga iterasi berikut menggunakan langkah 2 sampai 7 dari ADD 3.0 [1]. Iterasi pertama menetapkan batas sistem. Iterasi kedua memperinci penulisan transaksi. Iterasi ketiga membahas cara membaca hasil dan menangani gangguan. Setiap iterasi mewarisi keputusan sebelumnya.

**Tabel 3.1  Peta penyempurnaan arsitektur**

| Tahap | Tujuan | Driver | Elemen | Bahan dan keluaran |
| --- | --- | --- | --- | --- |
| I1 | Pisahkan tanggung jawab dan kebijakan. | UC-01–UC-09, CON-01, CON-02, CRN-02 | Seluruh sistem | Wawancara dan peta pengguna menghasilkan batas layanan, sketsa D03 dan ADR-001. |
| I2 | Pertahankan konsistensi status. | UC-02, UC-03, UC-07, QA-02, CRN-01 | Sirkulasi dan proyeksi baca | Kontrak I1 menghasilkan outbox, aturan versi, sketsa D04 dan ADR-002. |
| I3 | Pertahankan akses dan permudah pencarian. | UC-01, UC-08, QA-01, QA-03, CON-03 | Gateway, katalog dan antarmuka | Indeks I2 menghasilkan strategi pemulihan, sketsa D05 dan ADR-003. |

### Skenario yang menghubungkan ketiga iterasi

Seorang mahasiswa mencari sebuah buku yang memiliki satu eksemplar siap pinjam. Pada saat bersamaan, petugas menyelesaikan peminjaman eksemplar itu untuk mahasiswa lain. I1 menentukan siapa yang boleh mengubah status, I2 memastikan perubahan dapat diteruskan, dan I3 menjelaskan apa yang terlihat jika sistem pencarian mengalami keterlambatan.

### Kriteria peninjauan

Status “belum” berarti rancangan belum menangani kebutuhan. “Sebagian” berarti mekanisme telah ditentukan tetapi ada bukti atau keputusan terbuka. “Selesai pada desain” berarti tanggung jawab dan kontrak telah didefinisikan. Ketiga istilah ini hanya menilai rancangan. Status bukti kerja tiap anggota dicatat terpisah pada Lampiran C.

Catatan iterasi bertanggal 18 Desember 2026 menunjukkan tanggal penyusunan draf. Persetujuan dan tanggal peninjauan kelompok dicatat ketika benar-benar terjadi.

## 3.2 Iterasi 1   Struktur dan batas kewenangan

### Langkah 2 dan 3   Tujuan dan elemen

Draf 18 Desember 2026. Mulai dari seluruh layanan perpustakaan. Penelusuran katalog tidak boleh memberikan hak untuk mengubah pinjaman. Aturan PUBA dan FIKOM perlu dibedakan sejak awal.

### Langkah 4   Alternatif per driver

**Tabel 3.2  Perbandingan konsep iterasi pertama**

| Driver | Pilihan A | Pilihan B | Keputusan |
| --- | --- | --- | --- |
| UC-01–UC-03 | Aplikasi tunggal lebih murah, tetapi rilis dan gangguan terikat. | Layanan terpisah mengisolasi fungsi, dengan biaya operasi tambahan. | B untuk memisahkan proses baca dan tulis. |
| CON-01, CON-02, UC-04, UC-09 | Satu aturan global sederhana namun salah untuk FIKOM. | Strategi per unit mudah diuji, tetapi perlu pengelolaan konfigurasi. | B agar batas unit dapat ditegakkan. |
| UC-05, UC-06, CRN-02 | Integrasi langsung ringkas tetapi terikat format mitra. | Adaptor dan pemeriksaan peran menambah kontrak, mengurangi keterikatan. | B dengan validasi sebelum akses. |
| UC-07, UC-08 | Akses basis data langsung murah, audit lemah. | Operasi koreksi dan pemantauan terpisah membutuhkan API. | B agar akses dapat ditelusuri. |

### Langkah 5   Tanggung jawab dan kontrak

Gateway menerima permintaan dan memeriksa hak melalui Auth Service. Catalog Service menerima kueri dan menghasilkan daftar per eksemplar. Circulation Service menerima identitas teknis anggota serta buku dan menghasilkan bukti atau alasan penolakan. Digital Collection Service memeriksa izin akses.

### Langkah 6   Sketsa dan keputusan

![Gambar 3.1  Iterasi 1 • Batas layanan dan aliran permintaan](../diagram/svg/03-iterasi-1.svg)

**Gambar 3.1  Iterasi 1 • Batas layanan dan aliran permintaan** · UC-01, UC-02, QA-01  
[Sumber Draw.io](../diagram/sumber/03-iterasi-1.drawio) · [PNG HD](../diagram/png/03-iterasi-1.png) · Acuan: Iterasi ADD [1].

Titik masuk bersama mengarahkan pencarian dan transaksi ke layanan terpisah. Redundansi ditetapkan pada rancangan alokasi. Panah menunjukkan permintaan. Biru mewakili akses, hijau layanan, jingga penyimpanan.

### Langkah 7   Tinjauan

ADR-001 menetapkan layanan domain dan kontrol peran. Struktur dasar selesai pada desain. Integrasi mitra masih sebagian karena kontrak belum divalidasi. I2 menangani risiko penulisan status yang terpisah dari indeks.

## 3.2 Iterasi 2   Sinkronisasi status buku

### Langkah 2 dan 3   Tujuan dan elemen

Draf 18 Desember 2026. Sesudah I1, penulisan dan pembacaan terpisah. Perincian berfokus pada jarak waktu antara commit di loket dan tampilnya status baru di katalog.

### Langkah 4   Alternatif per driver

**Tabel 3.3  Perbandingan konsep iterasi kedua**

| Driver | Pilihan A | Pilihan B | Keputusan |
| --- | --- | --- | --- |
| UC-02, UC-03, QA-02 | Panggilan langsung lebih sederhana tetapi pembaruan dapat gagal seusai commit. | Outbox dan broker memungkinkan kirim ulang dengan biaya worker dan jeda. | B agar gangguan baca tidak membatalkan transaksi. |
| CRN-01 | Terapkan setiap pesan. Murah tetapi pesan lama dapat menimpa versi baru. | Periksa ID dan versi. Membutuhkan penyimpanan versi dan operasi bersyarat. | B untuk menangani duplikasi. |
| UC-07 | Menunggu transaksi berikutnya menghemat kerja, lokasi dapat tetap salah. | Koreksi terotorisasi mengirim perubahan versi. Ada tambahan kerja staf. | B untuk perubahan rak di luar pinjaman. |

### Langkah 5   Tanggung jawab dan kontrak

Circulation Service mengunci anggota dan eksemplar saat validasi, lalu menyimpan pinjaman serta outbox dalam satu transaksi. Pola ini mempertahankan pesan yang perlu diterbitkan [5]. Relay menerbitkan StatusBukuBerubah berisi ID peristiwa, ID eksemplar, versi, status dan kode rak. Index Updater menerima hanya versi lebih baru. Notifikasi menggunakan antrean terpisah.

### Langkah 6   Sketsa dan keputusan

![Gambar 3.2  Iterasi 2 • Perubahan status melalui outbox](../diagram/svg/04-iterasi-2.svg)

**Gambar 3.2  Iterasi 2 • Perubahan status melalui outbox** · UC-02, UC-03, QA-02  
[Sumber Draw.io](../diagram/sumber/04-iterasi-2.drawio) · [PNG HD](../diagram/png/04-iterasi-2.png) · Acuan: Iterasi ADD [1].

Transaksi dan pesan ditulis bersama. Relay mengirim pesan setelah commit. Pembaruan indeks berlangsung terpisah dari konfirmasi di loket. Panah menunjukkan urutan data. Kotak jingga menyimpan data, ungu membawa pesan.

### Langkah 7   Tinjauan

ADR-002 menambah risiko antrean menumpuk. Lima uji model lokal memeriksa sebagian mekanisme. Jeda dan akurasi lapangan belum terukur. I3 harus memberi respons yang jelas jika proyeksi baca tertinggal.

## 3.2 Iterasi 3   Akses dan kemudahan pencarian

### Langkah 2 dan 3   Tujuan dan elemen

Draf 18 Desember 2026. Indeks dari I2 memungkinkan pencarian cepat, tetapi hasil bisa terlambat. I3 menyempurnakan gateway, instans katalog, sirkulasi dan cara membaca status melalui Katalog Web.

### Langkah 4   Alternatif per driver

**Tabel 3.4  Perbandingan konsep iterasi ketiga**

| Driver | Pilihan A | Pilihan B | Keputusan |
| --- | --- | --- | --- |
| QA-01, CON-03, UC-08 | Satu instans murah. Pemulihan menunggu proses hidup kembali. | Dua instans dan pemeriksaan kesehatan mengurangi dampak kegagalan, menambah biaya. | B jika dua host tersedia. |
| QA-03, UC-01 | Hasil rinci dalam satu layar memuat banyak data dan membingungkan. | Ringkasan judul, status dan rak dengan filter membutuhkan indeks dan desain UI. | B sesuai kebutuhan R3 dan R5. |
| QA-02 saat tertunda | Tampilkan hasil terakhir tanpa penanda. Mudah namun menyesatkan. | Tandai status perlu konfirmasi ketika data tertinggal. Butuh pemantauan jeda. | B untuk menghindari kepastian palsu. |

### Langkah 5   Tanggung jawab dan kontrak

Gateway memeriksa instans setiap lima detik. Permintaan baca dapat dialihkan ke instans sehat. Untuk transaksi dengan balasan hilang, panel memeriksa ID permintaan sebelum mencoba kembali. Katalog menyertakan waktu pembaruan terakhir dan penanda gangguan saat antrean tertinggal melewati ambang.

### Langkah 6   Sketsa dan keputusan

![Gambar 3.3  Iterasi 3 • Pencarian dan penanganan gangguan](../diagram/svg/05-iterasi-3.svg)

**Gambar 3.3  Iterasi 3 • Pencarian dan penanganan gangguan** · UC-01, QA-01, QA-03  
[Sumber Draw.io](../diagram/sumber/05-iterasi-3.drawio) · [PNG HD](../diagram/png/05-iterasi-3.png) · Acuan: Iterasi ADD [1].

Katalog menyediakan filter. Gateway memilih instans yang sehat. Jika indeks lambat, pengguna mendapat pesan yang jelas dan dapat mencoba lagi. Garis utuh menunjukkan permintaan, garis putus-putus menunjukkan pemeriksaan kesehatan.

### Langkah 7   Tinjauan

ADR-003 mendukung pemulihan dan pencarian. QA-01 dan QA-03 tetap sebagian sampai tersedia sampel tujuh hari dan data pengguna. Uji kegagalan harus meliputi jaringan bersama, bukan hanya satu proses aplikasi.

## 3.3 Tinjauan lintas iterasi

Setiap perubahan memperinci bagian rancangan yang sama. Kebutuhan yang mendasari struktur awal dapat terselesaikan pada tingkat kontrak, tetapi tetap membutuhkan bukti saat diterapkan. Tabel ini mencatat perubahan status setelah langkah 7.

**Tabel 3.5  Perubahan status penanganan driver**

| Driver | I1 | I2 | I3 | Bukti desain dan tindakan berikutnya |
| --- | --- | --- | --- | --- |
| UC-01–UC-03 | Sebagian | Sebagian | Selesai¹ | D08, D12 dan D13 menetapkan alur. Uji integrasi perlu mencakup transaksi bersamaan. |
| QA-02 | Belum | Sebagian | Sebagian | D04 dan uji model. Verifikasi 100 eksemplar dan waktu tampil. |
| QA-01 | Belum | Belum | Sebagian | D05 dan D15. Rekam ketersediaan tiap jalur selama tujuh hari. |
| QA-03 | Belum | Belum | Sebagian | D02 dan D20. Lakukan uji pencarian terhadap sepuluh peserta. |
| CON-01, CON-02 | Selesai¹ | Selesai¹ | Selesai¹ | D18 memisahkan kebijakan unit. Konfirmasi perubahan kebijakan dengan petugas. |
| CON-03 | Belum | Sebagian | Sebagian | D15. Anggaran dan jaringan bersama perlu diperiksa. |
| CRN-01 | Belum | Sebagian | Sebagian | D04 dan D17. Uji antrean gagal dan pemulihan. |
| CRN-02 | Sebagian | Sebagian | Sebagian | D10 dan D19. Konfirmasi hak akses dengan mitra. |
| UC-04–UC-09 | Sebagian | Sebagian | Sebagian | D08 mencatat fungsi. Alur pendukung memerlukan kontrak mitra yang nyata. |

¹ Selesai pada lingkup perancangan. Evaluasi kualitas menggunakan ukuran BAB II secara terpisah.

### Keputusan yang masih dapat berubah

Apabila dua host tidak tersedia, tim perlu menilai kembali penempatan instans dan dampaknya terhadap QA-01. Bila akses SIAKAD belum tersedia, validasi memakai data uji yang terisolasi. Perubahan arsitektur yang mengganti keputusan terdahulu memerlukan ADR baru dan tautan ke keputusan yang diganti.

---

[Indeks laporan](README.md) · [Diagram](../diagram/README.md) · [Referensi](../referensi/README.md) · [Beranda](../README.md)
