import unittest

from models.case_model import CaseModel
from models.evidence_model import EvidenceModel
from models.suspect_model import SuspectModel
from models.witness_model import WitnessModel


class TestCrudModels(unittest.TestCase):

    def test_case_crud_and_duplicate_id(self):
        model = CaseModel()

        self.assertTrue(model.tambah_kasus("C1", "Kasus", "Kampus", "2026-12-24", "Deskripsi", "Aktif"))
        self.assertFalse(model.tambah_kasus("C1", "Duplikat", "Lain", "2026-12-25", "Duplikat", "Aktif"))
        self.assertTrue(model.ubah_kasus("C1", status="Selesai"))
        self.assertEqual(model.cari_kasus("C1")["status"], "Selesai")
        self.assertTrue(model.hapus_kasus("C1"))
        self.assertIsNone(model.cari_kasus("C1"))
        self.assertFalse(model.ubah_kasus("C1", status="Aktif"))
        self.assertFalse(model.hapus_kasus("C1"))

    def test_evidence_crud(self):
        model = EvidenceModel()

        self.assertTrue(model.tambah_bukti("B1", "CCTV", "Rekaman", "Kantin", "Ada"))
        self.assertTrue(model.ubah_bukti("B1", keterangan="Diperiksa"))
        self.assertEqual(model.cari_bukti("B1")["keterangan"], "Diperiksa")
        self.assertTrue(model.hapus_bukti("B1"))
        self.assertIsNone(model.cari_bukti("B1"))

    def test_suspect_crud(self):
        model = SuspectModel()

        self.assertTrue(model.tambah_tersangka("T1", "Deni", "Mahasiswa", "Dilihat", "Tersangka"))
        self.assertTrue(model.ubah_tersangka("T1", status="Bersih"))
        self.assertEqual(model.cari_tersangka("T1")["status"], "Bersih")
        self.assertTrue(model.hapus_tersangka("T1"))
        self.assertIsNone(model.cari_tersangka("T1"))

    def test_witness_crud(self):
        model = WitnessModel()

        self.assertTrue(model.tambah_saksi("S1", "Budi", "123", "Kantin", "Melihat"))
        self.assertTrue(model.ubah_saksi("S1", keterangan="Sudah diperiksa"))
        self.assertEqual(model.cari_saksi("S1")["keterangan"], "Sudah diperiksa")
        self.assertTrue(model.hapus_saksi("S1"))
        self.assertIsNone(model.cari_saksi("S1"))


if __name__ == "__main__":
    unittest.main()
