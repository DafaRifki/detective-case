
class CaseModel:

    def __init__(self):
        # Dictionary data kasus
        self.data_kasus = {}

    # CREATE
    def tambah_kasus(self, id_kasus, nama, lokasi,
                     tanggal, deskripsi, status):

        if id_kasus in self.data_kasus:
            print("ID kasus sudah tersedia!")
            return False

        self.data_kasus[id_kasus] = {
            "nama": nama,
            "lokasi": lokasi,
            "tanggal": tanggal,
            "deskripsi": deskripsi,
            "status": status
        }

        print("Data kasus berhasil ditambahkan.")
        return True

    # READ
    def tampilkan_kasus(self):
        print("\n=== DATA KASUS ===")

        if not self.data_kasus:
            print("Belum ada data kasus.")
            return

        for id_kasus, data in self.data_kasus.items():
            print("\nID Kasus:", id_kasus)
            for key, value in data.items():
                print(f"{key}: {value}")

    # READ BY ID
    def cari_kasus(self, id_kasus):
        return self.data_kasus.get(id_kasus)

    # UPDATE
    def ubah_kasus(self, id_kasus, **data_baru):
        if id_kasus not in self.data_kasus:
            print("Kasus tidak ditemukan.")
            return False

        self.data_kasus[id_kasus].update(data_baru)
        print("Data kasus berhasil diperbarui.")
        return True

    # DELETE
    def hapus_kasus(self, id_kasus):
        if id_kasus not in self.data_kasus:
            print("Kasus tidak ditemukan.")
            return False

        del self.data_kasus[id_kasus]
        print("Data kasus berhasil dihapus.")
        return True
