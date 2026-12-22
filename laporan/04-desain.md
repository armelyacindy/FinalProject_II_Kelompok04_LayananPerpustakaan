# BAB IV · Desain arsitektur dan views
**Penanggung Jawab:** Andi Tsabitha Hulwah

## 4.1 Ikhtisar struktur dan views

Arsitektur akhir melanjutkan diagram U5 pada UTS: layanan berbasis service-based dan berlapis. Tiga antarmuka (Katalog Web, Panel Sirkulasi, Pembaca Koleksi Digital) mengakses API Gateway, yang meneruskan permintaan ke Catalog Service, Circulation Service, Auth Service, dan Digital Collection Service. PostgreSQL (primer dan replika) menjadi sumber kebenaran data transaksi. Perubahan status buku dikirim melalui transactional outbox dan RabbitMQ ke Index Updater dan Notification Service. SIAKAD dan penyedia koleksi digital diakses melalui Auth Service dan adapter. Views mengikuti model 4+1 dengan notasi UML 2.5.1.

### 4.1.1 Diagram konteks

[Draw.io](../diagram/sumber/06-konteks.drawio) · [SVG](../diagram/svg/06-konteks.svg) · [PNG](../diagram/png/06-konteks.png)

![Gambar 4.1 Diagram konteks Layanan Perpustakaan UMI](../diagram/png/06-konteks.png)

| Nomor gambar | Judul | ID driver | Legenda atau sumber | Uraian |
| --- | --- | --- | --- | --- |
| Gambar 4.1 | Diagram konteks Layanan Perpustakaan UMI | UC-01–06, CON-03 | Kotak gelap: sistem yang dirancang. Kotak putus-putus: sistem eksternal. Sumber: BAB I dan UTS. | Aktor eksternal: Mahasiswa/Dosen (cari, perpanjang, akses digital, pengingat), Staf PUBA (pinjam, kembali), Staf FIKOM (data koleksi fakultas), dan Pengelola/Tim TI (kebijakan, pemantauan). Sistem memverifikasi akun melalui SIAKAD dan mengambil konten dari penyedia koleksi digital. Masalah utama yang diatasi: ketidaksesuaian status buku pada katalog. |

### 4.1.2 Cetak biru arsitektur

[Draw.io](../diagram/sumber/07-arsitektur.drawio) · [SVG](../diagram/svg/07-arsitektur.svg) · [PNG](../diagram/png/07-arsitektur.png)

![Gambar 4.2 Blueprint arsitektur](../diagram/png/07-arsitektur.png)

| Nomor gambar | Judul | ID driver | Legenda atau sumber | Uraian |
| --- | --- | --- | --- | --- |
| Gambar 4.2 | Blueprint arsitektur | QA-01, QA-02, CRN-04 | Lapisan presentation, API Gateway, business logic, data, dan sistem eksternal. Sumber: U5 UTS. | Nama komponen sama dengan U5 UTS. Gateway melakukan health check tiap 5 detik. Circulation Service mempublikasikan event ke RabbitMQ; Index Updater dan Notification Service berlangganan. Catalog Service membaca Elasticsearch. Data berada di PostgreSQL primer dan replika serta Object Storage + CDN. |

### 4.1.3 Pemetaan 4+1 views

| View | Diagram atau nomor gambar | ID driver | Uraian |
| --- | --- | --- | --- |
| Logical | Class diagram (Gambar 4.4) | CON-01, CRN-01 | Entitas domain, status dan versi eksemplar. |
| Development | Component (Gambar 4.5), Package (Gambar 4.6) | CRN-04, CON-03 | Modularitas, antarmuka, dan adapter. |
| Process | Sequence (Gambar 4.7), Activity (Gambar 4.8), State (Gambar 4.9) | QA-02, UC-02, UC-03 | Alur peminjaman dan perubahan status. |
| Physical | Deployment (Gambar 4.10) | QA-01, CON-04 | Node, replikasi, dan penyimpanan. |
| +1 Scenario | Use case (Gambar 4.3) | UC-01–06 | Skenario penggunaan utama. |

### 4.1.4 Use case diagram

[Draw.io](../diagram/sumber/08-use-case.drawio) · [SVG](../diagram/svg/08-use-case.svg) · [PNG](../diagram/png/08-use-case.png)

![Gambar 4.3 Use case diagram](../diagram/png/08-use-case.png)

| Nomor gambar | Judul | ID driver | Legenda atau sumber | Uraian |
| --- | --- | --- | --- | --- |
| Gambar 4.3 | Use case diagram | UC-01–06 | «include» untuk autentikasi (SIAKAD) dan validasi aturan; «extend» untuk denda saat terlambat. Sumber: BAB II. | Menampilkan enam use case dan aktor eksternal (SIAKAD, penyedia koleksi digital). |

**Skenario utama**  
UC-02 Peminjaman: (1) Staf PUBA memindai kartu anggota dan barcode buku. (2) Sistem mengautentikasi petugas dan memeriksa ketersediaan eksemplar. (3) Sistem memeriksa batas 5 buku dan masa pinjam 7 hari. (4) Bila lolos, pinjaman dan event outbox disimpan dalam satu transaksi. (5) Event StatusBukuBerubah dikirim ke Index Updater dan Notification Service. (6) Katalog menampilkan status terbaru dalam waktu maksimal 5 detik. Alternatif: bila buku tidak tersedia atau aturan dilanggar, transaksi ditolak dengan alasan.

### 4.1.5 Class diagram

[Draw.io](../diagram/sumber/09-kelas.drawio) · [SVG](../diagram/svg/09-kelas.svg) · [PNG](../diagram/png/09-kelas.png)

![Gambar 4.4 Class diagram domain](../diagram/png/09-kelas.png)

| Nomor gambar | Judul | ID driver | Legenda atau sumber | Uraian |
| --- | --- | --- | --- | --- |
| Gambar 4.4 | Class diagram domain | CON-01, CRN-01 | Notasi UML 2.5.1; belah ketupat: komposisi; angka: multiplisitas. | Buku tersusun atas satu atau lebih Eksemplar. Status dan versi berada pada Eksemplar agar konsumen event dapat menolak pesan lama. Peminjaman menghubungkan Anggota dan Eksemplar; OutboxEvent menyimpan event yang belum terkirim. |

### 4.1.6 Component diagram

[Draw.io](../diagram/sumber/10-komponen.drawio) · [SVG](../diagram/svg/10-komponen.svg) · [PNG](../diagram/png/10-komponen.png)

![Gambar 4.5 Component diagram](../diagram/png/10-komponen.png)

| Nomor gambar | Judul | ID driver | Legenda atau sumber | Uraian |
| --- | --- | --- | --- | --- |
| Gambar 4.5 | Component diagram | CRN-04, CON-03, UC-05, UC-06 | Lingkaran: antarmuka yang disediakan (garis penuh). Panah putus-putus: antarmuka yang dibutuhkan. | Gateway menyediakan IAPI dan membutuhkan ISearch, ICirculation, IDigital, dan IAuth. Outbox Relay menerbitkan IEvent yang dikonsumsi Index Updater dan Notification Service. |

### 4.1.7 Package diagram

[Draw.io](../diagram/sumber/11-paket.drawio) · [SVG](../diagram/svg/11-packet.svg) · [PNG](../diagram/png/11-packet.png)

![Gambar 4.6 Package diagram](../diagram/png/11-packet.png)

| Nomor gambar | Judul | ID driver | Legenda atau sumber | Uraian |
| --- | --- | --- | --- | --- |
| Gambar 4.6 | Package diagram | CRN-04 | Folder: paket. Panah putus-putus: dependensi. | Dependensi mengarah ke paket domain. Infrastructure mengimplementasikan port domain sehingga adapter dan repository mudah diganti dan diuji. |

### 4.1.8 Sequence diagram

[Draw.io](../diagram/sumber/12-sekuens.drawio) · [SVG](../diagram/svg/12-sekuens.svg) · [PNG](../diagram/png/12-sekuens.png)

![Gambar 4.7 Sequence peminjaman (UC-02)](../diagram/png/12-sekuens.png)

| Nomor gambar | Judul | ID driver | Legenda atau sumber | Uraian |
| --- | --- | --- | --- | --- |
| Gambar 4.7 | Sequence peminjaman (UC-02) | QA-02, UC-02, CRN-01 | Panah putus-putus: balasan. Kotak alt: percabangan aturan lolos atau tidak. | Transaksi dan outbox disimpan atomik. Bila aturan gagal, transaksi dibatalkan (ROLLBACK) dan petugas menerima 409. Bila publish ke broker gagal, event tetap di outbox dan dikirim ulang. Index Updater hanya memperbarui indeks bila versi lebih baru. |

### 4.1.9 Activity diagram

[Draw.io](../diagram/sumber/13-aktivitas.drawio) · [SVG](../diagram/svg/13-aktivitas.svg) · [PNG](../diagram/png/13-aktivitas.png)

![Gambar 4.8 Activity peminjaman (UC-02)](../diagram/png/13-aktivitas.png)

| Nomor gambar | Judul | ID driver | Legenda atau sumber | Uraian |
| --- | --- | --- | --- | --- |
| Gambar 4.8 | Activity peminjaman (UC-02) | QA-02, CON-01 | Swimlane: penanggung jawab. Belah ketupat: keputusan. | Alur: petugas memindai kartu dan barcode, Circulation Service mencari anggota dan eksemplar. Keputusan pertama: buku tersedia atau tidak. Keputusan kedua: aturan lolos atau tidak. Bila gagal, penolakan ditampilkan. Bila lolos, pinjaman dan outbox disimpan, lalu Index Updater memperbarui indeks. |

### 4.1.10 State machine diagram

[Draw.io](../diagram/sumber/14-status.drawio) · [SVG](../diagram/svg/14-status.svg) · [PNG](../diagram/png/14-status.png)

![Gambar 4.9 State machine objek Eksemplar](../diagram/png/14-status.png)

| Nomor gambar | Judul | ID driver | Legenda atau sumber | Uraian |
| --- | --- | --- | --- | --- |
| Gambar 4.9 | State machine objek Eksemplar | UC-02, UC-03, UC-04 | Titik hitam: awal. Lingkaran ganda: akhir. Teks pada panah: pemicu [kondisi]. | Status: Tersedia, Dipinjam, Terlambat, Perbaikan, dan TidakAktif. Perpanjangan hanya sekali dan sebelum jatuh tempo (asumsi yang perlu dikonfirmasi pengelola). |

### 4.1.11 Deployment diagram

[Draw.io](../diagram/sumber/15-deployment.drawio) · [SVG](../diagram/svg/15-deployment.svg) · [PNG](../diagram/png/15-deployment.png)

![Gambar 4.10 Deployment diagram](../diagram/png/15-deployment.png)

| Nomor gambar | Judul | ID driver | Legenda atau sumber | Uraian |
| --- | --- | --- | --- | --- |
| Gambar 4.10 | Deployment diagram | QA-01, CON-04 | «device»: VM. «node»: sistem lain. Garis: protokol komunikasi. | Lima VM (Gateway, App-1, App-2, Data-Primer, Data-Replika), Object Storage + CDN, serta SIAKAD dan penyedia digital sebagai sistem eksternal. Catalog dan Circulation berinstans ganda. Risiko yang diterima: gateway tunggal dan lag replikasi. |

## 4.2 Gaya arsitektur dan pola desain

| Tingkat | Pilihan | Elemen | Driver dan alasan | Trade-off | Konsekuensi |
| --- | --- | --- | --- | --- | --- |
| Gaya arsitektur | Service-based | Catalog, Circulation, Auth, Notification, Digital Collection | QA-02, CON-04, CRN-04: isolasi per domain dengan operasi sederhana | Skema basis data bersama; isolasi lebih rendah dari microservices | Biaya rendah; perubahan skema berdampak lintas layanan |
| Pola arsitektur | Layered dan Publish–Subscribe + transactional outbox | Presentation, gateway, business logic, data; relay, broker, Index Updater, Notification | CRN-04, QA-02, UC-06 | Overhead antarlapisan; konsistensi eventual | Indeks dapat tertinggal beberapa detik; antrean perlu dipantau |
| Pola desain 1 | Strategy | AturanPinjam, AturanPuba, AturanFikom | CON-01, CON-02: aturan berbeda per unit | Jumlah kelas bertambah | Aturan baru tanpa mengubah layanan |
| Pola desain 2 | Adapter | KoleksiDigitalPort, PenyediaDigitalAdapter | UC-05, CON-03: kontrak penyedia belum pasti | Ada lapisan tambahan | Perubahan penyedia terisolasi |
| Pola desain 3 | Facade | SirkulasiFacade | UC-02–04, CRN-01: satu pintu transaksi | Facade dapat membengkak | Urutan kunci, validasi, simpan, dan outbox terpusat |

### Gaya arsitektur

[Draw.io](../diagram/sumber/16-gaya-layanan.drawio) · [SVG](../diagram/svg/16-gaya-layanan.svg) · [PNG](../diagram/png/16-gaya-layanan.png)

![Gambar 4.11 Gaya service-based](../diagram/png/16-gaya-layanan.png)

| Nomor gambar | Judul | ID driver | Legenda atau sumber | Uraian |
| --- | --- | --- | --- | --- |
| Gambar 4.11 | Gaya service-based | QA-02, CON-04, CRN-04 | Kotak: unit layanan. Silinder: penyimpanan. Panah: dependensi. Putus-putus: event. | Satu antarmuka melalui gateway ke layanan per domain; penyimpanan sesuai kebutuhan (PostgreSQL, Elasticsearch, Object Storage). |

### Pola arsitektur

[Draw.io](../diagram/sumber/17-pola-arsitektur.drawio) · [SVG](../diagram/svg/17-pola-arsitektur.svg) · [PNG](../diagram/png/17-pola-arsitektur.png)

![Gambar 4.13 Pola publish–subscribe dengan outbox](../diagram/png/17-pola-arsitektur.png)

![Gambar 4.12 Pola Layered](../diagram/png/17b-pola-layered.png)

*Gambar 4.12 Pola Layered ([Draw.io](../diagram/sumber/17b-pola-layered.drawio) · [SVG](../diagram/svg/17b-pola-layered.svg) · [PNG](../diagram/png/17b-pola-layered.png)). Dependensi hanya ke lapisan di bawahnya; sistem eksternal diakses dari lapisan layanan (CRN-04).*

| Nomor gambar | Judul | ID driver | Legenda atau sumber | Uraian |
| --- | --- | --- | --- | --- |
| Gambar 4.13 | Pola publish–subscribe dengan outbox | QA-02, UC-06, CRN-01 | Publisher tidak mengenal subscriber; model baca (Elasticsearch) dipisahkan dari model tulis (PostgreSQL). | Circulation Service menulis ke PostgreSQL beserta outbox, lalu mempublikasikan ke RabbitMQ. Index Updater memproyeksikan ke Elasticsearch dan Notification Service mengirim pengingat. |

### Diagram kelas pola desain 1

[Draw.io](../diagram/sumber/18-strategy.drawio) · [SVG](../diagram/svg/18-strategy.svg) · [PNG](../diagram/png/18-strategy.png)

![Gambar 4.14 Strategy untuk aturan peminjaman](../diagram/png/18-strategy.png)

| Nomor gambar | Judul | ID driver | Legenda atau sumber | Uraian |
| --- | --- | --- | --- | --- |
| Gambar 4.14 | Strategy untuk aturan peminjaman | CON-01, CON-02 | «interface»: kontrak; panah putus-putus berujung segitiga: realisasi. | LayananPeminjaman memakai AturanPinjam. AturanPuba: maks. 5 buku, 7 hari, 1 kali perpanjangan, denda Rp1.000/hari. AturanFikom: baca di tempat. |

### Diagram kelas pola desain 2

[Draw.io](../diagram/sumber/19-adapter.drawio) · [SVG](../diagram/svg/19-adapter.svg) · [PNG](../diagram/png/19-adapter.png)

![Gambar 4.15 Adapter untuk koleksi digital](../diagram/png/19-adapter.png)

| Nomor gambar | Judul | ID driver | Legenda atau sumber | Uraian |
| --- | --- | --- | --- | --- |
| Gambar 4.15 | Adapter untuk koleksi digital | UC-05, CON-03 | «adaptee»: klien penyedia eksternal. | PenyediaDigitalAdapter menerjemahkan port domain KoleksiDigitalPort ke operasi klien penyedia eksternal. Kontrak penyedia belum dikonfirmasi. |

### Diagram kelas pola desain 3

[Draw.io](../diagram/sumber/20-facade.drawio) · [SVG](../diagram/svg/20-facade.svg) · [PNG](../diagram/png/20-facade.png)

![Gambar 4.16 Facade sirkulasi](../diagram/png/20-facade.png)

| Nomor gambar | Judul | ID driver | Legenda atau sumber | Uraian |
| --- | --- | --- | --- | --- |
| Gambar 4.16 | Facade sirkulasi | UC-02, UC-03, UC-04, CRN-01 | Panah putus-putus: ketergantungan. | SirkulasiFacade mengatur urutan penguncian anggota dan eksemplar, validasi aturan, penyimpanan pinjaman, dan outbox dalam satu transaksi. |

## 4.3 Rancangan berbasis komponen dan cloud

| Komponen | Antarmuka disediakan | Antarmuka dibutuhkan | Hubungan | Node | Model layanan |
| --- | --- | --- | --- | --- | --- |
| Katalog Web, Panel Sirkulasi, Pembaca Koleksi Digital | Antarmuka pengguna | IAPI | HTTPS ke API Gateway | Peramban pengguna | Klien web |
| API Gateway | IAPI | ISearch, ICirculation, IDigital, IAuth | Meneruskan permintaan; health check 5 detik | VM Gateway | IaaS |
| Auth Service | IAuth | SIAKAD | Verifikasi akun dan peran | VM Gateway | IaaS |
| Catalog Service (2 instans) | ISearch | Indeks Elasticsearch, replika PostgreSQL | Membaca indeks; fallback ke replika | VM App-1, VM App-2 | IaaS |
| Circulation Service (2 instans) | ICirculation | PostgreSQL primer | Transaksi dan outbox | VM App-1, VM App-2 | IaaS |
| Digital Collection Service | IDigital | Penyedia digital, Object Storage + CDN | Melalui adapter | VM Gateway; penyedia eksternal | IaaS dan SaaS |
| Outbox Relay | IEvent (publish) | PostgreSQL, RabbitMQ | Mengirim event | VM App-1 | IaaS |
| Index Updater, Notification Service | Tidak ada | IEvent (subscribe) | Mengonsumsi event | VM App-1, VM Gateway | IaaS |

| Aspek | Isian |
| --- | --- |
| Model penerapan cloud | Public cloud: VM dengan Docker (IaaS) serta Object Storage + CDN. Dapat dialihkan ke server kampus (private atau hybrid) bila kebijakan data mengharuskan. |
| Dampak kualitas | Instans ganda dan replika meningkatkan ketersediaan (QA-01). Risiko: gateway tunggal dan lag replikasi yang dapat membuat data fallback tertinggal. |
| Biaya | Lima VM, object storage, dan CDN. Nilai rupiah belum dihitung karena penyedia belum dipilih (CON-04). |
| Keamanan | TLS, RBAC melalui Auth Service, jaringan privat untuk node data, rahasia di luar kode. |
| Operasi | Health check, log terpusat dengan correlation ID, backup ke object storage, uji promosi replika, pemantauan antrean. |
