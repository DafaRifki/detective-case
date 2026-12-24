from collections import deque


class GraphInvestigasi:
    def __init__(self):
        self.graph = {}
        self.data = {}

    # Menambahkan data investigasi
    def tambah_node(self, kode, nama):
        if kode not in self.graph:
            self.graph[kode] = []
            self.data[kode] = nama

    # Menambahkan hubungan antar data
    def tambah_hubungan(self, asal, tujuan, keterangan):
        if asal not in self.graph or tujuan not in self.graph:
            print("Data tidak ditemukan!")
            return False

        self.graph[asal].append((tujuan, keterangan))
        self.graph[tujuan].append((asal, keterangan))
        return True

    # Menampilkan seluruh hubungan
    def tampilkan_graph(self):
        print("\n=== GRAPH INVESTIGASI ===")

        for kode, hubungan in self.graph.items():
            print(f"\n{kode}: {self.data[kode]}")

            for tujuan, keterangan in hubungan:
                print(
                    f"  -> {self.data[tujuan]} "
                    f"({keterangan})"
                )

    # Breadth First Search
    def bfs(self, mulai):
        if mulai not in self.graph:
            return []

        dikunjungi = {mulai}
        antrian = deque([mulai])
        hasil = []

        while antrian:
            node = antrian.popleft()
            hasil.append(node)

            for tetangga, keterangan in self.graph[node]:
                if tetangga not in dikunjungi:
                    dikunjungi.add(tetangga)
                    antrian.append(tetangga)    

        return hasil

    # Depth First Search
    def dfs(self, mulai):
        if mulai not in self.graph:
            return []

        dikunjungi = set()
        hasil = []

        def telusuri(node):
            dikunjungi.add(node)
            hasil.append(node)

            for tetangga, keterangan in self.graph[node]:
                if tetangga not in dikunjungi:
                    telusuri(tetangga)

        telusuri(mulai)
        return hasil

    # Mencari keterkaitan antar data
    def cari_keterkaitan(self, asal, tujuan):
        if asal not in self.graph or tujuan not in self.graph:
            return None

        antrian = deque([(asal, [asal])])
        dikunjungi = {asal}

        while antrian:
            node, jalur = antrian.popleft()

            if node == tujuan:
                return jalur

            for tetangga, keterangan in self.graph[node]:
                if tetangga not in dikunjungi:
                    dikunjungi.add(tetangga)
                    antrian.append(
                        (tetangga, jalur + [tetangga])
                    )

        return None

    # Membuat laporan investigasi
    def laporan(self):
        total_node = len(self.graph)

        total_hubungan = sum(
            len(hubungan)
            for hubungan in self.graph.values()
        ) // 2

        print("\n=== LAPORAN INVESTIGASI ===")
        print("Jumlah data:", total_node)
        print("Jumlah hubungan:", total_hubungan)

        for kode, hubungan in self.graph.items():
            print(
                f"{self.data[kode]}: "
                f"{len(hubungan)} hubungan"
            )



from collections import deque

    # Breadth First Search (BFS)
    def bfs(self, mulai):
        if mulai not in self.graph:
            print("Data tidak ditemukan!")
            return []

        dikunjungi = {mulai}
        antrian = deque([mulai])
        hasil = []

        while antrian:
            node = antrian.popleft()
            hasil.append(node)

            for tetangga, hubungan in self.graph[node]:
                if tetangga not in dikunjungi:
                    dikunjungi.add(tetangga)
                    antrian.append(tetangga)

        return hasil

    # Depth First Search (DFS)
    def dfs(self, mulai):
        if mulai not in self.graph:
            print("Data tidak ditemukan!")
            return []

        dikunjungi = set()
        hasil = []

        def telusuri(node):
            dikunjungi.add(node)
            hasil.append(node)

            for tetangga, hubungan in self.graph[node]:
                if tetangga not in dikunjungi:
                    telusuri(tetangga)

        telusuri(mulai)
        return hasil
