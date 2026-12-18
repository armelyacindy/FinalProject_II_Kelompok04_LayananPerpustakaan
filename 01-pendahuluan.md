# BAB I   Pendahuluan

## 1.1 Latar belakang dan masalah utama

Mahasiswa dapat menemukan judul di katalog, tetapi belum tentu memperoleh eksemplar yang dicari di rak. Dalam wawancara langsung di Perpustakaan Utsman bin Affan (PUBA) UMI pada 20 Oktober 2026, R3 menceritakan bahwa buku yang muncul dalam hasil pencarian ternyata tidak tersedia saat hendak dipinjam. Ia harus melanjutkan pencarian secara manual. Penyebab teknisnya belum dapat dipastikan dari wawancara saja.

Layanan perpustakaan pada Student Learning Platform UMI mencakup pencarian katalog, sirkulasi buku dan akses koleksi digital. Menurut R1, mahasiswa mencari koleksi melalui OPAC, membawa buku fisik ke loket dan dapat mengajukan perpanjangan lewat MyLibrary. Koleksi digital tersedia antara lain melalui Moco PUBA UMI. R2 menjelaskan bahwa pendataan katalog fakultas masih berlangsung. Alur di fakultas berbeda dari peminjaman di PUBA.

**Tabel 1.1  Temuan wawancara yang mendasari rancangan**

| Responden | Kondisi yang dilaporkan | Implikasi desain |
| --- | --- | --- |
| R1 · Staf PUBA | Gangguan jaringan dan server menghambat layanan. | Deteksi gangguan dan jalur pemulihan. |
| R2 · Staf FIKOM | Katalog belum lengkap. Buku fisik dibaca di tempat. | Tampilkan unit asal dan aturan koleksi. |
| R3 · Mahasiswa | Status dan lokasi rak sulit dipastikan. | Validasi status per eksemplar dan koreksi lokasi. |
| R4 · Mahasiswa | Ketersediaan kurang jelas. Pengingat tenggat dibutuhkan. | Pisahkan konfirmasi pinjaman dari pengingat. |
| R5 · Mahasiswa | Pencarian digital membingungkan. | Utamakan judul, status dan lokasi rak. |

Sumber bukti terdapat pada Lampiran B. Ringkasan staf tidak mencantumkan tanggal wawancara. Tanggal mahasiswa berlaku untuk R3–R5. Keterangan responden menunjukkan pengalaman pengguna dan tidak mengukur frekuensi gangguan.

## 1.2 Tujuan desain dan jenis proyek

**Tabel 1.2  Tujuan dan batas kedalaman desain**

| Aspek | Keputusan rancangan |
| --- | --- |
| Tujuan | Memperjelas status dan lokasi setiap eksemplar setelah transaksi serta menjaga akses pencarian. |
| Jenis proyek | Perancangan ulang layanan yang sudah berjalan (brownfield). OPAC dan proses loket menjadi konteks awal. |
| Kedalaman | Arsitektur logis, interaksi, penempatan komponen dan kontrak prioritas dengan ADD 3.0 [1]. |
| Kriteria | QA-01, QA-02 dan QA-03 pada BAB II. Hasil pengujian aktual dipisahkan dari sasaran desain. |

## 1.3 Ruang lingkup dan pemangku kepentingan

Rancangan mencakup katalog dan filter lokasi, peminjaman fisik PUBA, pengembalian, perpanjangan, koreksi rak, akses koleksi digital, serta pemantauan layanan. Validasi SIAKAD dan pertukaran metadata diperlakukan sebagai usulan integrasi. Pembayaran denda, pengadaan koleksi, pengendalian gerbang KTM, dan migrasi produksi berada di luar cakupan.

**Tabel 1.3  Peran, pengaruh dan kepentingan terhadap keputusan internal**

| Pihak | Peran | P | I | Kebutuhan utama |
| --- | --- | --- | --- | --- |
| Pengelola UMI | Menetapkan aturan | T | T | Kebijakan konsisten dan laporan tepercaya. |
| Tim TI UMI | Merancang dan merawat layanan | T | T | Pemulihan gangguan dan pelacakan kesalahan. |
| Staf PUBA | Mencatat transaksi | R | T | Status benar dan proses loket singkat. |
| Staf FIKOM | Menata koleksi fakultas | R | T | Kejelasan letak dan jenis akses. |
| Mahasiswa dan dosen | Menelusuri koleksi | R | T | Status, lokasi dan akses mudah dipahami. |
| Penyedia digital | Memberi akses konten | R | T | Izin akses dan integrasi yang sesuai. |

P berarti pengaruh, I berarti kepentingan. T berarti tinggi dan R rendah. Pengelola dan TI mengendalikan kebijakan atau rancangan. Staf dan pengguna berkepentingan langsung karena bergantung pada informasi katalog. Klasifikasi penyedia digital mengikuti matriks A2 Tugas 1 untuk lingkup keputusan internal. Hak penyedia atas lisensi koleksi tetap berlaku.

![Gambar 1.1  Peta pengaruh dan kepentingan](../diagram/svg/01-pemangku-kepentingan.svg)

**Gambar 1.1  Peta pengaruh dan kepentingan** · UC-01, UC-02, UC-05  
[Sumber Draw.io](../diagram/sumber/01-pemangku-kepentingan.drawio) · [PNG HD](../diagram/png/01-pemangku-kepentingan.png) · Acuan: Tugas 1 A2 dan UTS 1.3.

Pengelola menetapkan aturan, sedangkan tim TI menentukan rancangan. Staf dan pengguna memengaruhi validasi kebutuhan. Kewenangan penyedia digital terbatas pada akses koleksinya. Sumbu vertikal menunjukkan pengaruh pada keputusan internal. Sumbu horizontal menunjukkan kepentingan terhadap layanan.

---

[Indeks laporan](README.md) · [Diagram](../diagram/README.md) · [Referensi](../referensi/README.md) · [Beranda](../README.md)
