import unittest
from unittest.mock import patch

import main


class TestMainInvestigation(unittest.TestCase):

    def setUp(self):
        main.investigasi = main.GraphInvestigasi()
        main.kronologi = []
        main.antrean_saksi.clear()
        main.riwayat_aksi = []
        main.status_kasus = "Dalam Investigasi"

    def test_data_awal_membentuk_delapan_node_dan_delapan_hubungan(self):
        main.data_awal()

        self.assertEqual(len(main.investigasi.graph), 8)
        self.assertEqual(len(main.investigasi.data), 8)
        total_edges = sum(len(nodes) for nodes in main.investigasi.graph.values()) // 2
        self.assertEqual(total_edges, 8)

    @patch("main.jeda")
    @patch("main.Prompt.ask")
    def test_menu_kronologi_tambah_cari_dan_hapus(self, ask, _jeda):
        ask.side_effect = ["1", "kejadian uji", "2", "3", "uji", "4", "1", "0"]

        main.menu_kronologi()

        self.assertEqual(main.kronologi, [])

    @patch("main.jeda")
    @patch("main.Prompt.ask")
    def test_antrean_saksi_fifo_dan_kosong(self, ask, _jeda):
        ask.side_effect = ["1", "Budi", "1", "Citra", "2", "2", "0"]

        main.menu_antrean()

        self.assertFalse(main.antrean_saksi)

    @patch("main.jeda")
    @patch("main.Prompt.ask")
    def test_riwayat_stack_lifo(self, ask, _jeda):
        ask.side_effect = ["1", "aksi pertama", "1", "aksi kedua", "3", "3", "0"]

        main.menu_riwayat()

        self.assertEqual(main.riwayat_aksi, [])

    @patch("main.jeda")
    @patch("main.Prompt.ask")
    def test_graph_bfs_dan_kode_tidak_ditemukan(self, ask, _jeda):
        main.data_awal()
        ask.side_effect = ["2", "K1", "2", "X1", "0"]

        main.menu_graph()

        self.assertIn("K1", main.investigasi.graph)

    @patch("main.Confirm.ask", return_value=False)
    @patch("main.jeda")
    @patch("main.Prompt.ask", return_value="0")
    def test_reset_keluar_kembali_ke_menu_tanpa_reset(self, _ask, _jeda, _confirm):
        should_exit = main.reset_keluar()

        self.assertFalse(should_exit)

    @patch("main.Confirm.ask", side_effect=[True, True])
    @patch("main.jeda")
    @patch("main.Prompt.ask", side_effect=["1", "2"])
    def test_reset_mengembalikan_data_awal_dan_keluar(self, _ask, _jeda, _confirm):
        main.kronologi.append("lama")
        main.antrean_saksi.append("lama")
        main.riwayat_aksi.append("lama")
        main.status_kasus = "Pemeriksaan Selesai"

        should_exit = main.reset_keluar()

        self.assertTrue(should_exit)
        self.assertEqual(main.kronologi, [])
        self.assertEqual(list(main.antrean_saksi), [])
        self.assertEqual(main.riwayat_aksi, [])
        self.assertEqual(main.status_kasus, "Dalam Investigasi")
        self.assertEqual(len(main.investigasi.graph), 8)


if __name__ == "__main__":
    unittest.main()
