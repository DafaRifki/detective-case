
class Node:
    def __init__(self, nama):
        self.nama = nama
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    # Menambahkan saksi ke antrean
    def tambah_saksi(self, nama):
        baru = Node(nama)

        if self.rear is None:
            self.front = baru
            self.rear = baru
        else:
            self.rear.next = baru
            self.rear = baru

        print("Saksi berhasil ditambahkan!")

    # Memanggil saksi pertama
    def panggil_saksi(self):
        if self.front is None:
            print("Antrean saksi kosong.")
            return None

        nama = self.front.nama
        self.front = self.front.next

        if self.front is None:
            self.rear = None

        print("Saksi dipanggil:", nama)
        return nama

    # Menampilkan seluruh antrean
    def tampilkan_saksi(self):
        print("\n=== ANTREAN SAKSI ===")

        temp = self.front

        if temp is None:
            print("Belum ada saksi dalam antrean.")
            return

        nomor = 1

        while temp is not None:
            print(f"{nomor}. {temp.nama}")
            temp = temp.next
            nomor += 1
