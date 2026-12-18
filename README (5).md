# Bukti dan batas evaluasi

[Analisis ATAM dan perbandingan alternatif](../laporan/05-evaluasi.md) · [Pelacakan CSV](pelacakan.csv) · [Log uji model](log-model.txt) · [Kode eksperimen](../pengujian/uji_model.py)

## Bukti yang tersedia

Telaah rancangan bertanggal 18 Desember 2026 memakai pohon utilitas UTS. Belum ada lokakarya ATAM terverifikasi. Peserta, persetujuan keputusan dan hasil pengukuran lapangan masih perlu dicatat oleh tim.

| Driver | Iterasi | ADR | Diagram | Bukti | Status | Lanjutan |
| --- | --- | --- | --- | --- | --- | --- |
| UC-01 / QA-03 | I1 I3 | 001 003 | D08 D20 | Telaah tampilan | Sebagian | Uji 10 peserta dan respons |
| UC-02 UC-03 | I1 I2 | 001 002 | D09 D12 D13 | Model transaksi | Sebagian | Uji bersamaan |
| QA-02 / CRN-01 | I2 I3 | 002 003 | D04 D14 D17 | Log uji 01–05 | Sebagian | Audit 100 dan jeda |
| QA-01 CON-03 | I1 I3 | 001 003 | D05 D15 | Analisis gangguan | Sebagian | Pantau tujuh hari |
| CON-01 CON-02 | I1 | 001 | D18 | Ringkasan R1–R2 | Desain | Validasi unit |
| CRN-02 | I1 | 001 | D10 D19 | Kontrak peran | Sebagian | Konfirmasi mitra |
| UC-04 UC-05 UC-06 UC-07 UC-08 UC-09 | I1 I2 I3 | 001 002 003 | D06 D08 D10 D14 | Analisis fungsi | Sebagian | Uji integrasi dan akses |

## Periksa kembali risiko

| Kejadian | Prediksi rancangan | Bukti yang perlu dikumpulkan |
|---|---|---|
| Indeks gagal sesudah commit | Outbox masih tersimpan. Status yang dilihat pengguna mungkin lama. | Catatan ID teknis, jam commit, percobaan ulang, versi indeks setelah pulih. |
| Buku dipindah tanpa dipindai | Pesan transaksi tidak akan mengoreksi lokasi dengan sendirinya. | Audit rak dan catatan koreksi petugas. |
| Dua permintaan untuk buku yang sama | Penguncian dan batas unik seharusnya menolak salah satu permintaan. | Uji dua koneksi paralel. Uji lokal baru berurutan. |
| Gateway sehat tetapi jaringan bersama gagal | Dua instans tidak menjamin akses dari sisi pengguna. | Monitor eksternal dan alarm per jalur. |

## Protokol rapat

Rekam tanggal aktual, kode peserta dan peran, versi commit yang ditinjau, tujuan, skenario prioritas, bobot alternatif, temuan, risiko, tindakan, PIC dan tenggat. Jika ada perubahan keputusan, perbarui ADR. Unggah rekap anonim dan pertahankan catatan sensitif di tempat yang aksesnya terbatas.
