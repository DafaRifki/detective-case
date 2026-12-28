import io
import json
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path

# Pastikan folder proyek (detective-case) ada di sys.path
PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from models import CaseModel, EvidenceModel, SuspectModel, WitnessModel


class TestCaseModel(unittest.TestCase):
    def setUp(self):
        self.model = CaseModel()

    def test_tambah_dan_cari_kasus(self):
        ok = self.model.tambah_kasus(
            "K001",
            "Kehilangan HP di Area Kampus",
            "Kantin Kampus",
            "2026-12-20",
            "Laporan kehilangan HP setelah beraktivitas di kantin.",
            "Dalam Investigasi",
        )
        self.assertTrue(ok)
        hasil = self.model.cari_kasus("K001")
        self.assertIsNotNone(hasil)
        self.assertEqual(hasil["nama"], "Kehilangan HP di Area Kampus")
        self.assertEqual(hasil["status"], "Dalam Investigasi")

    def test_tambah_kasus_duplikat_gagal(self):
        self.model.tambah_kasus("K001", "Kasus A", "Lokasi A", "2026-12-20", "Desc", "Open")
        duplikat = self.model.tambah_kasus("K001", "Kasus B", "Lokasi B", "2026-12-21", "Desc2", "Open")
        self.assertFalse(duplikat)
        self.assertEqual(self.model.cari_kasus("K001")["nama"], "Kasus A")

    def test_cari_kasus_tidak_ditemukan(self):
        self.assertIsNone(self.model.cari_kasus("K999"))

    def test_ubah_kasus(self):
        self.model.tambah_kasus("K001", "Kasus A", "Lokasi A", "2026-12-20", "Desc", "Open")
        self.assertTrue(self.model.ubah_kasus("K001", status="Selesai", lokasi="Lab"))
        self.assertEqual(self.model.cari_kasus("K001")["status"], "Selesai")
        self.assertEqual(self.model.cari_kasus("K001")["lokasi"], "Lab")
        self.assertFalse(self.model.ubah_kasus("K999", status="Selesai"))

    def test_hapus_kasus(self):
        self.model.tambah_kasus("K001", "Kasus A", "Lokasi A", "2026-12-20", "Desc", "Open")
        self.assertTrue(self.model.hapus_kasus("K001"))
        self.assertIsNone(self.model.cari_kasus("K001"))
        self.assertFalse(self.model.hapus_kasus("K001"))

    def test_tampilkan_kasus_kosong_dan_berisi(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.model.tampilkan_kasus()
        self.assertIn("Belum ada data kasus.", buf.getvalue())

        self.model.tambah_kasus("K001", "Kasus A", "Kantin", "2026-12-20", "Desc", "Open")
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.model.tampilkan_kasus()
        output = buf.getvalue()
        self.assertIn("K001", output)
        self.assertIn("Kasus A", output)


class TestEvidenceModel(unittest.TestCase):
    def setUp(self):
        self.model = EvidenceModel()

    def test_tambah_dan_cari_bukti(self):
        ok = self.model.tambah_bukti("BB001", "Rekaman CCTV", "Digital", "Kantin", "Belum diperiksa")
        self.assertTrue(ok)
        bukti = self.model.cari_bukti("BB001")
        self.assertEqual(bukti["nama"], "Rekaman CCTV")
        self.assertEqual(bukti["jenis"], "Digital")

    def test_tambah_bukti_duplikat_gagal(self):
        self.model.tambah_bukti("BB001", "CCTV", "Digital", "Kantin", "Ket 1")
        self.assertFalse(self.model.tambah_bukti("BB001", "Sidik Jari", "Fisik", "Meja", "Ket 2"))

    def test_ubah_dan_hapus_bukti(self):
        self.model.tambah_bukti("BB001", "CCTV", "Digital", "Kantin", "Belum diperiksa")
        self.assertTrue(self.model.ubah_bukti("BB001", keterangan="Sudah diperiksa"))
        self.assertEqual(self.model.cari_bukti("BB001")["keterangan"], "Sudah diperiksa")
        self.assertFalse(self.model.ubah_bukti("BB999", keterangan="X"))

        self.assertTrue(self.model.hapus_bukti("BB001"))
        self.assertIsNone(self.model.cari_bukti("BB001"))
        self.assertFalse(self.model.hapus_bukti("BB001"))

    def test_tampilkan_bukti_kosong_dan_berisi(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.model.tampilkan_bukti()
        self.assertIn("Belum ada barang bukti.", buf.getvalue())

        self.model.tambah_bukti("BB001", "CCTV", "Digital", "Kantin", "Ket")
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.model.tampilkan_bukti()
        self.assertIn("BB001", buf.getvalue())


class TestSuspectModel(unittest.TestCase):
    def setUp(self):
        self.model = SuspectModel()

    def test_tambah_dan_cari_tersangka(self):
        ok = self.model.tambah_tersangka("T001", "Rian", "NIM-001", "Terlihat di kantin", "Terduga")
        self.assertTrue(ok)
        data = self.model.cari_tersangka("T001")
        self.assertEqual(data["nama"], "Rian")
        self.assertEqual(data["status"], "Terduga")

    def test_tambah_tersangka_duplikat_gagal(self):
        self.model.tambah_tersangka("T001", "Rian", "ID1", "Ket1", "Terduga")
        self.assertFalse(self.model.tambah_tersangka("T001", "Rian2", "ID2", "Ket2", "Bebas"))

    def test_ubah_dan_hapus_tersangka(self):
        self.model.tambah_tersangka("T001", "Rian", "ID1", "Ket1", "Terduga")
        self.assertTrue(self.model.ubah_tersangka("T001", status="Diperiksa"))
        self.assertEqual(self.model.cari_tersangka("T001")["status"], "Diperiksa")
        self.assertFalse(self.model.ubah_tersangka("T999", status="Bebas"))

        self.assertTrue(self.model.hapus_tersangka("T001"))
        self.assertIsNone(self.model.cari_tersangka("T001"))
        self.assertFalse(self.model.hapus_tersangka("T001"))

    def test_tampilkan_tersangka_kosong_dan_berisi(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.model.tampilkan_tersangka()
        self.assertIn("Belum ada data terduga.", buf.getvalue())

        self.model.tambah_tersangka("T001", "Rian", "ID1", "Ket1", "Terduga")
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.model.tampilkan_tersangka()
        self.assertIn("T001", buf.getvalue())


class TestWitnessModel(unittest.TestCase):
    def setUp(self):
        self.model = WitnessModel()

    def test_tambah_dan_cari_saksi(self):
        ok = self.model.tambah_saksi("S001", "Budi", "12345678", "Kantin Kampus", "Teman Andi")
        self.assertTrue(ok)
        data = self.model.cari_saksi("S001")
        self.assertEqual(data["nama"], "Budi")
        self.assertEqual(data["nim"], "12345678")

    def test_tambah_saksi_duplikat_gagal(self):
        self.model.tambah_saksi("S001", "Budi", "123", "Kantin", "Ket")
        self.assertFalse(self.model.tambah_saksi("S001", "Rina", "456", "Kantin", "Ket"))

    def test_ubah_dan_hapus_saksi(self):
        self.model.tambah_saksi("S001", "Budi", "123", "Kantin", "Ket awal")
        self.assertTrue(self.model.ubah_saksi("S001", keterangan="Sudah dimintai keterangan"))
        self.assertEqual(self.model.cari_saksi("S001")["keterangan"], "Sudah dimintai keterangan")
        self.assertFalse(self.model.ubah_saksi("S999", keterangan="X"))

        self.assertTrue(self.model.hapus_saksi("S001"))
        self.assertIsNone(self.model.cari_saksi("S001"))
        self.assertFalse(self.model.hapus_saksi("S001"))

    def test_tampilkan_saksi_kosong_dan_berisi(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.model.tampilkan_saksi()
        self.assertIn("Belum ada data saksi.", buf.getvalue())

        self.model.tambah_saksi("S001", "Budi", "123", "Kantin", "Ket")
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.model.tampilkan_saksi()
        self.assertIn("S001", buf.getvalue())


class TestDummyDataIntegration(unittest.TestCase):
    def test_muat_data_dummy_ke_model(self):
        dummy_path = PROJECT_ROOT / "data" / "data_dummy.json"
        if not dummy_path.exists():
            self.skipTest("data_dummy.json tidak ditemukan")

        payload = json.loads(dummy_path.read_text(encoding="utf-8"))

        case_model = CaseModel()
        kasus = payload["kasus"]
        self.assertTrue(
            case_model.tambah_kasus(
                kasus["id_kasus"],
                kasus["nama_kasus"],
                kasus["lokasi"],
                kasus["tanggal_laporan"],
                kasus["deskripsi"],
                kasus["status"],
            )
        )
        self.assertEqual(case_model.cari_kasus("K001")["nama"], "Kehilangan HP di Area Kampus")

        evidence_model = EvidenceModel()
        for item in payload["barang_bukti"]:
            self.assertTrue(
                evidence_model.tambah_bukti(
                    item["id_bukti"],
                    item["nama"],
                    item.get("jenis", "Umum"),
                    kasus["lokasi"],
                    item["keterangan"],
                )
            )
        self.assertEqual(len(evidence_model.data_bukti), len(payload["barang_bukti"]))

        witness_model = WitnessModel()
        for s in payload["saksi"]:
            self.assertTrue(
                witness_model.tambah_saksi(
                    s["id_saksi"],
                    s["nama"],
                    payload["pelapor"]["nim"],
                    kasus["lokasi"],
                    s["keterangan"],
                )
            )
        self.assertEqual(len(witness_model.data_saksi), len(payload["saksi"]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
