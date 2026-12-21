import importlib.util
import io
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


def _load_module(module_name: str, file_path: Path):
    spec = importlib.util.spec_from_file_location(module_name, str(file_path))
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    return module


services_dir = PROJECT_ROOT / "services"
storage_mod = _load_module("services.strorage_service", services_dir / "strorage_service.py")
crud_mod = _load_module("services.crud_servise", services_dir / "crud_servise.py")

StorageService = storage_mod.StorageService
CrudService = crud_mod.CrudService

try:
    from models import CaseModel, EvidenceModel, SuspectModel, WitnessModel
except ModuleNotFoundError:
    class _BaseStubModel:
        def __init__(self, attr_name, id_key, label):
            self.attr_name = attr_name
            self.id_key = id_key
            self.label = label
            setattr(self, attr_name, {})

        def _store(self):
            return getattr(self, self.attr_name)

        def _add(self, item_id, payload):
            store = self._store()
            if item_id in store:
                return False
            store[item_id] = payload
            return True

        def _search(self, item_id):
            return self._store().get(item_id)

        def _update(self, item_id, **data_baru):
            store = self._store()
            if item_id not in store:
                return False
            store[item_id].update(data_baru)
            return True

        def _delete(self, item_id):
            store = self._store()
            if item_id not in store:
                return False
            del store[item_id]
            return True

        def _show(self):
            store = self._store()
            if not store:
                print(f"Belum ada data {self.label}.")
                return
            for k, v in store.items():
                print(k, v)

    class CaseModel(_BaseStubModel):
        def __init__(self):
            super().__init__("data_kasus", "id_kasus", "kasus")

        def tambah_kasus(self, id_kasus, nama, lokasi, tanggal, deskripsi, status):
            return self._add(id_kasus, {"nama": nama, "lokasi": lokasi, "tanggal": tanggal, "deskripsi": deskripsi, "status": status})

        def cari_kasus(self, id_kasus):
            return self._search(id_kasus)

        def ubah_kasus(self, id_kasus, **data_baru):
            return self._update(id_kasus, **data_baru)

        def hapus_kasus(self, id_kasus):
            return self._delete(id_kasus)

        def tampilkan_kasus(self):
            self._show()

    class EvidenceModel(_BaseStubModel):
        def __init__(self):
            super().__init__("data_bukti", "id_bukti", "barang bukti")

        def tambah_bukti(self, id_bukti, nama, jenis, lokasi, keterangan):
            return self._add(id_bukti, {"nama": nama, "jenis": jenis, "lokasi": lokasi, "keterangan": keterangan})

        def cari_bukti(self, id_bukti):
            return self._search(id_bukti)

        def ubah_bukti(self, id_bukti, **data_baru):
            return self._update(id_bukti, **data_baru)

        def hapus_bukti(self, id_bukti):
            return self._delete(id_bukti)

        def tampilkan_bukti(self):
            self._show()

    class SuspectModel(_BaseStubModel):
        def __init__(self):
            super().__init__("data_terduga", "id_terduga", "terduga")

        def tambah_tersangka(self, id_t, nama, identitas, keterangan, status):
            return self._add(id_t, {"nama": nama, "identitas": identitas, "keterangan": keterangan, "status": status})

        def cari_tersangka(self, id_t):
            return self._search(id_t)

        def ubah_tersangka(self, id_t, **data_baru):
            return self._update(id_t, **data_baru)

        def hapus_tersangka(self, id_t):
            return self._delete(id_t)

        def tampilkan_tersangka(self):
            self._show()

    class WitnessModel(_BaseStubModel):
        def __init__(self):
            super().__init__("data_saksi", "id_saksi", "saksi")

        def tambah_saksi(self, id_s, nama, nim, lokasi, keterangan):
            return self._add(id_s, {"nama": nama, "nim": nim, "lokasi": lokasi, "keterangan": keterangan})

        def cari_saksi(self, id_s):
            return self._search(id_s)

        def ubah_saksi(self, id_s, **data_baru):
            return self._update(id_s, **data_baru)

        def hapus_saksi(self, id_s):
            return self._delete(id_s)

        def tampilkan_saksi(self):
            self._show()


class TestStorageService(unittest.TestCase):
    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.json_path = Path(self.tmp_dir.name) / "nested" / "db.json"
        self.storage = StorageService(str(self.json_path))

    def tearDown(self):
        self.tmp_dir.cleanup()

    def test_load_data_file_belum_ada(self):
        self.assertEqual(self.storage.load_data(), {})

    def test_load_data_json_tidak_valid(self):
        self.json_path.parent.mkdir(parents=True, exist_ok=True)
        self.json_path.write_text("{rusak json", encoding="utf-8")

        buf = io.StringIO()
        with redirect_stdout(buf):
            data = self.storage.load_data()

        self.assertEqual(data, {})
        self.assertIn("Format JSON tidak valid.", buf.getvalue())

    def test_save_dan_load_data(self):
        payload = {"kasus": {"K001": {"nama": "Kasus Uji"}}}
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.storage.save_data(payload)

        self.assertTrue(self.json_path.exists())
        self.assertIn("Data berhasil disimpan.", buf.getvalue())
        self.assertEqual(self.storage.load_data(), payload)

    def test_save_dan_load_section(self):
        self.storage.save_section("kasus", {"K001": {"nama": "Kasus 1"}})
        self.storage.save_section("bukti", {"B001": {"nama": "CCTV"}})

        self.assertEqual(self.storage.load_section("kasus"), {"K001": {"nama": "Kasus 1"}})
        self.assertEqual(self.storage.load_section("bukti"), {"B001": {"nama": "CCTV"}})
        self.assertEqual(self.storage.load_section("tidak_ada"), {})


class TestCrudServiceWithModels(unittest.TestCase):
    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.json_path = Path(self.tmp_dir.name) / "store.json"
        self.storage = StorageService(str(self.json_path))

        self.case_model = CaseModel()
        self.case_service = CrudService(
            model=self.case_model,
            storage=self.storage,
            section="kasus",
            attribute="data_kasus",
            add_method="tambah_kasus",
            show_method="tampilkan_kasus",
            search_method="cari_kasus",
            update_method="ubah_kasus",
            delete_method="hapus_kasus",
        )

    def tearDown(self):
        self.tmp_dir.cleanup()

    def test_init_memuat_data_awal_ke_model(self):
        self.storage.save_section(
            "kasus",
            {
                "K001": {
                    "nama": "Kasus Awal",
                    "lokasi": "Perpustakaan",
                    "tanggal": "2026-12-20",
                    "deskripsi": "Data dari file",
                    "status": "Open",
                }
            },
        )
        model_baru = CaseModel()
        service_baru = CrudService(
            model=model_baru,
            storage=self.storage,
            section="kasus",
            attribute="data_kasus",
            add_method="tambah_kasus",
            show_method="tampilkan_kasus",
            search_method="cari_kasus",
            update_method="ubah_kasus",
            delete_method="hapus_kasus",
        )
        self.assertIsNotNone(service_baru.cari("K001"))
        self.assertEqual(service_baru.cari("K001")["nama"], "Kasus Awal")

    def test_crud_lengkap_dan_persistensi_json(self):
        ok = self.case_service.tambah(
            "K002", "Kehilangan Laptop", "Lab", "2026-12-20", "Desc", "Open"
        )
        self.assertTrue(ok)
        self.assertIn("K002", self.storage.load_section("kasus"))

        dup = self.case_service.tambah(
            "K002", "Duplikat", "Lab", "2026-12-20", "Desc", "Open"
        )
        self.assertFalse(dup)
        self.assertEqual(self.case_service.cari("K002")["nama"], "Kehilangan Laptop")

        buf = io.StringIO()
        with redirect_stdout(buf):
            self.case_service.tampilkan()
        self.assertIn("K002", buf.getvalue())

        updated = self.case_service.ubah("K002", status="Selesai")
        self.assertTrue(updated)
        self.assertEqual(self.storage.load_section("kasus")["K002"]["status"], "Selesai")
        self.assertFalse(self.case_service.ubah("K999", status="Selesai"))

        deleted = self.case_service.hapus("K002")
        self.assertTrue(deleted)
        self.assertNotIn("K002", self.storage.load_section("kasus"))
        self.assertFalse(self.case_service.hapus("K002"))

    def test_crud_service_untuk_evidence_suspect_witness(self):
        ev_service = CrudService(
            EvidenceModel(),
            self.storage,
            "bukti",
            "data_bukti",
            "tambah_bukti",
            "tampilkan_bukti",
            "cari_bukti",
            "ubah_bukti",
            "hapus_bukti",
        )
        self.assertTrue(ev_service.tambah("BB1", "CCTV", "Digital", "Lobby", "OK"))
        self.assertEqual(self.storage.load_section("bukti")["BB1"]["nama"], "CCTV")

        su_service = CrudService(
            SuspectModel(),
            self.storage,
            "terduga",
            "data_terduga",
            "tambah_tersangka",
            "tampilkan_tersangka",
            "cari_tersangka",
            "ubah_tersangka",
            "hapus_tersangka",
        )
        self.assertTrue(su_service.tambah("T1", "Rian", "ID1", "Ket", "Terduga"))
        self.assertEqual(self.storage.load_section("terduga")["T1"]["nama"], "Rian")

        wi_service = CrudService(
            WitnessModel(),
            self.storage,
            "saksi",
            "data_saksi",
            "tambah_saksi",
            "tampilkan_saksi",
            "cari_saksi",
            "ubah_saksi",
            "hapus_saksi",
        )
        self.assertTrue(wi_service.tambah("S1", "Budi", "NIM1", "Lobby", "Ket"))
        self.assertEqual(self.storage.load_section("saksi")["S1"]["nama"], "Budi")


if __name__ == "__main__":
    unittest.main(verbosity=2)