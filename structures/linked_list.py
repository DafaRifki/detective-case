<<<<<<< Updated upstream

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


# PROGRAM LINKED LIST

kronologi = LinkedList()

while True:
    print("\n=== MENU KRONOLOGI DETEKTIF ===")
    print("1. Tambah Kronologi")
    print("2. Lihat Kronologi")
    print("3. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        waktu = input("Masukkan waktu: ")
        kejadian = input("Masukkan kejadian: ")

        kronologi.tambah_kronologi(waktu, kejadian)

    elif pilihan == "2":
        kronologi.tampilkan_kronologi()

    elif pilihan == "3":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak tersedia!")
=======
>>>>>>> Stashed changes
