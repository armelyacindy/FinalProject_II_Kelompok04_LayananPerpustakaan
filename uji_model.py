"""Eksperimen lokal QA-02. Jalankan dengan Python 3 dan SQLite, tanpa jaringan."""
import sqlite3
import unittest


class Sirkulasi:
    def __init__(self):
        self.db = sqlite3.connect(":memory:")
        self.db.executescript("""
          CREATE TABLE buku(id TEXT PRIMARY KEY, status TEXT, versi INTEGER);
          CREATE TABLE outbox(id TEXT, versi INTEGER, status TEXT, PRIMARY KEY(id, versi));
          INSERT INTO buku VALUES('E1','Tersedia',0);
        """)
        self.indeks = {}

    def ubah(self, asal, tujuan, putus=False):
        with self.db:
            operasi = self.db.execute("""
                UPDATE buku SET status=?, versi=versi+1
                WHERE id='E1' AND status=?""", (tujuan, asal))
            if operasi.rowcount != 1:
                return False
            if putus:
                raise RuntimeError("Simulasi gangguan sebelum menulis outbox")
            self.db.execute("INSERT INTO outbox SELECT id,versi,status FROM buku")
            return True

    def pesan(self):
        return self.db.execute("SELECT * FROM outbox ORDER BY versi").fetchall()

    def terima(self, event):
        buku, versi, status = event
        if self.indeks.get(buku, (-1, None))[0] < versi:
            self.indeks[buku] = (versi, status)

    def pinjam(self):
        return self.ubah("Tersedia", "Dipinjam")


class UjiModel(unittest.TestCase):
    def setUp(self):
        self.s = Sirkulasi()
        self.addCleanup(self.s.db.close)

    def test_01_dua_permintaan_berurutan(self):
        self.assertTrue(self.s.pinjam())
        self.assertFalse(self.s.pinjam())
        self.assertEqual(self.s.pesan(), [("E1", 1, "Dipinjam")])

    def test_02_rollback(self):
        with self.assertRaises(RuntimeError):
            self.s.ubah("Tersedia", "Dipinjam", putus=True)
        self.assertEqual(self.s.pesan(), [])
        self.assertEqual(self.s.db.execute("SELECT * FROM buku").fetchone(), ("E1", "Tersedia", 0))

    def test_03_pengiriman_ganda(self):
        self.s.pinjam()
        event = self.s.pesan()[0]
        self.s.terima(event)
        self.s.terima(event)
        self.assertEqual(self.s.indeks, {"E1": (1, "Dipinjam")})

    def test_04_pesan_terbalik(self):
        self.s.pinjam()
        self.assertTrue(self.s.ubah("Dipinjam", "Tersedia"))
        for event in reversed(self.s.pesan()):
            self.s.terima(event)
        self.assertEqual(self.s.indeks["E1"], (2, "Tersedia"))

    def test_05_pengiriman_tertunda(self):
        self.s.pinjam()
        self.assertNotIn("E1", self.s.indeks)
        self.s.terima(self.s.pesan()[0])
        self.assertEqual(self.s.indeks["E1"], (1, "Dipinjam"))


if __name__ == "__main__":
    unittest.main(verbosity=2)

