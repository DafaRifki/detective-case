
class SuspectModel:

    def __init__(self):
        # Dictionary data tersangka/terduga
        self.data_tersangka = {}

    # CREATE
    def tambah_tersangka(self, id_tersangka, nama,
                         identitas, keterangan, status):

        if id_tersangka in self.data_tersangka:
            print("ID sudah tersedia!")
            return False

        self.data_tersangka[id_tersangka] = {
            "nama": nama,
            "identitas": identitas,
            "keterangan": keterangan,
            "status": status
        }

        print("Data terduga berhasil ditambahkan.")
        return True

    # READ
    def tampilkan_tersangka(self):
        print("\n=== DATA TERDUGA ===")

        if not self.data_tersangka:
            print("Belum ada data terduga.")
            return

        for id_tersangka, data in self.data_tersangka.items():
            print("\nID:", id_tersangka)
            for key, value in data.items():
                print(f"{key}: {value}")

    # READ BY ID
    def cari_tersangka(self, id_tersangka):
        return self.data_tersangka.get(id_tersangka)

    # UPDATE
    def ubah_tersangka(self, id_tersangka, **data_baru):
        if id_tersangka not in self.data_tersangka:
            print("Data tidak ditemukan.")
            return False

        self.data_tersangka[id_tersangka].update(data_baru)
        print("Data berhasil diperbarui.")
        return True

    # DELETE
    def hapus_tersangka(self, id_tersangka):
        if id_tersangka not in self.data_tersangka:
            print("Data tidak ditemukan.")
            return False

        del self.data_tersangka[id_tersangka]
        print("Data berhasil dihapus.")
        return True
