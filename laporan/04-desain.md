# BAB IV   Desain arsitektur dan views

## 4.1 Ikhtisar struktur dan views

Arsitektur berbasis layanan membagi sistem ke dalam katalog, sirkulasi, autentikasi, notifikasi dan akses digital. Dalam setiap layanan, antarmuka dipisahkan dari aturan domain dan implementasi penyimpanan. Proses loket bergantung pada data transaksi, sedangkan pencarian mengutamakan indeks baca.

## 4.1.1 Diagram konteks

![Gambar 4.1  Batas sistem dan lingkungan layanan](../diagram/svg/06-konteks.svg)

**Gambar 4.1  Batas sistem dan lingkungan layanan** · UC-01–UC-09  
[Sumber Draw.io](../diagram/sumber/06-konteks.drawio) · [PNG HD](../diagram/png/06-konteks.png) · Acuan: UTS 4.1 dan 4.2, adaptasi I1–I3.

PUBA mencatat sirkulasi. FIKOM mengusulkan koreksi metadata. Validasi anggota dan akses koleksi eksternal merupakan integrasi usulan. Kotak tengah adalah batas sistem. Panah menunjukkan pertukaran data dengan aktor dan sistem luar.

### Batas integrasi

Staf PUBA dapat mengesahkan transaksi fisik. Petugas fakultas hanya mengusulkan koreksi untuk koleksi yang menjadi tanggung jawab unitnya. Tim TI menerima sinyal kesehatan layanan. Laporan pengelola menampilkan agregat, tanpa riwayat pinjaman per orang.

Integrasi SIAKAD, katalog luar dan penyedia konten memerlukan persetujuan akses. Metadata dari luar membantu identifikasi judul. Status sebuah eksemplar lokal tetap berasal dari layanan sirkulasi. Pengguna yang melihat metadata buku digital belum tentu memiliki hak untuk membuka isi buku tersebut.

## 4.1.2 Gambar arsitektur perangkat lunak

![Gambar 4.2  Arsitektur layanan perpustakaan](../diagram/svg/07-arsitektur.svg)

**Gambar 4.2  Arsitektur layanan perpustakaan** · UC-01–UC-09, QA-01–QA-03  
[Sumber Draw.io](../diagram/sumber/07-arsitektur.drawio) · [PNG HD](../diagram/png/07-arsitektur.png) · Acuan: UTS 4.1 dan 4.2, adaptasi I1–I3.

API Gateway mengarahkan akses ke layanan domain. PostgreSQL menjadi acuan sirkulasi. Relay dan Index Updater meneruskan perubahan ke indeks katalog. Garis utuh menunjukkan panggilan atau akses data. Garis putus-putus menunjukkan arus pesan. Integrasi eksternal dirinci di diagram konteks.

## 4.1.3 Pemetaan 4+1 views

**Tabel 4.1  Pandangan arsitektur dan diagram terkait**

| View | Diagram | Pertanyaan yang dijawab |
| --- | --- | --- |
| Logical | D09, D18–D20 | Bagaimana judul, eksemplar, aturan, dan pinjaman berhubungan untuk QA-02? |
| Development | D10, D11 | Kontrak apa yang memisahkan klien, layanan dan infrastruktur untuk CRN-02? |
| Process | D12–D14 | Apa yang terjadi jika dua orang memilih buku yang sama atau sebuah pesan tertunda? |
| Physical | D15 | Di node mana layanan ditempatkan untuk mengurangi dampak gangguan QA-01? |
| +1 Scenario | D08 | Siapa yang dapat mencari, meminjam, memperpanjang atau mengoreksi informasi? |

D06 dan D07 memberi konteks lintas pandangan. Modul di D11 membentuk artefak layanan pada D15. Konektor antarkomponen di D10 membedakan permintaan saat itu juga dari pengolahan pesan yang dapat tertunda.

## 4.1.4 Use case diagram

Diagram UML menggunakan notasi UML 2.5.1 [6]. Pengguna meliputi mahasiswa dan dosen. Katalog luar dan mitra digital adalah sistem pendukung, sedangkan SIAKAD mewakili sumber status anggota yang diusulkan.

![Gambar 4.3  Use case layanan perpustakaan](../diagram/svg/08-use-case.svg)

**Gambar 4.3  Use case layanan perpustakaan** · UC-01–UC-09  
[Sumber Draw.io](../diagram/sumber/08-use-case.drawio) · [PNG HD](../diagram/png/08-use-case.png) · Acuan: Rancangan I1–I3, UML [6].

UC-02 selalu menjalankan UC-06. Petugas mencatat pinjaman fisik, sedangkan pengguna mengajukan perpanjangan melalui antarmuka layanan. Asosiasi aktor memakai garis utuh. Relasi «include» menuju fungsi wajib. Semua pihak eksternal memakai simbol aktor.

### Alur utama UC-02

Petugas memindai identitas dan buku. Sistem memvalidasi anggota, unit, kuota dan eksemplar. Jika seluruh syarat terpenuhi, sistem mencatat pinjaman dan memberikan bukti. Status baru diterbitkan setelah commit. Bila syarat tidak terpenuhi, sistem memberi alasan yang dapat ditindaklanjuti dan mempertahankan data sebelumnya.

## 4.1.5 Class diagram

![Gambar 4.4  Kelas domain dan transaksi](../diagram/svg/09-kelas.svg)

**Gambar 4.4  Kelas domain dan transaksi** · UC-01–UC-04, UC-07, QA-02  
[Sumber Draw.io](../diagram/sumber/09-kelas.drawio) · [PNG HD](../diagram/png/09-kelas.png) · Acuan: Rancangan I1–I3, UML [6].

Judul memiliki banyak eksemplar. Satu eksemplar dapat memiliki banyak riwayat pinjaman, dengan paling banyak satu pinjaman aktif. Outbox menyimpan peristiwa berurutan. Garis utuh menunjukkan asosiasi dengan kardinalitas. Panah putus-putus adalah dependensi. Tanda + publik dan − privat.

### Batas integritas

Buku mewakili judul bibliografis. Eksemplar menyimpan identitas fisik yang membedakan dua salinan judul yang sama. Relasi ke Peminjaman menyimpan riwayat. Pada satu waktu, hanya satu pinjaman aktif yang diizinkan untuk setiap eksemplar.

Pemeriksaan kuota menggunakan catatan aktif milik anggota yang terkunci selama transaksi. Jika dua petugas mencoba meminjamkan eksemplar yang sama, permintaan kedua harus membaca ulang status setelah transaksi pertama selesai. Batas unik untuk pinjaman aktif menjadi lapisan perlindungan tambahan.

Versi bertambah pada setiap perubahan status atau rak. PeristiwaOutbox merekam identitas perubahan sebelum dikirim. Pembaruan indeks dengan versi lebih lama diabaikan agar urutan kedatangan pesan tidak mengembalikan status lama.

## 4.1.6 Component diagram

![Gambar 4.5  Komponen dan kontrak layanan](../diagram/svg/10-komponen.svg)

**Gambar 4.5  Komponen dan kontrak layanan** · UC-01–UC-09, QA-01, QA-02  
[Sumber Draw.io](../diagram/sumber/10-komponen.drawio) · [PNG HD](../diagram/png/10-komponen.png) · Acuan: Rancangan I1–I3, UML [6].

Klien memakai antarmuka HTTP di gateway. Jalur pencarian menggunakan indeks. Pencatatan sirkulasi dan publikasi peristiwa dipisahkan oleh outbox. Dependensi putus-putus menuju pemasok kontrak. Komponen konsumen membaca pesan dari broker.

## 4.1.7 Package diagram

![Gambar 4.6  Struktur paket dan aturan dependensi](../diagram/svg/11-paket.svg)

**Gambar 4.6  Struktur paket dan aturan dependensi** · CRN-01, CRN-02, QA-02  
[Sumber Draw.io](../diagram/sumber/11-paket.drawio) · [PNG HD](../diagram/png/11-paket.png) · Acuan: Rancangan I1–I3, UML [6].

Antarmuka repositori dan validasi berada di inti. Implementasi infrastruktur dapat diganti tanpa mengubah aturan peminjaman. Panah dari pemakai menuju paket yang dipakai. Paket mewakili struktur kode.

## 4.1.8 Sequence diagram

![Gambar 4.7  Sekuens peminjaman dan sinkronisasi](../diagram/svg/12-sekuens.svg)

**Gambar 4.7  Sekuens peminjaman dan sinkronisasi** · UC-02, UC-06, QA-02  
[Sumber Draw.io](../diagram/sumber/12-sekuens.drawio) · [PNG HD](../diagram/png/12-sekuens.png) · Acuan: Rancangan I1–I3, UML [6].

Prasyaratnya petugas memiliki sesi sah dan memindai satu eksemplar. Sirkulasi memvalidasi anggota, mengunci data dan memeriksa status. Bukti terbit hanya setelah commit. Waktu bergerak ke bawah. Panah isi berarti panggilan, garis putus-putus balasan, panah terbuka pengiriman asinkron. Kotak alt memisahkan hasil.

Jika validasi eksternal gagal, transaksi tidak disahkan. Jika commit gagal, perubahan dan outbox dibatalkan. Bila konfirmasi hilang setelah commit, panel menelusuri ID permintaan sebelum mencoba ulang. Relay dan broker diringkas menjadi satu lifeline untuk keterbacaan.

## 4.1.9 Activity diagram

![Gambar 4.8  Aktivitas peminjaman di loket](../diagram/svg/13-aktivitas.svg)

**Gambar 4.8  Aktivitas peminjaman di loket** · UC-02, UC-06, QA-02  
[Sumber Draw.io](../diagram/sumber/13-aktivitas.drawio) · [PNG HD](../diagram/png/13-aktivitas.png) · Acuan: Rancangan I1–I3, UML [6].

Staf menerima hasil setelah transaksi selesai. Jalur pemutakhiran berjalan sendiri. Kegagalan commit tidak menghasilkan bukti pinjam. Lajur membedakan tanggung jawab. Simpul hitam memulai alur, berlian menunjukkan pilihan, garis tebal menunjukkan fork dan join.

### Penanganan kegagalan

Setelah commit, jalur bukti di loket dapat diselesaikan lebih dahulu. Simpul penggabungan menandai selesainya seluruh alur pada kondisi normal. Petugas tidak harus menunggu indeks sebelum menyerahkan bukti. Jika broker gagal, relay mencoba kembali dan usia pesan dipantau. Jalur kegagalan ini dievaluasi dalam BAB V.

## 4.1.10 State machine diagram

![Gambar 4.9  Siklus hidup satu eksemplar](../diagram/svg/14-status.svg)

**Gambar 4.9  Siklus hidup satu eksemplar** · UC-02, UC-03, UC-04, UC-07  
[Sumber Draw.io](../diagram/sumber/14-status.drawio) · [PNG HD](../diagram/png/14-status.png) · Acuan: Rancangan I1–I3, UML [6].

Transaksi mengubah status eksemplar. Perpanjangan mengubah tenggat, sedangkan koreksi lokasi mengubah rak. Keduanya mempertahankan status pinjam. Label transisi dibaca sebagai pemicu [syarat] / efek. Status dihentikan hanya ketika eksemplar dikeluarkan dari koleksi.

**Tabel 4.2  Makna transisi pada satu eksemplar**

| Peristiwa | Syarat | Akibat yang diamati |
| --- | --- | --- |
| pinjam | Anggota sah, kuota tersedia, koleksi boleh dibawa pulang. | Pinjaman dibuat, status menjadi Dipinjam dan versi bertambah. |
| kembali | Ada pinjaman aktif untuk eksemplar yang dipindai. | Pinjaman ditutup. Status menjadi Tersedia setelah penerimaan dikonfirmasi petugas. |
| perpanjang | Belum diperpanjang dan aturan unit mengizinkan. | Tenggat disesuaikan tanpa membuat pinjaman kedua. |
| koreksi | Petugas memiliki hak pada unit terkait. | Lokasi baru dicatat dan perubahan dikirim ke katalog. |
| tarik | Buku tidak sedang dipinjam dan pengelola menyetujui. | Eksemplar keluar dari katalog aktif. Riwayat tetap dapat diaudit. |

Larangan peminjaman pulang di FIKOM merupakan kebijakan unit, bukan status pinjaman. Karena itu sebuah buku dapat tersedia untuk dibaca di tempat tanpa dapat diproses sebagai pinjaman pulang.

## 4.1.11 Deployment diagram

![Gambar 4.10  Alokasi layanan pada infrastruktur usulan](../diagram/svg/15-deployment.svg)

**Gambar 4.10  Alokasi layanan pada infrastruktur usulan** · QA-01, QA-02, CON-03  
[Sumber Draw.io](../diagram/sumber/15-deployment.drawio) · [PNG HD](../diagram/png/15-deployment.png) · Acuan: Rancangan I1–I3, UML [6].

Dua host berbeda masing-masing menjalankan replika Gateway, Catalog dan Circulation. Data dan worker dialokasikan terpisah. Broker tunggal tetap berisiko. Kotak bersarang menunjukkan artefak pada lingkungan eksekusi. Garis utuh menghubungkan node. LB adalah penyeimbang beban.

### Asumsi kapasitas dan kegagalan

Dua host aplikasi ditempatkan pada mesin yang berbeda. Akses ke node data memakai koneksi terenkripsi. Replika PostgreSQL perlu ditempatkan pada domain kegagalan lain dan memerlukan prosedur promosi yang diuji. D15 merangkum pasangan basis data sebagai satu kelompok infrastruktur.

Penyeimbang beban dan broker tunggal masih menjadi titik risiko. Kegagalan host A juga memengaruhi autentikasi dan relay. Pengalihan instans katalog tidak menjamin semua transaksi tetap dapat diproses. Layanan penyedia digital berada di luar infrastruktur inti dan dibahas pada 4.3.

## 4.2 Gaya arsitektur dan pola desain terpilih

### Gaya berbasis layanan

![Gambar 4.11  Gaya arsitektur berbasis layanan](../diagram/svg/16-gaya-layanan.svg)

**Gambar 4.11  Gaya arsitektur berbasis layanan** · QA-01, QA-02, CRN-02  
[Sumber Draw.io](../diagram/sumber/16-gaya-layanan.drawio) · [PNG HD](../diagram/png/16-gaya-layanan.png) · Acuan: UTS 3.2, [2] dan [5].

Masing-masing layanan memiliki kontrak dan tanggung jawab sendiri. Hanya sirkulasi berhak menulis transaksi. Modul katalog membaca proyeksi yang dapat dibangun ulang. Garis luar membatasi platform. Panah menunjukkan ketergantungan logis pada layanan atau data.

### Pola arsitektur

![Gambar 4.12  Pola Layered dan Publish–Subscribe](../diagram/svg/17-pola-arsitektur.svg)

**Gambar 4.12  Pola Layered dan Publish–Subscribe** · QA-02, QA-03, CRN-01  
[Sumber Draw.io](../diagram/sumber/17-pola-arsitektur.drawio) · [PNG HD](../diagram/png/17-pola-arsitektur.png) · Acuan: UTS 3.2, [2] dan [5].

Lapisan presentasi memanggil kontrak aplikasi. Setelah commit, relay mengirim event ke dua antrean berbeda. Hanya Index Updater mengubah indeks. Panah penuh menandai dependensi panggilan dan panah putus-putus aliran event. Panel kanan memperinci integrasi.

Gaya menentukan batas layanan domain. Pola Layered membatasi ketergantungan antarlapisan. Publish–Subscribe menghindarkan proses loket dari keharusan menunggu seluruh pelanggan pesan. Konsekuensinya, tim harus mengelola selisih waktu pembaruan dan penanganan duplikasi [2], [5].

### Pola desain 1   Strategy

![Gambar 4.13  Strategy untuk aturan peminjaman](../diagram/svg/18-strategy.svg)

**Gambar 4.13  Strategy untuk aturan peminjaman** · UC-02, CON-01, CON-02  
[Sumber Draw.io](../diagram/sumber/18-strategy.drawio) · [PNG HD](../diagram/png/18-strategy.png) · Acuan: Rancangan pola [7], notasi [6].

LayananSirkulasi menggunakan kebijakan sesuai unit asal. PUBA memeriksa kuota dan keaktifan. Untuk FIKOM, buku fisik dibaca di tempat. Panah segitiga kosong dengan garis putus-putus berarti realisasi antarmuka. Asosiasi bernama menunjukkan strategi yang dipakai.

Pemilihan kebijakan terjadi berdasarkan unit koleksi. Strategi baru dapat ditambahkan tanpa mengubah operasi pinjam. Pengujian konfigurasi setiap unit tetap dibutuhkan [7].

### Pola desain 2   Adapter

![Gambar 4.14  Adapter untuk verifikasi anggota](../diagram/svg/19-adapter.svg)

**Gambar 4.14  Adapter untuk verifikasi anggota** · UC-06, CON-03, CRN-02  
[Sumber Draw.io](../diagram/sumber/19-adapter.drawio) · [PNG HD](../diagram/png/19-adapter.png) · Acuan: Rancangan pola [7], notasi [6].

Adapter menyamakan format balasan SIAKAD dengan kontrak lokal. Saat sumber tidak tersedia, status tidak diketahui menghalangi transaksi baru. Panah segitiga putus-putus mewujudkan kontrak. Panah terbuka putus-putus menunjukkan penggunaan.

Jika mitra mengubah format data, penyesuaian dibatasi pada adaptor. Kesalahan pemetaan dapat menolak anggota sah sehingga perlu pengujian kontrak [7].

### Pola desain 3   Facade

![Gambar 4.15  Facade untuk pencarian katalog](../diagram/svg/20-facade.svg)

**Gambar 4.15  Facade untuk pencarian katalog** · UC-01, QA-03  
[Sumber Draw.io](../diagram/sumber/20-facade.drawio) · [PNG HD](../diagram/png/20-facade.png) · Acuan: Rancangan pola [7], notasi [6].

Katalog Web memanggil satu operasi pencarian pada Catalog Service melalui gateway. Facade memeriksa filter dan merangkum judul, status, serta lokasi dari satu indeks. Panah putus-putus mengarah ke kelas yang dipakai. Gateway disederhanakan pada pandangan kelas ini.

KatalogFacade menyederhanakan kontrak pencarian [7]. Permintaan yang diterima memuat kata kunci dan filter. Hasil memuat judul serta daftar eksemplar dengan status dan lokasi rak. Facade tidak berwenang mengubah transaksi.

**Tabel 4.3  Pilihan desain dan konsekuensinya**

| Tingkat | Pilihan dan elemen | Driver | Konsekuensi |
| --- | --- | --- | --- |
| Gaya | Service-Based Architecture | QA-01 | Isolasi layanan membutuhkan operasi lintas proses. |
| Pola arsitektur | Layered dan Publish–Subscribe | QA-02, CRN-01 | Pesan dapat terlambat. Perlu versi, log dan pemantauan. |
| Pola desain 1 | Strategy pada sirkulasi | CON-01, CON-02 | Variasi aturan lebih jelas. Pemilihan unit harus benar. |
| Pola desain 2 | Adapter pada Auth Service | UC-06 | Klien terlindungi dari perubahan format mitra. Kontrak perlu diuji. |
| Pola desain 3 | Facade pada katalog | QA-03 | Klien lebih sederhana. Logika pencarian tidak boleh berkembang menjadi pusat semua aturan. |

## 4.3 Rancangan berbasis komponen dan cloud

Penempatan yang diusulkan memakai infrastruktur privat kampus untuk layanan inti dan akses ke penyedia konten eksternal sesuai perjanjian. Model IaaS memberi kendali atas mesin virtual. Tim TI tetap bertanggung jawab terhadap pemeliharaan layanan. Ketersediaan infrastruktur kampus belum dikonfirmasi.

**Tabel 4.4  Penyedia dan pemakai kontrak**

| Komponen | Disediakan | Dibutuhkan | Node dan model |
| --- | --- | --- | --- |
| Katalog Web dan Panel | Pencarian, transaksi | API Gateway melalui HTTPS | Peramban pengguna |
| API Gateway | API, rute dan cek kesehatan | Auth, ICari, ISirkulasi, IDigital | A dan B · IaaS |
| Auth Service | Validasi sesi dan anggota | AdapterSiakad, mitra yang disetujui | A · IaaS |
| Catalog Service | ICari dan KatalogFacade | IIndeks.baca | A dan B · IaaS |
| Circulation Service | ISirkulasi, aturan dan koreksi | ISimpan, data anggota sah | A dan B · IaaS |
| Repo dan relay | ISimpan, IOutbox, penerbit pesan | PostgreSQL dan RabbitMQ | Data dan A · IaaS |
| RabbitMQ | Exchange dan dua antrean | Penyimpanan persisten dan pemantauan | Bus · IaaS |
| Index Updater | Pembaruan versi | Antrean indeks, IIndeks.tulis | B · IaaS |
| Notification Service | Pengingat dan konfirmasi | Antrean notifikasi, verifikasi tenggat | B · IaaS |
| Indeks katalog | IIndeks.baca dan IIndeks.tulis | Elasticsearch dan versi eksemplar | Pencarian · IaaS |
| Digital Collection Service | IDigital, tautan berizin | Mitra digital, penyimpanan objek dan CDN bila diizinkan | A · IaaS dan layanan mitra |

### Biaya, keamanan dan operasi

Dua host serta penyimpanan terpisah menambah biaya komputasi, cadangan dan pemantauan. Anggaran belum tersedia sehingga penilaian biaya bersifat kualitatif. Layanan terkelola dapat mengurangi pekerjaan pemeliharaan dengan konsekuensi ketergantungan penyedia dan biaya transfer data.

Batasi akses per peran dan unit, gunakan akun layanan terpisah, pisahkan data pembaca dari indeks publik, dan uji pemulihan cadangan. Tim memantau kegagalan akses, usia antrean dan jeda indeks. Lisensi penyedia menentukan konten yang boleh disimpan.

---

[Indeks laporan](README.md) · [Diagram](../diagram/README.md) · [Referensi](../referensi/README.md) · [Beranda](../README.md)
