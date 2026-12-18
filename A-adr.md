# Lampiran A   Catatan keputusan lengkap

- [ADR-001 · Batas layanan dan aturan unit](../adr/ADR-001.md)
- [ADR-002 · Outbox dan pembaruan indeks berversi](../adr/ADR-002.md)
- [ADR-003 · Pemulihan akses dan pencarian mandiri](../adr/ADR-003.md)

| Elemen | Catatan |
| --- | --- |
| ID dan judul | ADR-001  Batas layanan dan aturan unit |
| Status dan tanggal | Diusulkan · 18 Desember 2026 |
| Iterasi dan driver | I1 · UC-01–UC-09, CON-01, CON-02, CRN-02 |
| Konteks | PUBA mengizinkan pinjam pulang sesuai kuota. FIKOM menyediakan baca di tempat. Hasil pencarian dapat tertinggal dan tidak boleh menjadi dasar otorisasi transaksi. |
| Alternatif | Aplikasi tunggal dengan satu kebijakan lebih mudah dijalankan, tetapi sulit mengisolasi gangguan. Layanan terpisah dengan kebijakan per unit memerlukan kontrak dan konfigurasi. |
| Keputusan | Gunakan gaya berbasis layanan dengan lapisan presentasi, aplikasi dan akses data. Sirkulasi menjadi satu-satunya penulis pinjaman. Strategy memilih aturan unit. Adapter menerjemahkan hasil validasi anggota. |
| Alasan | Pemisahan melindungi transaksi dari perubahan antarmuka dan mencegah aturan PUBA diterapkan pada koleksi FIKOM. |
| Konsekuensi | Kontrak perlu dipelihara. Otorisasi yang gagal atau tidak diketahui menahan pinjaman. Aturan per unit harus divalidasi bersama petugas. |
| Verifikasi | Uji kartu tidak aktif, pinjaman keenam, perpanjangan kedua dan larangan pinjam pulang koleksi FIKOM. |
| Rujukan | D06, D08, D10, D16, D18–D19 · UTS 3.2 dan R1–R2. |

| Elemen | Catatan |
| --- | --- |
| ID dan judul | ADR-002  Outbox dan pembaruan indeks berversi |
| Status dan tanggal | Diusulkan · 18 Desember 2026 |
| Iterasi dan driver | I2 · UC-02, UC-03, UC-07, QA-02, CRN-01 |
| Konteks | R3 menemukan perbedaan informasi dengan kondisi aktual. Perubahan setelah transaksi tidak selalu terlihat jika pengiriman pesan terputus. |
| Alternatif | A mengirim permintaan langsung setelah commit. B memakai outbox, broker dan konsumen berversi. Skor UTS masing-masing 2,95 dan 3,85. |
| Keputusan | Simpan transaksi dan outbox di PostgreSQL dalam satu commit. Relay menerbitkan ke RabbitMQ. Index Updater menerapkan perubahan secara atomik hanya bila versinya lebih baru dan mengakui pesan setelah berhasil. |
| Alasan | Pesan dapat dikirim ulang tanpa mencatat ulang peminjaman. Proses loket tidak harus menunggu indeks. |
| Konsekuensi | Risiko jeda tetap ada. Pantau pesan yang tertahan, siapkan penanganan antrean gagal dan koreksi rak. Perubahan fisik yang tidak dicatat tidak terdeteksi. |
| Verifikasi | Uji duplikasi, salah urut dan replay. Bandingkan 100 data dengan catatan petugas dan ukur jeda hingga indeks dapat dibaca. |
| Rujukan | D04, D07, D12–D14, D17 · ADR-UTS-001 dan [5]. |

| Elemen | Catatan |
| --- | --- |
| ID dan judul | ADR-003  Pemulihan akses dan pencarian mandiri |
| Status dan tanggal | Diusulkan · 18 Desember 2026 |
| Iterasi dan driver | I3 · UC-01, UC-08, QA-01, QA-03, CON-03 |
| Konteks | Staf melaporkan gangguan jaringan dan server. R5 memerlukan tampilan katalog yang lebih mudah dimengerti. |
| Alternatif | A memakai satu instans dan layar rinci. B memakai dua instans layanan utama, pemeriksaan kesehatan serta ringkasan hasil dengan filter. |
| Keputusan | Pilih B sebagai usulan. Periksa instans setiap lima detik. Arahkan permintaan baca ke instans sehat. Catalog Service menyediakan facade pencarian dan menandai ketidakpastian saat sinkronisasi terlambat. |
| Alasan | Kegagalan proses lokal lebih terisolasi dan pengguna melihat judul, status serta lokasi dalam satu alur. |
| Konsekuensi | Perlu dua host dan pemantauan. Kegagalan jaringan bersama atau autentikasi belum teratasi. Perlu konfirmasi biaya infrastruktur. |
| Verifikasi | Uji pengalihan instans, pantau kedua jalur tujuh hari, lalu uji sepuluh pengguna pada prototipe. |
| Rujukan | D05, D15, D20 · ADR-UTS-002 dan SK-03. |
