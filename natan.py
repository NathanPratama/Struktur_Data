"""
╔══════════════════════════════════════════╗
║       SISTEM RENTAL MOBIL 🚗            ║
║  Struktur Data: Linked List, Stack, Queue║
╚══════════════════════════════════════════╝
"""

import os
from datetime import datetime, timedelta

# ─────────────────────────────
#  LINKED LIST – Daftar Mobil
# ─────────────────────────────
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def tambah(self, data):
        node = Node(data)
        if not self.head:
            self.head = node
            return
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = node

    def cari(self, kode):
        cur = self.head
        while cur:
            if cur.data["kode"] == kode:
                return cur.data
            cur = cur.next
        return None

    def semua(self):
        hasil = []
        cur = self.head
        while cur:
            hasil.append(cur.data)
            cur = cur.next
        return hasil


# ─────────────────────────────
#  STACK – Riwayat Transaksi
# ─────────────────────────────
class Stack:
    def __init__(self):
        self._data = []

    def push(self, item):
        self._data.append(item)

    def semua(self):
        return list(reversed(self._data))  # terbaru di atas

    def kosong(self):
        return len(self._data) == 0


# ─────────────────────────────
#  QUEUE – Antrian Pengembalian
# ─────────────────────────────
class Queue:
    def __init__(self):
        self._data = []

    def enqueue(self, item):
        self._data.append(item)

    def dequeue(self):
        return self._data.pop(0) if self._data else None

    def kosong(self):
        return len(self._data) == 0


# ─────────────────────────────
#  UTILITAS TAMPILAN
# ─────────────────────────────
def bersih():
    os.system("cls" if os.name == "nt" else "clear")

def garis(n=46):
    print("─" * n)

def header(judul):
    garis()
    print(f"  {judul}")
    garis()

def rp(n):
    return f"Rp {n:,.0f}".replace(",", ".")

def pause():
    input("\n  Tekan Enter untuk kembali...")


# ─────────────────────────────
#  DATA AWAL
# ─────────────────────────────
def init_data(mobil_list):
    data = []
    for d in data:
        mobil_list.tambah(d)


# ─────────────────────────────
#  MENU: TAMBAH KENDARAAN
# ─────────────────────────────
def tambah_kendaraan(mobil_list, id_counter):
    bersih()
    header("TAMBAH KENDARAAN BARU")

    kode = f"M{id_counter[0]:03d}"
    nama = input("  Nama kendaraan : ").strip()
    if not nama:
        print("  Nama tidak boleh kosong.")
        pause(); return

    try:
        harga = int(input("  Harga/hari (Rp): ").strip())
    except ValueError:
        print("  Harga tidak valid.")
        pause(); return

    mobil_list.tambah({"kode": kode, "nama": nama, "harga": harga, "status": "tersedia"})
    id_counter[0] += 1
    print(f"\n  ✓ Kendaraan [{kode}] {nama} berhasil ditambahkan!")
    pause()


# ─────────────────────────────
#  MENU: LIHAT KENDARAAN
# ─────────────────────────────
def lihat_kendaraan(mobil_list):
    bersih()
    header("DAFTAR KENDARAAN")

    semua = mobil_list.semua()
    if not semua:
        print("  (Belum ada kendaraan)")
        pause(); return

    print(f"  {'Kode':<6} {'Nama':<22} {'Harga/Hari':>12}  Status")
    garis()
    for m in semua:
        sts = "Tersedia" if m["status"] == "tersedia" else "Disewa"
        print(f"  {m['kode']:<6} {m['nama']:<22} {rp(m['harga']):>12}  {sts}")
    pause()


# ─────────────────────────────
#  MENU: SEWA KENDARAAN
# ─────────────────────────────
def sewa_kendaraan(mobil_list, riwayat, id_transaksi):
    bersih()
    header("SEWA KENDARAAN")

    tersedia = [m for m in mobil_list.semua() if m["status"] == "tersedia"]
    if not tersedia:
        print("  Tidak ada kendaraan yang tersedia saat ini.")
        pause(); return

    print(f"  {'Kode':<6} {'Nama':<22} {'Harga/Hari':>12}")
    garis()
    for m in tersedia:
        print(f"  {m['kode']:<6} {m['nama']:<22} {rp(m['harga']):>12}")

    print()
    kode = input("  Pilih kode kendaraan : ").strip().upper()
    mobil = mobil_list.cari(kode)

    if not mobil:
        print("  Kode tidak ditemukan.")
        pause(); return
    if mobil["status"] != "tersedia":
        print("  Kendaraan sedang disewa.")
        pause(); return

    nama_penyewa = input("  Nama penyewa         : ").strip()
    if not nama_penyewa:
        print("  Nama tidak boleh kosong.")
        pause(); return

    try:
        hari = int(input("  Durasi sewa (hari)   : ").strip())
        if hari <= 0: raise ValueError
    except ValueError:
        print("  Durasi tidak valid.")
        pause(); return

    total       = mobil["harga"] * hari
    tgl_mulai   = datetime.now()
    tgl_kembali = tgl_mulai + timedelta(days=hari)
    id_tx       = f"TX{id_transaksi[0]:03d}"

    print(f"""
  ┌{'─'*36}┐
  │  Kendaraan  : {mobil['nama']:<21}│
  │  Penyewa    : {nama_penyewa:<21}│
  │  Durasi     : {str(hari)+' hari':<21}│
  │  Tgl Mulai  : {tgl_mulai.strftime('%d/%m/%Y'):<21}│
  │  Tgl Kembali: {tgl_kembali.strftime('%d/%m/%Y'):<21}│
  │  Total      : {rp(total):<21}│
  └{'─'*36}┘""")

    if input("  Konfirmasi? (y/n): ").lower() != "y":
        print("  Dibatalkan."); pause(); return

    mobil["status"] = "disewa"
    id_transaksi[0] += 1

    riwayat.push({
        "id": id_tx, "kode_mobil": kode, "nama_mobil": mobil["nama"],
        "penyewa": nama_penyewa, "hari": hari, "total": total,
        "tgl_mulai": tgl_mulai.strftime("%d/%m/%Y"),
        "tgl_kembali": tgl_kembali.strftime("%d/%m/%Y"),
        "status": "aktif", "denda": 0
    })

    print(f"\n  ✓ Sewa berhasil! ID Transaksi: {id_tx}")
    pause()


# ─────────────────────────────
#  MENU: KEMBALIKAN KENDARAAN
# ─────────────────────────────
def kembalikan_kendaraan(mobil_list, riwayat, antrian):
    bersih()
    header("KEMBALIKAN KENDARAAN")

    aktif = [t for t in riwayat.semua() if t["status"] == "aktif"]
    if not aktif:
        print("  Tidak ada sewa yang aktif.")
        pause(); return

    print(f"  {'ID':<7} {'Kendaraan':<22} {'Penyewa':<18} {'Tgl Kembali'}")
    garis()
    for t in aktif:
        print(f"  {t['id']:<7} {t['nama_mobil']:<22} {t['penyewa']:<18} {t['tgl_kembali']}")

    print()
    id_tx = input("  ID transaksi : ").strip().upper()
    transaksi = next((t for t in aktif if t["id"] == id_tx), None)

    if not transaksi:
        print("  ID tidak ditemukan.")
        pause(); return

    # Hitung denda keterlambatan
    tgl_harusnya = datetime.strptime(transaksi["tgl_kembali"], "%d/%m/%Y")
    sekarang     = datetime.now()
    denda        = 0
    if sekarang > tgl_harusnya:
        terlambat = (sekarang - tgl_harusnya).days + 1
        harga     = mobil_list.cari(transaksi["kode_mobil"])["harga"]
        denda     = terlambat * harga
        print(f"\n  Terlambat {terlambat} hari → Denda: {rp(denda)}")

    grand_total = transaksi["total"] + denda
    print(f"  Biaya sewa : {rp(transaksi['total'])}")
    if denda:
        print(f"  Denda      : {rp(denda)}")
    print(f"  Total      : {rp(grand_total)}")

    if input("\n  Konfirmasi pengembalian? (y/n): ").lower() != "y":
        print("  Dibatalkan."); pause(); return

    # Masuk antrian pengembalian (Queue), lalu langsung diproses
    antrian.enqueue(id_tx)
    antrian.dequeue()  # proses antrian pertama

    transaksi["status"]     = "selesai"
    transaksi["denda"]      = denda
    transaksi["grand_total"] = grand_total

    mobil = mobil_list.cari(transaksi["kode_mobil"])
    if mobil:
        mobil["status"] = "tersedia"

    print(f"\n  ✓ Kendaraan berhasil dikembalikan!")
    pause()


# ─────────────────────────────
#  MENU: RIWAYAT TRANSAKSI
# ─────────────────────────────
def riwayat_transaksi(riwayat):
    bersih()
    header("RIWAYAT TRANSAKSI  (terbaru di atas)")

    semua = riwayat.semua()
    if not semua:
        print("  Belum ada transaksi.")
        pause(); return

    for t in semua:
        sts = "AKTIF  " if t["status"] == "aktif" else "SELESAI"
        print(f"  [{t['id']}] {sts}  |  {t['nama_mobil']}  |  {t['penyewa']}")
        baris2 = f"  {t['tgl_mulai']} s/d {t['tgl_kembali']}  |  {rp(t['total'])}"
        if t.get("denda"):
            baris2 += f"  +  Denda {rp(t['denda'])}  =  {rp(t['grand_total'])}"
        print(baris2)
        garis(46)
    pause()


# ─────────────────────────────
#  MAIN
# ─────────────────────────────
def main():
    mobil_list = LinkedList()
    riwayat    = Stack()
    antrian    = Queue()
    id_counter    = [5]   # M001–M004 sudah terpakai
    id_transaksi  = [1]

    init_data(mobil_list)

    while True:
        bersih()
        print("""
  ╔══════════════════════════════════╗
  ║     SISTEM RENTAL MOBIL 🚗      ║
  ╠══════════════════════════════════╣
  ║  1. Tambah Kendaraan            ║
  ║  2. Lihat Kendaraan             ║
  ║  3. Sewa Kendaraan              ║
  ║  4. Kembalikan Kendaraan        ║
  ║  5. Riwayat Transaksi           ║
  ║  0. Keluar                      ║
  ╚══════════════════════════════════╝""")

        pilihan = input("\n  Pilih menu: ").strip()

        if   pilihan == "1": tambah_kendaraan(mobil_list, id_counter)
        elif pilihan == "2": lihat_kendaraan(mobil_list)
        elif pilihan == "3": sewa_kendaraan(mobil_list, riwayat, id_transaksi)
        elif pilihan == "4": kembalikan_kendaraan(mobil_list, riwayat, antrian)
        elif pilihan == "5": riwayat_transaksi(riwayat)
        elif pilihan == "0":
            bersih()
            print("  Terima kasih! Sampai jumpa 👋\n")
            break
        else:
            print("  Pilihan tidak valid.")
            input("  Enter untuk lanjut...")


if __name__ == "__main__":
    main()
