# BAB III · Peta dan catatan iterasi ADD

**Penanggung Jawab:** Annisa Meyti Friska Manurung (13020240294)

## 3.1 Peta iterasi

| Iterasi | Tujuan | ID driver | Elemen | Materi pendukung | Keluaran |
| --- | --- | --- | --- | --- | --- |
| 1 | Menetapkan struktur keseluruhan | UC-01, UC-02, UC-03, QA-02 | Seluruh sistem | BAB II, Lampiran B, OPAC dan MyLibrary yang ada | Struktur layanan (Gambar 3.1) |
| 2 | Menjaga status koleksi tepat dan cepat diperbarui | QA-02, CRN-01, UC-02, UC-03 | Circulation Service dan jalur sinkronisasi | Hasil iterasi 1, temuan R3 dan R4 | Mekanisme sinkronisasi (Gambar 3.2) |
| 3 | Menjaga layanan saat instans gagal | QA-01, CRN-03 | Layanan dan basis data | Hasil iterasi 2, temuan R1 | Redundansi dan pemantauan (Gambar 3.3) |
| 4 (opsional) | Memudahkan pencarian dan menegakkan aturan akses | QA-03, UC-01, CON-01, CON-02, CRN-02 | Web Katalog, Catalog Service, kebijakan akses | Hasil iterasi 3, temuan R2, R4, R5 | Antarmuka dan aturan akses (Gambar 3.4) |

## 3.2 Catatan iterasi

### 3.2.1 Iterasi 1

| Tanggal | Rujukan hasil sebelumnya |
| --- | --- |
| 22 Desember 2026 | BAB II, daftar driver (Tabel 2.8) |

#### Langkah 2 · Tujuan dan driver

| Aspek | Isian |
| --- | --- |
| Tujuan iterasi | Membagi tanggung jawab antara pencarian dan sirkulasi dengan PostgreSQL sebagai data acuan |
| ID driver | UC-01, UC-02, UC-03, QA-02 |
| Alasan pemilihan | Fungsi ini paling memengaruhi struktur dan terkait langsung dengan masalah status katalog |
| Konflik antar-driver | Indeks terpisah mempercepat pencarian (UC-01) tetapi menimbulkan jeda sinkronisasi (QA-02) |

#### Langkah 3 · Elemen yang disempurnakan

| Elemen | Kondisi awal | Alasan pemilihan | ID driver |
| --- | --- | --- | --- |
| Seluruh layanan perpustakaan | OPAC, MyLibrary, dan pencatatan oleh petugas; struktur internal belum diketahui | Iterasi pertama menetapkan struktur dasar | UC-01, UC-02, UC-03, QA-02 |

#### Langkah 4 · Konsep desain dan alternatif

| Driver | Alternatif | Kelebihan | Kekurangan | Pilihan |
| --- | --- | --- | --- | --- |
| UC-01, UC-02, UC-03 | 1. Monolit modular | Sederhana, transaksi mudah, biaya rendah | Seluruh fungsi gagal dan diskalakan bersama | Tidak |
| UC-01, UC-02, UC-03 | 2. Layanan Catalog dan Circulation | Kegagalan terisolasi, tanggung jawab jelas | Operasi lebih rumit | **Dipilih** |
| UC-01 | 1. Kueri langsung ke PostgreSQL | Data selalu terkini | Pencarian berbagi beban dengan transaksi | Tidak |
| UC-01 | 2. Indeks Elasticsearch | Pencarian teks dan filter cepat | Perlu sinkronisasi | **Dipilih** |
| QA-02 | 1. Satu penyimpanan untuk cari dan transaksi | Tidak ada jeda sinkronisasi | Pencarian dan transaksi saling membebani | Tidak |
| QA-02 | 2. Data acuan terpisah dari salinan baca | Sumber kebenaran jelas, pencarian terisolasi | Salinan dapat tertinggal | **Dipilih** |

| Aspek | Isian |
| --- | --- |
| Kualitas, biaya dan kompleksitas | Pencarian lebih baik, dengan tambahan komponen dan biaya operasi |
| Kendala | Sistem lama sudah berjalan (*brownfield*); aturan akses CON-01 dan CON-02 |
| Alasan dan asumsi | Pencarian tetap dapat berjalan saat sirkulasi terganggu. Diasumsikan Tim TI UMI mampu mengelola dua layanan |
| Dampak terhadap driver lain | Menambah kebutuhan sinkronisasi (CRN-01) dan pemantauan (CRN-03) |

#### Langkah 5 · Instansiasi dan antarmuka

| Elemen | Tanggung jawab | Operasi | Masukan | Keluaran | Antarmuka atau kontrak |
| --- | --- | --- | --- | --- | --- |
| API Gateway | Pintu masuk dan perutean | Meneruskan permintaan | Permintaan HTTPS | Respons layanan | HTTPS/REST |
| Catalog Service | Pencarian dan detail koleksi | Cari, lihat detail | Kata kunci, unit | Daftar koleksi | `GET /koleksi?q=&unit=`, `GET /koleksi/{id}` |
| Circulation Service | Transaksi sirkulasi | Pinjam, kembalikan | ID anggota, ID eksemplar | Hasil transaksi | `POST /peminjaman`, `POST /pengembalian` |

#### Langkah 6 · Sketsa dan keputusan desain

![Gambar 3.1](../diagram/png/03-iterasi-1.png <img width="1840" height="1240" alt="03-iterasi1-struktur" src="https://github.com/user-attachments/assets/bd5c5564-1236-4fb9-85f2-1f6ea4087b28" />
)

[Draw.io](../diagram/sumber/03-iterasi-1.drawio) · [SVG](../diagram/svg/03-iterasi-1.svg) · [PNG](../diagram/png/03-iterasi-1.png)

| Nomor gambar | Judul | ID driver | Legenda atau sumber | Uraian |
| --- | --- | --- | --- | --- |
| Gambar 3.1 | Struktur keseluruhan sistem | UC-01, UC-02, UC-03, QA-02 | Legenda pada gambar | Dua layanan di belakang API Gateway; jalur sinkronisasi dirinci di iterasi 2 |

| Keputusan dan lokasi | Driver | Alasan | Asumsi | ID ADR |
| --- | --- | --- | --- | --- |
| Pisahkan Catalog dan Circulation Service | UC-01, UC-02, UC-03 | Isolasi kegagalan | Tim TI mampu mengelola | – |
| PostgreSQL data acuan, Elasticsearch salinan baca | UC-01, QA-02 | Pencarian cepat tanpa membebani transaksi | Data lama dapat dimigrasikan | – |

#### Langkah 7 · Tinjauan

| Driver | Status penanganan | Bukti dan alasan | Risiko | Tindak lanjut |
| --- | --- | --- | --- | --- |
| UC-01 | Sebagian ditangani | Penalaran desain (Gambar 3.1) | Aturan akses belum dirinci | Iterasi 4 |
| UC-02, UC-03 | Sebagian ditangani | Penalaran desain (Gambar 3.1) | Konsistensi transaksi belum dirancang | Iterasi 2 |
| QA-02 | Belum ditangani | Mekanisme sinkronisasi belum ada | Status katalog tidak sesuai | Iterasi 2 |

**Kesimpulan iterasi dan langkah berikutnya**  
Struktur dasar ditetapkan. Iterasi 2 merancang sinkronisasi status.

### 3.2.2 Iterasi 2

| Tanggal | Rujukan hasil sebelumnya |
| --- | --- |
| 22 Desember 2026 | Iterasi 1 (Gambar 3.1) |

#### Langkah 2 · Tujuan dan driver

| Aspek | Isian |
| --- | --- |
| Tujuan iterasi | Perubahan status tampil di katalog maksimal 5 detik tanpa hilang, ganda, atau tertukar urutan |
| ID driver | QA-02, CRN-01, UC-02, UC-03 |
| Alasan pemilihan | QA-02 adalah ASR utama (H, H) |
| Konflik antar-driver | Kecepatan pembaruan (QA-02) menambah komponen dan kemungkinan pesan ganda (CRN-01) |

#### Langkah 3 · Elemen yang disempurnakan

| Elemen | Kondisi awal | Alasan pemilihan | ID driver |
| --- | --- | --- | --- |
| Circulation Service | Menulis transaksi ke PostgreSQL | Sumber perubahan status | UC-02, UC-03 |
| Jalur sinkronisasi | Belum dirinci | Menentukan ketepatan katalog | QA-02, CRN-01 |

#### Langkah 4 · Konsep desain dan alternatif

| Driver | Alternatif | Kelebihan | Kekurangan | Pilihan |
| --- | --- | --- | --- | --- |
| QA-02 | 1. *Polling* basis data berkala | Sederhana, tanpa broker | Beban kueri; jeda bergantung interval | Tidak |
| QA-02 | 2. *Event* RabbitMQ dengan *outbox* | Jeda rendah, *event* tersimpan saat broker mati | Komponen bertambah | **Dipilih** |
| CRN-01 | 1. *Dual write* | Mudah dibuat | Dapat tidak konsisten | Tidak |
| CRN-01 | 2. *Outbox*, konsumen idempoten, versi | Aman dari duplikasi dan pesan terlambat | Perlu *relay* dan kolom versi | **Dipilih** |
| UC-02 | 1. Cek status lalu simpan | Sederhana | Rawan peminjaman ganda | Tidak |
| UC-02 | 2. Pembaruan bersyarat dan indeks unik | Peminjaman ganda dicegah basis data | Konflik harus ditangani | **Dipilih** |
| UC-03 | 1. Status diubah manual | Fleksibel | Rawan lupa | Tidak |
| UC-03 | 2. Status dan *outbox* dalam satu transaksi | Otomatis dan atomik | Buku rusak perlu status khusus | **Dipilih** |

| Aspek | Isian |
| --- | --- |
| Kualitas, biaya dan kompleksitas | Konsistensi lebih kuat, dengan tambahan broker dan *relay* |
| Kendala | CON-03: bergantung pada jaringan dan layanan |
| Alasan dan asumsi | Perkiraan: *relay* ≤ 1 detik, antrean dan konsumen ≤ 1 detik, *refresh* indeks ≤ 1 detik; sisa cadangan sekitar 2 detik. Belum diukur |
| Dampak terhadap driver lain | Broker menjadi komponen yang harus dipantau (QA-01, CRN-03) |

#### Langkah 5 · Instansiasi dan antarmuka

| Elemen | Tanggung jawab | Operasi | Masukan | Keluaran | Antarmuka atau kontrak |
| --- | --- | --- | --- | --- | --- |
| Circulation Service | Validasi dan transaksi atomik | Pinjam, kembalikan | Data transaksi | Status dan baris *outbox* | REST, SQL |
| Outbox Relay | Mengirim *event* | Baca, publikasi, tandai terkirim | Baris *outbox* | *Event* | Konfirmasi broker |
| RabbitMQ | Menyimpan antrean | Antre, kirim ulang | *Event* | *Event* ke konsumen | AMQP, *durable*, DLQ |
| Index Updater | Memperbarui indeks | Konsumsi, cek versi, *ack* | *Event* | Dokumen eksemplar | `version_type=external` |

Kontrak *event* `StatusBukuBerubah`:

```json
{"eventId":"uuid","eksemplarId":"string","status":"TERSEDIA | DIPINJAM","versi":12,"waktuTransaksi":"ISO-8601"}
```

Pencegahan peminjaman ganda:

```sql
-- 0 baris berubah berarti peminjaman ditolak
UPDATE eksemplar SET status = 'DIPINJAM', versi = versi + 1
WHERE id = :eksemplar_id AND status = 'TERSEDIA';

CREATE UNIQUE INDEX uq_pinjam_aktif
ON peminjaman (eksemplar_id) WHERE tanggal_kembali IS NULL;
```

#### Langkah 6 · Sketsa dan keputusan desain

![Gambar 3.2](../diagram/png/04-iterasi-2.png <img width="1840" height="1240" alt="03-iterasi2-sinkronisasi" src="https://github.com/user-attachments/assets/5ec540b4-0432-46a1-bb73-d1424b0f6a95" />
)

[Draw.io](../diagram/sumber/04-iterasi-2.drawio) · [SVG](../diagram/svg/04-iterasi-2.svg) · [PNG](../diagram/png/04-iterasi-2.png)

| Nomor gambar | Judul | ID driver | Legenda atau sumber | Uraian |
| --- | --- | --- | --- | --- |
| Gambar 3.2 | Sinkronisasi status eksemplar | QA-02, CRN-01, UC-02, UC-03 | Nomor urutan dan legenda pada gambar | Status dan *outbox* disimpan bersama, lalu diteruskan ke indeks |

| Keputusan dan lokasi | Driver | Alasan | Asumsi | ID ADR |
| --- | --- | --- | --- | --- |
| *Transactional outbox* pada Circulation Service | QA-02, CRN-01 | *Event* tidak hilang saat broker mati | Broker akan pulih | ADR-001 (usulan) |
| Pembaruan bersyarat dan indeks unik pada PostgreSQL | UC-02 | Mencegah peminjaman ganda | Setiap eksemplar punya ID unik | – |

#### Langkah 7 · Tinjauan

| Driver | Status penanganan | Bukti dan alasan | Risiko | Tindak lanjut |
| --- | --- | --- | --- | --- |
| QA-02 | Sebagian ditangani | Penalaran desain (Gambar 3.2) | Target 5 detik gagal bila broker atau indeks mati; lokasi rak bergantung pada data | Ukur dengan prototipe |
| CRN-01 | Selesai ditangani (rancangan) | Penalaran desain (Gambar 3.2) | Kesalahan implementasi versi | Uji pesan ganda dan terlambat |
| UC-02 | Selesai ditangani (rancangan) | Penalaran desain (Gambar 3.2) | Batas pinjam belum dirinci | Iterasi 4 |
| UC-03 | Selesai ditangani (rancangan) | Penalaran desain (Gambar 3.2) | Kondisi buku rusak belum ditangani | Tambah status khusus |

**Kesimpulan iterasi dan langkah berikutnya**  
Mekanisme sinkronisasi ditetapkan. Iterasi 3 menangani kegagalan instans.

### 3.2.3 Iterasi 3

| Tanggal | Rujukan hasil sebelumnya |
| --- | --- |
| 22 Desember 2026 | Iterasi 2 (Gambar 3.2) |

#### Langkah 2 · Tujuan dan driver

| Aspek | Isian |
| --- | --- |
| Tujuan iterasi | Ketersediaan minimal 99% selama tujuh hari (maksimal 100 dari 10.080 pemeriksaan gagal) |
| ID driver | QA-01, CRN-03 |
| Alasan pemilihan | R1 melaporkan gangguan server dan jaringan |
| Konflik antar-driver | Redundansi menaikkan ketersediaan tetapi menambah biaya dan kompleksitas |

#### Langkah 3 · Elemen yang disempurnakan

| Elemen | Kondisi awal | Alasan pemilihan | ID driver |
| --- | --- | --- | --- |
| Catalog dan Circulation Service | Satu instans | Menjadi titik kegagalan tunggal | QA-01 |
| PostgreSQL | Satu instans | Data acuan transaksi | QA-01 |
| Pemantauan | Belum ada | Gangguan harus cepat diketahui | CRN-03 |

#### Langkah 4 · Konsep desain dan alternatif

| Driver | Alternatif | Kelebihan | Kekurangan | Pilihan |
| --- | --- | --- | --- | --- |
| QA-01 | 1. Satu instans, *restart* otomatis dan *backup* | Murah dan sederhana | Layanan terputus, pemulihan lama | Tidak |
| QA-01 | 2. Dua instans, *health check*, basis data *standby* | Gangguan satu instans dapat dialihkan | Sumber daya bertambah | **Dipilih** |
| CRN-03 | 1. Log lokal tiap server | Mudah | Gangguan lambat diketahui | Tidak |
| CRN-03 | 2. Log, metrik, dan peringatan terpusat | Deteksi cepat | Perlu alat tambahan | **Dipilih** |

| Aspek | Isian |
| --- | --- |
| Kualitas, biaya dan kompleksitas | Ketersediaan naik; butuh server dan pemeliharaan tambahan |
| Kendala | CON-03: gangguan jaringan di luar kendali aplikasi |
| Alasan dan asumsi | Diasumsikan ada minimal dua *node*; *failover* basis data awalnya manual |
| Dampak terhadap driver lain | *Standby* dapat sedikit tertinggal sehingga perlu dicek terhadap QA-02 saat *failover* |

#### Langkah 5 · Instansiasi dan antarmuka

| Elemen | Tanggung jawab | Operasi | Masukan | Keluaran | Antarmuka atau kontrak |
| --- | --- | --- | --- | --- | --- |
| API Gateway | Merutekan ke instans sehat | Periksa tiap 5 detik | Status `/health` | Rute aktif | HTTP |
| Catalog dan Circulation | Berjalan *stateless* | Lapor kondisi | Permintaan cek | Sehat atau gagal | `GET /health` |
| Monitor | Memantau layanan dan sinkronisasi | Periksa tiap 1 menit, beri peringatan | Respons dan metrik | Log tanpa data pribadi | HTTP, metrik |
| PostgreSQL *standby* | Cadangan data | Replikasi, *failover* | Aliran perubahan | Salinan data | Replikasi *streaming* |

#### Langkah 6 · Sketsa dan keputusan desain

![Gambar 3.3](../diagram/png/05-iterasi-3.png <img width="1840" height="1320" alt="03-iterasi3-ketersediaan" src="https://github.com/user-attachments/assets/c15891bb-5f2c-4572-863d-8a2eccacbaa0" />
)

[Draw.io](../diagram/sumber/05-iterasi-3.drawio) · [SVG](../diagram/svg/05-iterasi-3.svg) · [PNG](../diagram/png/05-iterasi-3.png)

| Nomor gambar | Judul | ID driver | Legenda atau sumber | Uraian |
| --- | --- | --- | --- | --- |
| Gambar 3.3 | Redundansi layanan | QA-01 | Legenda pada gambar | Dua instans per layanan dan basis data *primary-standby*; Monitor dan broker tidak digambar |

| Keputusan dan lokasi | Driver | Alasan | Asumsi | ID ADR |
| --- | --- | --- | --- | --- |
| Dua instans aktif di belakang API Gateway | QA-01 | Permintaan dialihkan saat satu gagal | Layanan *stateless* | – |
| *Primary-standby* pada PostgreSQL | QA-01 | Pemulihan lebih cepat | Ada *node* kedua | – |
| Pemantauan terpusat | CRN-03 | Deteksi dini | Alat tersedia | – |

#### Langkah 7 · Tinjauan

| Driver | Status penanganan | Bukti dan alasan | Risiko | Tindak lanjut |
| --- | --- | --- | --- | --- |
| QA-01 | Sebagian ditangani | Penalaran desain (Gambar 3.3) | Gateway, RabbitMQ, dan Elasticsearch masih satu instans | Simulasi gangguan |
| CRN-03 | Sebagian ditangani | Penalaran desain | Ambang peringatan belum ada | Tentukan alat dan ambang |

**Kesimpulan iterasi dan langkah berikutnya**  
Layanan utama memiliki cadangan. Iterasi 4 menangani pencarian dan aturan akses.

### 3.2.4 Iterasi 4 (opsional)

**Tanggal:** 22 Desember 2026 · **Rujukan:** Iterasi 3 (Gambar 3.3)

| Langkah | Uraian atau tautan | Bukti dan rujukan |
| --- | --- | --- |
| 2 · Tujuan dan driver | Mahasiswa menemukan judul, status, dan rak secara mandiri dengan aturan akses yang jelas (QA-03, UC-01, CON-01, CON-02, CRN-02) | Tabel 2.6–2.8; temuan R2, R4, R5 |
| 3 · Elemen | Web Katalog, Catalog Service, kebijakan pada Circulation Service, pengendalian akses | Gambar 3.1 |
| 4 · Alternatif | Lihat Tabel Alternatif Iterasi 4 di bawah | Penalaran desain |
| 5 · Instansiasi | Web Katalog menampilkan status, rak, unit, aturan, dan waktu pembaruan. `GET /koleksi?q=&unit=&status=`. `LoanPolicy`: maksimal 5 buku, 7 hari, perpanjangan satu kali, denda Rp1.000/hari, tolak koleksi baca di tempat. Identity Adapter memetakan akun ke peran | CON-01, CON-02 |
| 6 · Sketsa dan keputusan | Gambar 3.4; [Draw.io](../diagram/sumber/06-iterasi-4.drawio) · [SVG](../diagram/svg/06-iterasi-4.svg) · [PNG](../diagram/png/06-iterasi-4.png) | Integrasi akun UMI masih asumsi |
| 7 · Tinjauan | UC-01 dan CON-01 selesai (rancangan); QA-03, CON-02, CRN-02 sebagian | Belum diuji; data FIKOM belum lengkap |

**Tabel Alternatif Iterasi 4**

| Driver | Alternatif | Kelebihan | Kekurangan | Pilihan |
| --- | --- | --- | --- | --- |
| QA-03, UC-01 | 1. Status dan rak hanya di halaman detail | Daftar ringkas | Langkah bertambah | Tidak |
| QA-03, UC-01 | 2. Status, rak, dan filter di daftar hasil | Informasi langsung terlihat | Tampilan lebih padat | **Dipilih** |
| CON-01 | 1. Aturan ditulis di tiap operasi | Cepat dibuat | Sulit diubah | Tidak |
| CON-01 | 2. Komponen `LoanPolicy` | Terpusat dan mudah diuji | Tambahan rancangan | **Dipilih** |
| CON-02 | 1. Catatan teks bebas | Fleksibel | Tidak dapat divalidasi | Tidak |
| CON-02 | 2. Atribut `unit` dan `aturanAkses` | Dapat difilter dan ditegakkan | Data harus dilengkapi | **Dipilih** |
| CRN-02 | 1. Cek peran hanya di antarmuka | Sederhana | Dapat dilewati | Tidak |
| CRN-02 | 2. Token dan RBAC di Gateway dan layanan | Perlindungan berlapis | Perlu integrasi akun | **Dipilih** |

![Gambar 3.4](../diagram/png/06-iterasi-4.png <img width="1840" height="1240" alt="03-iterasi4-pencarian-akses" src="https://github.com/user-attachments/assets/3835a967-12c9-4a64-9acb-35f0f2b71e20" />
)

**Gambar 3.4** Pencarian, aturan akses, dan keamanan (QA-03, UC-01, CON-01, CON-02, CRN-02)

---

[← Bab II](02-driver.md) · [Daftar isi](README.md) · [Beranda](../README.md) · [Bab IV →](04-desain.md)
