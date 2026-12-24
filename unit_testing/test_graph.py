
import unittest
from structures.graph import GraphInvestigasi


class TestGraphInvestigasi(unittest.TestCase):

    def setUp(self):
        # Membuat objek Graph
        self.investigasi = GraphInvestigasi()

        # Menambahkan data kasus kehilangan HP
        self.investigasi.tambah_node("K1", "Andi (Korban)")
        self.investigasi.tambah_node("S1", "Budi (Saksi)")
        self.investigasi.tambah_node("S2", "Citra (Saksi)")
        self.investigasi.tambah_node("T1", "Deni (Terlapor)")
        self.investigasi.tambah_node("L1", "Taman Kampus")
        self.investigasi.tambah_node("L2", "Kantin Kampus")
        self.investigasi.tambah_node("B1", "Rekaman CCTV")
        self.investigasi.tambah_node("B2", "Tas Hitam")

        # Menambahkan hubungan antar data
        self.investigasi.tambah_hubungan("K1", "L1", "Berada di")
        self.investigasi.tambah_hubungan("K1", "S1", "Bertemu")
        self.investigasi.tambah_hubungan("S1", "S2", "Mengenal")
        self.investigasi.tambah_hubungan("S2", "T1", "Melihat di sekitar")
        self.investigasi.tambah_hubungan("T1", "L1", "Berada di")
        self.investigasi.tambah_hubungan("L1", "B1", "Terdapat CCTV")
        self.investigasi.tambah_hubungan("T1", "B2", "Terlihat membawa")
        self.investigasi.tambah_hubungan("K1", "L2", "Membeli minuman")

    # Menguji penambahan node
    def test_tambah_node(self):
        self.assertIn("K1", self.investigasi.graph)
        self.assertEqual(
            self.investigasi.data["K1"],
            "Andi (Korban)"
        )

    # Menguji penambahan hubungan
    def test_tambah_hubungan(self):
        self.assertTrue(
            self.investigasi.tambah_hubungan(
                "K1", "S1", "Bertemu"
            )
        )

    # Menguji BFS
    def test_bfs(self):
        hasil = self.investigasi.bfs("K1")

        self.assertEqual(len(hasil), 8)
        self.assertEqual(hasil[0], "K1")
        self.assertIn("B1", hasil)

    # Menguji BFS dengan data tidak ditemukan
    def test_bfs_data_tidak_ditemukan(self):
        hasil = self.investigasi.bfs("X1")
        self.assertEqual(hasil, [])

    # Menguji DFS
    def test_dfs(self):
        hasil = self.investigasi.dfs("K1")

        self.assertEqual(len(hasil), 8)
        self.assertEqual(hasil[0], "K1")
        self.assertIn("T1", hasil)

    # Menguji DFS dengan data tidak ditemukan
    def test_dfs_data_tidak_ditemukan(self):
        hasil = self.investigasi.dfs("X1")
        self.assertEqual(hasil, [])

    # Menguji pencarian keterkaitan
    def test_cari_keterkaitan(self):
        hasil = self.investigasi.cari_keterkaitan(
            "K1", "B1"
        )

        self.assertEqual(hasil, ["K1", "L1", "B1"])

    # Menguji laporan investigasi
    def test_laporan(self):
        self.assertEqual(len(self.investigasi.graph), 8)


if __name__ == "__main__":
    unittest.main()
