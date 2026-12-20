
class EvidenceModel:

    def __init__(self):
        # Dictionary data barang bukti
        self.data_bukti = {}

    # CREATE
    def tambah_bukti(self, id_bukti, nama, jenis,
                     lokasi, keterangan):

        if id_bukti in self.data_bukti:
            print("ID bukti sudah tersedia!")
            return False

        self.data_bukti[id_bukti] = {
            "nama": nama,
            "jenis": jenis,
            "lokasi": lokasi,
            "keterangan": keterangan
        }

        print("Barang bukti berhasil ditambahkan.")
        return True

    # READ
    def tampilkan_bukti(self):
        print("\n=== DATA BARANG BUKTI ===")

        if not self.data_bukti:
            print("Belum ada barang bukti.")
            return

        for id_bukti, data in self.data_bukti.items():
            print("\nID Bukti:", id_bukti)
            for key, value in data.items():
                print(f"{key}: {value}")

    # READ BY ID
    def cari_bukti(self, id_bukti):
        return self.data_bukti.get(id_bukti)

    # UPDATE
    def ubah_bukti(self, id_bukti, **data_baru):
        if id_bukti not in self.data_bukti:
            print("Barang bukti tidak ditemukan.")
            return False

        self.data_bukti[id_bukti].update(data_baru)
        print("Barang bukti berhasil diperbarui.")
        return True

    # DELETE
    def hapus_bukti(self, id_bukti):
        if id_bukti not in self.data_bukti:
            print("Barang bukti tidak ditemukan.")
            return False

        del self.data_bukti[id_bukti]
        print("Barang bukti berhasil dihapus.")
        return True
