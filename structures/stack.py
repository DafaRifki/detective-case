
class Node:
    def __init__(self, aktivitas):
        self.aktivitas = aktivitas
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    # Menambahkan riwayat investigasi
    def tambah_riwayat(self, aktivitas):
        baru = Node(aktivitas)

        baru.next = self.top
        self.top = baru

        print("Riwayat berhasil ditambahkan!")

    # Menghapus riwayat paling atas
    def hapus_riwayat(self):
        if self.top is None:
            print("Riwayat investigasi kosong.")
            return None

        aktivitas = self.top.aktivitas
        self.top = self.top.next

        print("Riwayat dihapus:", aktivitas)
        return aktivitas

    # Menampilkan seluruh riwayat
    def tampilkan_riwayat(self):
        print("\n=== RIWAYAT INVESTIGASI ===")

        temp = self.top

        if temp is None:
            print("Belum ada riwayat investigasi.")
            return

        nomor = 1

        while temp is not None:
            print(f"{nomor}. {temp.aktivitas}")
            temp = temp.next
            nomor += 1
