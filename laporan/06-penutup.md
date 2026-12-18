# BAB VI   Penutup

## 6.1 Kesimpulan dan rekomendasi

Rancangan ini menempatkan status eksemplar pada layanan sirkulasi dan menyediakan indeks pencarian terpisah. Pemisahan itu menanggapi pengalaman mahasiswa yang menemukan judul dalam katalog tetapi tidak dapat memastikan apakah buku dapat dipinjam. Informasi unit dan lokasi rak juga diperlukan karena ketersediaan fisik tidak selalu berarti hak untuk membawa buku pulang.

Ketiga iterasi menghasilkan batas layanan, mekanisme sinkronisasi status dan rancangan penanganan gangguan. Keputusan memakai outbox memungkinkan transaksi disimpan bersama catatan perubahan yang perlu diteruskan. Konsekuensinya, pengguna dapat melihat status lama selama pesan belum diproses. Karena itu, keputusan peminjaman harus mengacu pada catatan sirkulasi saat transaksi berlangsung.

Lima kasus model lokal lulus untuk perilaku dasar pengiriman pesan dan perubahan status. Tim masih perlu menguji apakah sekurangnya 95 dari 100 eksemplar sesuai dengan catatan petugas dan apakah setiap perubahan tampil dalam lima detik. Target ketersediaan dan kemudahan pencarian juga belum dapat dinyatakan tercapai.

### Rekomendasi

**Tabel 6.1  Urutan tindak lanjut dan bukti yang diperlukan**

| Urutan | Tindakan | Bukti penerimaan |
| --- | --- | --- |
| 1 | Validasi aturan unit dan kontrak akses bersama pengelola dan tim TI. | Catatan persetujuan, kontrak layanan dan daftar batas tanggung jawab. |
| 2 | Bangun prototipe transaksi hingga indeks. Uji kegagalan broker dan dua peminjaman bersamaan. | Log tanpa data pribadi, versi eksemplar, jeda dan alasan penolakan. |
| 3 | Bandingkan 100 sampel dengan acuan petugas. Koreksi lokasi yang tidak terdata. | Rekap status dan lokasi yang dapat diverifikasi. |
| 4 | Jalankan pemantauan tujuh hari serta uji pencarian mandiri pada sepuluh mahasiswa. | Hasil per jalur, rekap durasi pengguna dan waktu respons pencarian. |
| 5 | Tinjau ADR dan risiko tersisa setelah bukti tersedia. | Keputusan tim dengan tanggal, peserta dan tautan bukti. |

Prioritaskan pengujian ketepatan status sebelum memperluas integrasi katalog fakultas. Perluasan layanan harus mengikuti kesiapan data setiap unit dan otorisasi yang tersedia.

---

[Indeks laporan](README.md) · [Diagram](../diagram/README.md) · [Referensi](../referensi/README.md) · [Beranda](../README.md)
