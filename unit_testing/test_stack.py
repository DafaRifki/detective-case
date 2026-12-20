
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

from structures.stack import Stack


class TestStack(unittest.TestCase):

    def setUp(self):
        self.stack = Stack()

    # 1. Menguji kondisi awal Stack
    def test_stack_awal_kosong(self):
        self.assertIsNone(self.stack.top)

    # 2. Menguji penambahan riwayat
    def test_tambah_riwayat(self):
        self.stack.tambah_riwayat("Memeriksa lokasi kejadian")

        self.assertEqual(
            self.stack.top.aktivitas,
            "Memeriksa lokasi kejadian"
        )

    # 3. Menguji prinsip LIFO
    def test_urutan_riwayat_lifo(self):
        self.stack.tambah_riwayat("Memeriksa lokasi")
        self.stack.tambah_riwayat("Mengumpulkan bukti")
        self.stack.tambah_riwayat("Memeriksa saksi")

        self.assertEqual(
            self.stack.hapus_riwayat(),
            "Memeriksa saksi"
        )

        self.assertEqual(
            self.stack.hapus_riwayat(),
            "Mengumpulkan bukti"
        )

        self.assertEqual(
            self.stack.hapus_riwayat(),
            "Memeriksa lokasi"
        )

    # 4. Menguji hapus saat Stack kosong
    def test_hapus_stack_kosong(self):
        hasil = self.stack.hapus_riwayat()

        self.assertIsNone(hasil)

    # 5. Menguji tampilan riwayat
    def test_tampilkan_riwayat(self):
        self.stack.tambah_riwayat("Memeriksa lokasi")
        self.stack.tambah_riwayat("Mengumpulkan bukti")

        hasil = StringIO()

        with redirect_stdout(hasil):
            self.stack.tampilkan_riwayat()

        self.assertIn("Memeriksa lokasi", hasil.getvalue())
        self.assertIn("Mengumpulkan bukti", hasil.getvalue())


if __name__ == "__main__":
    unittest.main()
