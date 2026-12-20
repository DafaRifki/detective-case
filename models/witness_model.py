
class WitnessModel:

    def __init__(self):
        # Dictionary data saksi
        self.data_saksi = {}

    # CREATE
    def tambah_saksi(self, id_saksi, nama, nim,
                     lokasi, keterangan):

        if id_saksi in self.data_saksi:
            print("ID saksi sudah tersedia!")
            return False

        self.data_saksi[id_saksi] = {
            "nama": nama,
            "nim": nim,
            "lokasi": lokasi,
            "keterangan": keterangan
        }

        print("Data saksi berhasil ditambahkan.")
        return True

    # READ
    def tampilkan_saksi(self):
        print("\n=== DATA SAKSI ===")

        if not self.data_saksi:
            print("Belum ada data saksi.")
            return

        for id_saksi, data in self.data_saksi.items():
            print("\nID Saksi:", id_saksi)
            for key, value in data.items():
                print(f"{key}: {value}")

    # READ BY ID
    def cari_saksi(self, id_saksi):
        return self.data_saksi.get(id_saksi)

    # UPDATE
    def ubah_saksi(self, id_saksi, **data_baru):
        if id_saksi not in self.data_saksi:
            print("Saksi tidak ditemukan.")
            return False

        self.data_saksi[id_saksi].update(data_baru)
        print("Data saksi berhasil diperbarui.")
        return True

    # DELETE
    def hapus_saksi(self, id_saksi):
        if id_saksi not in self.data_saksi:
            print("Saksi tidak ditemukan.")
            return False

        del self.data_saksi[id_saksi]
        print("Data saksi berhasil dihapus.")
        return True
