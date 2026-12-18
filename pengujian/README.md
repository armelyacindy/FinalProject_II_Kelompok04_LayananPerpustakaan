# Pengujian yang dapat diulang

## Model perilaku QA-02

Jalankan dari folder utama repo dengan Python 3 yang menyertakan SQLite. Skrip bekerja di memori tanpa koneksi ke kampus dan tanpa pustaka tambahan.

~~~bash
python pengujian/uji_model.py
~~~

Di Windows, jika perintah pertama tidak tersedia, gunakan **py pengujian/uji_model.py**. Lima pengujian memeriksa peminjaman berurutan, pembatalan perubahan, pesan ganda, urutan terbalik dan penundaan proyeksi. Bandingkan keluaran dengan [log](../bukti-evaluasi/log-model.txt). Waktu eksekusi dapat berbeda. Simpan hasil pengulangan dengan tanggal dan kode anggota di folder bukti-evaluasi.

## Uji aktual T28

| ID | Persiapan dan pengamatan | Aturan penerimaan |
|---|---|---|
| QA-01 | Pantau pencarian dan fungsi sirkulasi tanpa mutasi per menit selama tujuh hari. Catat kode jalur, waktu, berhasil atau gagal. Pisahkan pengecekan internal lima detik. | Tiap jalur minimal 9.980 dari 10.080 pemeriksaan berhasil. Jelaskan data hilang. |
| QA-02 | Cocokkan judul, status dan rak pada saat acuan yang sama untuk 100 eksemplar. Ukur selisih commit sampai pembacaan pertama atas versi baru. | Minimal 95 cocok di tiga atribut sekaligus. Tiap jeda ≤5 detik. Laporkan pelanggaran secara terpisah. |
| QA-03 | Amati 10 peserta anonim dengan tugas setara. Catat kebenaran jawaban, bantuan, durasi, beban, perangkat dan waktu respons. | ≥9 benar tanpa bantuan dalam ≤120 detik. Respons teknis harus <2 detik. |

[Format baris pengukuran](format-pengukuran.csv) disediakan tanpa data agar hasil simulasi tidak terbaca sebagai data lapangan. Gunakan hanya kolom yang berlaku dan ID anonim. Uji di prototipe atau lingkungan uji yang diizinkan. Jangan memakai data pinjaman mahasiswa nyata di repo.
