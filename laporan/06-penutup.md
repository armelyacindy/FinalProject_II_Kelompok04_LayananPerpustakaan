# BAB VI · Penutup

**Penanggung Jawab:** Wahyuningsih S.

## 6.1 Kesimpulan dan Rekomendasi

Perancangan arsitektur layanan perpustakaan UMI dengan metode ADD 3.0 berangkat dari ketidaksesuaian informasi ketersediaan buku pada katalog digital. Rancangan menggunakan gaya *service-based* dengan PostgreSQL sebagai sumber kebenaran dan Elasticsearch sebagai salinan baca. Perubahan status dikirim melalui *transactional outbox* dan RabbitMQ, sedangkan ketersediaan didukung dua instans layanan utama, basis data primer–replika, dan pemantauan terpusat.

Pada tingkat rancangan, UC-01, UC-02, UC-03, CRN-01, dan CON-01 telah ditangani. QA-01, QA-02, QA-03, dan CON-02 baru ditangani sebagian. Target kualitas belum dapat dinyatakan tercapai karena evaluasi masih berdasarkan penalaran desain, tanpa prototipe atau pengukuran.

Risiko tersisa meliputi API Gateway, RabbitMQ, dan Elasticsearch yang masih berinstans tunggal, lokasi rak yang dapat keliru bila perpindahan buku tidak dicatat, data koleksi FIKOM yang belum lengkap, dan integrasi akun UMI yang masih berupa asumsi. Penanganan buku rusak juga belum dirancang.

### Rekomendasi

Berdasarkan hasil tersebut, direkomendasikan beberapa langkah sebagai berikut:

1. Membuat prototipe untuk mengukur jeda sinkronisasi serta menguji pesan ganda dan transaksi serentak.
2. Menguji 100 sampel koleksi, simulasi kegagalan instans, dan pencarian bersama 10 mahasiswa.
3. Merencanakan redundansi API Gateway, RabbitMQ, dan Elasticsearch sesuai anggaran.
4. Melengkapi data koleksi FIKOM dan melakukan rekonsiliasi barcode minimal setiap minggu.
5. Mengonfirmasi integrasi akun UMI dan menambahkan status khusus untuk buku rusak.


[Daftar pustaka](../referensi/README.md)

---

[← Bab V](05-evaluasi.md) · [Daftar isi](README.md) · [Beranda](../README.md)
