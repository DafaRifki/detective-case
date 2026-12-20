import unittest
import sys
import os
from io import StringIO
from contextlib import redirect_stdout

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from structures.linked_list import LinkedList


class TestLinkedList(unittest.TestCase):

    def setUp(self):
        self.data = LinkedList()

    # Menguji kondisi awal Linked List
    def test_head_kosong_saat_awal(self):
        self.assertIsNone(self.data.head)

    # Menguji penambahan satu kronologi
    def test_tambah_satu_kronologi(self):
        self.data.tambah_kronologi(
            "08:00",
            "Korban ditemukan"
        )

        self.assertEqual(self.data.head.waktu, "08:00")
        self.assertEqual(
            self.data.head.kejadian,
            "Korban ditemukan"
        )

    # Menguji penambahan beberapa kronologi
    def test_tambah_beberapa_kronologi(self):
        self.data.tambah_kronologi(
            "08:00", "Korban ditemukan"
        )

        self.data.tambah_kronologi(
            "09:00", "Polisi datang"
        )

        self.data.tambah_kronologi(
            "10:00", "Barang bukti ditemukan"
        )

        temp = self.data.head

        self.assertEqual(temp.waktu, "08:00")
        temp = temp.next

        self.assertEqual(temp.waktu, "09:00")
        temp = temp.next

        self.assertEqual(temp.waktu, "10:00")

    # Menguji tampilan saat data kosong
    def test_tampilkan_kronologi_kosong(self):
        hasil = StringIO()

        with redirect_stdout(hasil):
            self.data.tampilkan_kronologi()

        self.assertIn(
            "Belum ada kronologi.",
            hasil.getvalue()
        )

    # Menguji tampilan saat data terisi
    def test_tampilkan_kronologi_berisi_data(self):
        self.data.tambah_kronologi(
            "08:00", "Korban ditemukan"
        )

        hasil = StringIO()

        with redirect_stdout(hasil):
            self.data.tampilkan_kronologi()

        self.assertIn("Korban ditemukan", hasil.getvalue())


if __name__ == "__main__":
    unittest.main()