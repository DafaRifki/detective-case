
import json
import os


class StorageService:

    def __init__(self, file_path):
        self.file_path = file_path

    # Membaca data JSON
    def load_data(self):
        if not os.path.exists(self.file_path):
            return {}

        try:
            with open(
                self.file_path,
                "r",
                encoding="utf-8"
            ) as file:
                return json.load(file)

        except json.JSONDecodeError:
            print("Format JSON tidak valid.")
            return {}

    # Menyimpan seluruh data JSON
    def save_data(self, data):
        folder = os.path.dirname(self.file_path)

        if folder:
            os.makedirs(folder, exist_ok=True)

        with open(
            self.file_path,
            "w",
            encoding="utf-8"
        ) as file:
            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )

        print("Data berhasil disimpan.")

    # Menyimpan data berdasarkan kategori
    def save_section(self, section, data_baru):
        data = self.load_data()
        data[section] = data_baru
        self.save_data(data)

    # Mengambil data berdasarkan kategori
    def load_section(self, section):
        data = self.load_data()
        return data.get(section, {})