
from collections import deque

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, Confirm

from structures.graph import GraphInvestigasi


console = Console()

# =====================================
# DATA DAN STATUS INVESTIGASI
# =====================================

investigasi = GraphInvestigasi()
kronologi = []
antrean_saksi = deque()
riwayat_aksi = []
status_kasus = "Dalam Investigasi"


def data_awal():
    data = {
        "K1": "Andi (Korban)",
        "S1": "Budi (Saksi)",
        "S2": "Citra (Saksi)",
        "T1": "Deni (Terlapor)",
        "L1": "Taman Kampus",
        "L2": "Kantin Kampus",
        "B1": "Rekaman CCTV",
        "B2": "Tas Hitam"
    }

    hubungan = [
        ("K1", "L1", "Berada di"),
        ("K1", "S1", "Bertemu"),
        ("S1", "S2", "Mengenal"),
        ("S2", "T1", "Melihat di sekitar"),
        ("T1", "L1", "Berada di"),
        ("L1", "B1", "Terdapat CCTV"),
        ("T1", "B2", "Terlihat membawa"),
        ("K1", "L2", "Membeli minuman")
    ]

    for kode, nama in data.items():
        investigasi.tambah_node(kode, nama)

    for asal, tujuan, keterangan in hubungan:
        investigasi.tambah_hubungan(
            asal, tujuan, keterangan
        )


# =====================================
# TAMPILAN
# =====================================

def header():
    console.clear()
    console.print(
        Panel(
            "[bold white]DETECTIVE CASE[/bold white]\n"
            "[bold cyan]INVESTIGATION SIMULATOR[/bold cyan]\n"
            "Kasus Kehilangan HP di Area Kampus",
            border_style="cyan",
            padding=(1, 3)
        )
    )


def jeda():
    input("\nTekan ENTER untuk melanjutkan...")


def tampilkan_menu(judul, pilihan):
    header()
    console.print(f"\n[bold cyan]{judul}[/bold cyan]\n")

    for nomor, nama in pilihan:
        console.print(f"  [yellow]{nomor}[/yellow]. {nama}")

    console.print()


# =====================================
# 1. BRIEFING KASUS
# =====================================

def briefing():
    header()

    console.print(
        Panel(
            "[bold yellow]KASUS KEHILANGAN HP[/bold yellow]\n\n"
            "Sebuah HP dilaporkan hilang di lingkungan kampus.\n"
            "Tim investigasi bertugas mengumpulkan informasi,\n"
            "memeriksa saksi, dan mencari hubungan antar bukti.",
            border_style="yellow"
        )
    )

    tabel = Table(title="INFORMASI KASUS")
    tabel.add_column("Informasi")
    tabel.add_column("Keterangan")

    tabel.add_row("Kasus", "Kehilangan HP")
    tabel.add_row("Lokasi", "Area Kampus")
    tabel.add_row("Korban", "Andi")
    tabel.add_row("Status", status_kasus)
    tabel.add_row("Jumlah data", str(len(investigasi.graph)))

    console.print(tabel)
    jeda()


# =====================================
# 2. ARSIP DATA KASUS
# =====================================

def arsip():
    while True:
        tampilkan_menu("ARSIP DATA KASUS", [
            ("1", "Data Korban dan Saksi"),
            ("2", "Data Terlapor"),
            ("3", "Barang Bukti"),
            ("4", "Lokasi Kejadian"),
            ("0", "Kembali ke Menu Utama")
        ])

        pilih = Prompt.ask(
            "Pilih kategori",
            choices=["0", "1", "2", "3", "4"]
        )

        if pilih == "0":
            break

        kategori = {
            "1": ("K", "S"),
            "2": ("T",),
            "3": ("B",),
            "4": ("L",)
        }

        tabel = Table(title="DAFTAR DATA")
        tabel.add_column("Kode", style="yellow")
        tabel.add_column("Nama", style="green")

        for kode, nama in investigasi.data.items():
            if kode.startswith(kategori[pilih]):
                tabel.add_row(kode, nama)

        console.print(tabel)
        jeda()


# =====================================
# 3. KRONOLOGI WAKTU
# =====================================

def menu_kronologi():
    while True:
        tampilkan_menu("KRONOLOGI KEJADIAN", [
            ("1", "Tambah kejadian"),
            ("2", "Lihat seluruh kejadian"),
            ("3", "Cari kejadian"),
            ("4", "Hapus kejadian"),
            ("0", "Kembali ke Menu Utama")
        ])

        pilih = Prompt.ask(
            "Pilih tindakan",
            choices=["0", "1", "2", "3", "4"]
        )

        if pilih == "0":
            break

        elif pilih == "1":
            kejadian = Prompt.ask("Masukkan kejadian")
            kronologi.append(kejadian)
            console.print("[green]Kejadian berhasil ditambahkan.[/green]")

        elif pilih == "2":
            tabel = Table(title="URUTAN KRONOLOGI")
            tabel.add_column("No", justify="center")
            tabel.add_column("Kejadian")

            for i, kejadian in enumerate(kronologi, 1):
                tabel.add_row(str(i), kejadian)

            console.print(tabel if kronologi else "Belum ada kejadian.")

        elif pilih == "3":
            kata = Prompt.ask("Masukkan kata yang dicari").lower()
            hasil = [
                (i, item)
                for i, item in enumerate(kronologi, 1)
                if kata in item.lower()
            ]

            if hasil:
                for nomor, item in hasil:
                    console.print(f"{nomor}. {item}")
            else:
                console.print("[red]Kejadian tidak ditemukan.[/red]")

        elif pilih == "4":
            if kronologi:
                for i, item in enumerate(kronologi, 1):
                    console.print(f"{i}. {item}")

                nomor = Prompt.ask("Nomor kejadian yang dihapus")
                if nomor.isdigit() and 1 <= int(nomor) <= len(kronologi):
                    kronologi.pop(int(nomor) - 1)
                    console.print("[green]Kejadian berhasil dihapus.[/green]")
                else:
                    console.print("[red]Nomor tidak valid.[/red]")
            else:
                console.print("Belum ada kejadian.")

        jeda()


# =====================================
# 4. ANTREAN SAKSI (QUEUE)
# =====================================

def menu_antrean():
    while True:
        tampilkan_menu("ANTREAN SAKSI", [
            ("1", "Tambahkan saksi ke antrean"),
            ("2", "Panggil saksi berikutnya"),
            ("3", "Lihat antrean saksi"),
            ("0", "Kembali ke Menu Utama")
        ])

        pilih = Prompt.ask(
            "Pilih tindakan",
            choices=["0", "1", "2", "3"]
        )

        if pilih == "0":
            break

        elif pilih == "1":
            nama = Prompt.ask("Nama saksi")
            antrean_saksi.append(nama)
            console.print("[green]Saksi masuk antrean.[/green]")

        elif pilih == "2":
            if antrean_saksi:
                nama = antrean_saksi.popleft()
                console.print(f"[green]Memanggil saksi: {nama}[/green]")
            else:
                console.print("[red]Antrean masih kosong.[/red]")

        elif pilih == "3":
            if antrean_saksi:
                for i, nama in enumerate(antrean_saksi, 1):
                    console.print(f"{i}. {nama}")
            else:
                console.print("Belum ada saksi dalam antrean.")

        jeda()


# =====================================
# 5. RIWAYAT AKSI (STACK)
# =====================================

def menu_riwayat():
    while True:
        tampilkan_menu("RIWAYAT AKSI DAN UNDO", [
            ("1", "Simpan aktivitas"),
            ("2", "Lihat aktivitas terakhir"),
            ("3", "Batalkan aktivitas terakhir"),
            ("4", "Lihat seluruh riwayat"),
            ("0", "Kembali ke Menu Utama")
        ])

        pilih = Prompt.ask(
            "Pilih tindakan",
            choices=["0", "1", "2", "3", "4"]
        )

        if pilih == "0":
            break

        elif pilih == "1":
            aksi = Prompt.ask("Masukkan aktivitas")
            riwayat_aksi.append(aksi)
            console.print("[green]Aktivitas berhasil disimpan.[/green]")

        elif pilih == "2":
            if riwayat_aksi:
                console.print(f"Aktivitas terakhir: {riwayat_aksi[-1]}")
            else:
                console.print("Belum ada riwayat.")

        elif pilih == "3":
            if riwayat_aksi:
                aksi = riwayat_aksi.pop()
                console.print(f"[yellow]Aktivitas dibatalkan: {aksi}[/yellow]")
            else:
                console.print("Tidak ada aktivitas untuk dibatalkan.")

        elif pilih == "4":
            if riwayat_aksi:
                for i, aksi in enumerate(reversed(riwayat_aksi), 1):
                    console.print(f"{i}. {aksi}")
            else:
                console.print("Belum ada riwayat.")

        jeda()


# =====================================
# 6. PETA DAN RELASI (GRAPH)
# =====================================

def menu_graph():
    while True:
        tampilkan_menu("PETA DAN RELASI KASUS", [
            ("1", "Lihat hubungan seluruh data"),
            ("2", "Telusuri hubungan dengan BFS"),
            ("3", "Telusuri hubungan dengan DFS"),
            ("4", "Cari hubungan dua data"),
            ("5", "Lihat laporan Graph"),
            ("0", "Kembali ke Menu Utama")
        ])

        pilih = Prompt.ask(
            "Pilih tindakan",
            choices=["0", "1", "2", "3", "4", "5"]
        )

        if pilih == "0":
            break

        elif pilih == "1":
            investigasi.tampilkan_graph()

        elif pilih in ("2", "3"):
            kode = Prompt.ask(
                "Masukkan kode awal (contoh K1)"
            ).upper()

            if pilih == "2":
                hasil = investigasi.bfs(kode)
                judul = "HASIL BFS"
            else:
                hasil = investigasi.dfs(kode)
                judul = "HASIL DFS"

            if hasil:
                tabel = Table(title=judul)
                tabel.add_column("Urutan")
                tabel.add_column("Kode")
                tabel.add_column("Nama Data")

                for i, item in enumerate(hasil, 1):
                    tabel.add_row(
                        str(i), item, investigasi.data[item]
                    )

                console.print(tabel)
            else:
                console.print("[red]Kode data tidak ditemukan.[/red]")

        elif pilih == "4":
            asal = Prompt.ask("Kode data pertama").upper()
            tujuan = Prompt.ask("Kode data kedua").upper()

            hasil = investigasi.cari_keterkaitan(asal, tujuan)

            if hasil:
                console.print("[green]Hubungan ditemukan:[/green]")
                for i, item in enumerate(hasil, 1):
                    console.print(
                        f"{i}. {item} - {investigasi.data[item]}"
                    )
            else:
                console.print("[red]Hubungan tidak ditemukan.[/red]")

        elif pilih == "5":
            investigasi.laporan()

        jeda()


# =====================================
# 7. PEMERIKSAAN AKHIR KASUS
# =====================================

def tutup_kasus():
    global status_kasus

    header()

    console.print("[bold cyan]PEMERIKSAAN AKHIR KASUS[/bold cyan]\n")

    console.print("Daftar terlapor:")
    for kode, nama in investigasi.data.items():
        if kode.startswith("T"):
            console.print(f"{kode}. {nama}")

    console.print(
        "\n[dim]Pemeriksaan ini hanya mencatat status investigasi. "
        "Hubungan data tidak otomatis membuktikan kesalahan seseorang.[/dim]"
    )

    if Confirm.ask("\nApakah pemeriksaan sudah selesai?"):
        status_kasus = "Pemeriksaan Selesai"
        console.print("[green]Status kasus berhasil diperbarui.[/green]")

    jeda()


# =====================================
# 8. RESET DAN KELUAR
# =====================================

def reset_keluar():
    global investigasi, kronologi, antrean_saksi
    global riwayat_aksi, status_kasus

    while True:
        tampilkan_menu("PENGATURAN APLIKASI", [
            ("1", "Reset seluruh data simulasi"),
            ("2", "Keluar dari aplikasi"),
            ("0", "Kembali ke Menu Utama")
        ])

        pilih = Prompt.ask(
            "Pilih tindakan",
            choices=["0", "1", "2"]
        )

        if pilih == "0":
            break

        elif pilih == "1":
            if Confirm.ask("Yakin ingin menghapus semua data tambahan?"):
                investigasi = GraphInvestigasi()
                kronologi.clear()
                antrean_saksi.clear()
                riwayat_aksi.clear()
                status_kasus = "Dalam Investigasi"
                data_awal()

                console.print("[green]Data berhasil direset.[/green]")

        elif pilih == "2":
            if Confirm.ask("Yakin ingin keluar dari aplikasi?"):
                console.print("[bold green]Terima kasih. Program selesai.[/bold green]")
                return True

        jeda()

    return False


# =====================================
# MENU UTAMA
# =====================================

def menu_utama():
    while True:
        tampilkan_menu("MENU UTAMA INVESTIGASI", [
            ("1", "Briefing Kasus"),
            ("2", "Arsip Data Kasus"),
            ("3", "Kronologi Waktu"),
            ("4", "Antrean Saksi"),
            ("5", "Riwayat Aksi dan Undo"),
            ("6", "Peta dan Relasi Kasus"),
            ("7", "Pemeriksaan Akhir Kasus"),
            ("8", "Reset dan Keluar")
        ])

        pilih = Prompt.ask(
            "Masukkan nomor menu",
            choices=["1", "2", "3", "4", "5", "6", "7", "8"]
        )

        if pilih == "1":
            briefing()
        elif pilih == "2":
            arsip()
        elif pilih == "3":
            menu_kronologi()
        elif pilih == "4":
            menu_antrean()
        elif pilih == "5":
            menu_riwayat()
        elif pilih == "6":
            menu_graph()
        elif pilih == "7":
            tutup_kasus()
        elif pilih == "8":
            if reset_keluar():
                break


# =====================================
# MENJALANKAN PROGRAM
# =====================================

if __name__ == "__main__":
    data_awal()

    try:
        menu_utama()
    except KeyboardInterrupt:
        console.print("\n[yellow]Program dihentikan.[/yellow]")