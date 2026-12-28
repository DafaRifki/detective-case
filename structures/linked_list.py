# LINKED LIST - KRONOLOGI KASUS DETEKTIF

class Node:
    def __init__(self, waktu, kejadian):
        self.waktu = waktu
        self.kejadian = kejadian
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # Menambahkan kronologi
    def tambah_kronologi(self, waktu, kejadian):
        baru = Node(waktu, kejadian)

        if self.head is None:
            self.head = baru
        else:
            temp = self.head

            while temp.next is not None:
                temp = temp.next

            temp.next = baru

        print("Kronologi berhasil ditambahkan!")

    # Menampilkan kronologi
    def tampilkan_kronologi(self):
        print("\n=== KRONOLOGI KASUS ===")

        temp = self.head

        if temp is None:
            print("Belum ada kronologi.")
            return

        nomor = 1

        while temp is not None:
            print(f"\nKejadian ke-{nomor}")
            print("Waktu:", temp.waktu)
            print("Keterangan:", temp.kejadian)

            temp = temp.next
            nomor += 1
# LINKED LIST - KRONOLOGI KASUS DETEKTIF

class Node:
    def __init__(self, waktu, kejadian):
        self.waktu = waktu
        self.kejadian = kejadian
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # Menambahkan kronologi
    def tambah_kronologi(self, waktu, kejadian):
        baru = Node(waktu, kejadian)

        if self.head is None:
            self.head = baru
        else:
            temp = self.head

            while temp.next is not None:
                temp = temp.next

            temp.next = baru

        print("Kronologi berhasil ditambahkan!")

    # Menampilkan kronologi
    def tampilkan_kronologi(self):
        print("\n=== KRONOLOGI KASUS ===")

        temp = self.head

        if temp is None:
            print("Belum ada kronologi.")
            return

        nomor = 1

        while temp is not None:
            print(f"\nKejadian ke-{nomor}")
            print("Waktu:", temp.waktu)
            print("Keterangan:", temp.kejadian)

            temp = temp.next
            nomor += 1