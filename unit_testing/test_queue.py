
import unittest
import sys
import os
from io import StringIO
from contextlib import redirect_stdout

# Menghubungkan folder utama project
sys.path.insert(
    0,
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

from structures.queue import Queue


class TestQueue(unittest.TestCase):

    def setUp(self):
        self.queue = Queue()

    # 1. Menguji antrean kosong
    def test_antrean_awal_kosong(self):
        self.assertIsNone(self.queue.front)
        self.assertIsNone(self.queue.rear)

    # 2. Menguji penambahan saksi
    def test_tambah_saksi(self):
        self.queue.tambah_saksi("Andi")

        self.assertEqual(self.queue.front.nama, "Andi")
        self.assertEqual(self.queue.rear.nama, "Andi")

    # 3. Menguji urutan pemanggilan saksi
    def test_urutan_panggilan_saksi(self):
        self.queue.tambah_saksi("Andi")
        self.queue.tambah_saksi("Budi")
        self.queue.tambah_saksi("Citra")

        self.assertEqual(self.queue.panggil_saksi(), "Andi")
        self.assertEqual(self.queue.panggil_saksi(), "Budi")
        self.assertEqual(self.queue.panggil_saksi(), "Citra")

    # 4. Menguji pemanggilan saat antrean kosong
    def test_panggil_antrean_kosong(self):
        hasil = self.queue.panggil_saksi()

        self.assertIsNone(hasil)

    # 5. Menguji tampilan antrean saksi
    def test_tampilkan_saksi(self):
        self.queue.tambah_saksi("Andi")
        self.queue.tambah_saksi("Budi")

        hasil = StringIO()

        with redirect_stdout(hasil):
            self.queue.tampilkan_saksi()

        self.assertIn("Andi", hasil.getvalue())
        self.assertIn("Budi", hasil.getvalue())


if __name__ == "__main__":
    unittest.main()
