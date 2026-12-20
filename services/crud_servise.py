
class CrudService:

    def __init__(
        self,
        model,
        storage,
        section,
        attribute,
        add_method,
        show_method,
        search_method,
        update_method,
        delete_method
    ):

        self.model = model
        self.storage = storage
        self.section = section

        # Memuat data dari JSON
        data_awal = storage.load_section(section)

        # Mengisi Dictionary pada model
        if isinstance(data_awal, dict):
            setattr(model, attribute, data_awal)

        self.attribute = attribute

        self.add_method = add_method
        self.show_method = show_method
        self.search_method = search_method
        self.update_method = update_method
        self.delete_method = delete_method

    # Menyimpan perubahan ke JSON
    def simpan(self):
        data = getattr(self.model, self.attribute)

        self.storage.save_section(
            self.section,
            data
        )

    # CREATE
    def tambah(self, *args):
        method = getattr(self.model, self.add_method)

        hasil = method(*args)

        if hasil:
            self.simpan()

        return hasil

    # READ
    def tampilkan(self):
        method = getattr(self.model, self.show_method)
        method()

    # READ BY ID
    def cari(self, id_data):
        method = getattr(self.model, self.search_method)

        return method(id_data)

    # UPDATE
    def ubah(self, id_data, **data_baru):
        method = getattr(self.model, self.update_method)

        hasil = method(id_data, **data_baru)

        if hasil:
            self.simpan()

        return hasil

    # DELETE
    def hapus(self, id_data):
        method = getattr(self.model, self.delete_method)

        hasil = method(id_data)

        if hasil:
            self.simpan()

        return hasil