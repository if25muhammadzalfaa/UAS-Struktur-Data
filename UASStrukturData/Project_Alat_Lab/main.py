import csv
import os
from collections import deque

file_alat = "data_alat_lab.csv"
file_pinjam = "data_peminjaman_lab.csv"

header_alat = ["kode", "nama", "kategori", "jumlah", "kondisi", "status"]
header_pinjam = ["nim", "nama_peminjam", "kode_alat", "nama_alat", "status"]

def buat_file():
    if not os.path.exists(file_alat):
        with open(file_alat, "w", newline="") as file:
            tulis = csv.writer(file)
            tulis.writerow(header_alat)

    if not os.path.exists(file_pinjam):
        with open(file_pinjam, "w", newline="") as file:
            tulis = csv.writer(file)
            tulis.writerow(header_pinjam)

def baca_alat():
    data = []
    with open(file_alat, "r") as file:
        baca = csv.DictReader(file)
        for baris in baca:
            data.append(baris)
    return data

def simpan_alat(data):
    with open(file_alat, "w", newline="") as file:
        tulis = csv.DictWriter(file, fieldnames=header_alat)
        tulis.writeheader()
        tulis.writerows(data)

def baca_pinjam():
    data = []
    with open(file_pinjam, "r") as file:
        baca = csv.DictReader(file)
        for baris in baca:
            data.append(baris)
    return data

def simpan_pinjam(data):
    with open(file_pinjam, "w", newline="") as file:
        tulis = csv.DictWriter(file, fieldnames=header_pinjam)
        tulis.writeheader()
        tulis.writerows(data)

def tambah_alat():
    data = baca_alat()

    print("\n=== TAMBAH DATA ALAT ===")
    kode = input("Kode alat     : ")
    nama = input("Nama alat     : ")
    kategori = input("Kategori      : ")
    jumlah = input("Jumlah        : ")
    kondisi = input("Kondisi       : ")

    if not jumlah.isdigit():
        print("Jumlah harus angka.")
        return

    for alat in data:
        if alat["kode"] == kode:
            print("Kode alat sudah ada.")
            return

    if int(jumlah) > 0:
        status = "Tersedia"
    else:
        status = "Habis"

    alat_baru = {
        "kode": kode,
        "nama": nama,
        "kategori": kategori,
        "jumlah": jumlah,
        "kondisi": kondisi,
        "status": status
    }

    data.append(alat_baru)
    simpan_alat(data)
    print("Data alat berhasil ditambahkan.")

def lihat_alat():
    data = baca_alat()

    print("\n=== DATA ALAT LABORATORIUM ===")

    if len(data) == 0:
        print("Data masih kosong.")
    else:
        for alat in data:
            print("Kode     :", alat["kode"])
            print("Nama     :", alat["nama"])
            print("Kategori :", alat["kategori"])
            print("Jumlah   :", alat["jumlah"])
            print("Kondisi  :", alat["kondisi"])
            print("Status   :", alat["status"])
            print("------------------------------")

def update_alat():
    data = baca_alat()
    kode = input("\nMasukkan kode alat yang mau diupdate: ")

    ketemu = False

    for alat in data:
        if alat["kode"] == kode:
            print("Data ditemukan.")

            alat["nama"] = input("Nama baru     : ")
            alat["kategori"] = input("Kategori baru : ")
            alat["jumlah"] = input("Jumlah baru   : ")
            alat["kondisi"] = input("Kondisi baru  : ")

            if not alat["jumlah"].isdigit():
                print("Jumlah harus angka.")
                return

            if int(alat["jumlah"]) > 0:
                alat["status"] = "Tersedia"
            else:
                alat["status"] = "Habis"

            ketemu = True
            break

    if ketemu:
        simpan_alat(data)
        print("Data berhasil diupdate.")
    else:
        print("Data tidak ditemukan.")

def hapus_alat():
    data = baca_alat()
    kode = input("\nMasukkan kode alat yang mau dihapus: ")

    data_baru = []
    ketemu = False

    for alat in data:
        if alat["kode"] == kode:
            ketemu = True
        else:
            data_baru.append(alat)

    if ketemu:
        simpan_alat(data_baru)
        print("Data berhasil dihapus.")
    else:
        print("Data tidak ditemukan.")

def cari_alat():
    data = baca_alat()
    kode = input("\nMasukkan kode alat yang dicari: ")

    hashmap = {}

    for alat in data:
        hashmap[alat["kode"]] = alat

    if kode in hashmap:
        alat = hashmap[kode]
        print("\nData ditemukan:")
        print("Kode     :", alat["kode"])
        print("Nama     :", alat["nama"])
        print("Kategori :", alat["kategori"])
        print("Jumlah   :", alat["jumlah"])
        print("Kondisi  :", alat["kondisi"])
        print("Status   :", alat["status"])
    else:
        print("Data tidak ditemukan.")

def urutkan_alat():
    data = baca_alat()

    data.sort(key=lambda alat: alat["nama"])

    print("\n=== DATA ALAT SETELAH DIURUTKAN ===")

    if len(data) == 0:
        print("Data masih kosong.")
    else:
        for alat in data:
            print(alat["kode"], "-", alat["nama"], "-", alat["jumlah"], "-", alat["status"])

def pinjam_alat():
    data_alat = baca_alat()
    data_pinjam = baca_pinjam()

    print("\n=== PEMINJAMAN ALAT ===")
    nim = input("NIM            : ")
    nama_peminjam = input("Nama Peminjam  : ")
    kode = input("Kode Alat      : ")

    ketemu = False

    for pinjam in data_pinjam:
        if pinjam["nim"] == nim and pinjam["kode_alat"] == kode and pinjam["status"] == "Dipinjam":
            print("Mahasiswa dengan NIM ini masih meminjam alat yang sama.")
            return

    for alat in data_alat:
        if alat["kode"] == kode:
            ketemu = True

            if int(alat["jumlah"]) > 0:
                alat["jumlah"] = str(int(alat["jumlah"]) - 1)
                status_pinjam = "Dipinjam"
                print("Alat berhasil dipinjam.")
            else:
                status_pinjam = "Antre"
                print("Stok habis. Peminjam masuk antrean.")

            if int(alat["jumlah"]) > 0:
                alat["status"] = "Tersedia"
            else:
                alat["status"] = "Habis"

            data_baru = {
                "nim": nim,
                "nama_peminjam": nama_peminjam,
                "kode_alat": kode,
                "nama_alat": alat["nama"],
                "status": status_pinjam
            }

            data_pinjam.append(data_baru)
            break

    if ketemu:
        simpan_alat(data_alat)
        simpan_pinjam(data_pinjam)
    else:
        print("Kode alat tidak ditemukan.")


def kembalikan_alat():
    data_alat = baca_alat()
    data_pinjam = baca_pinjam()

    print("\n=== PENGEMBALIAN ALAT ===")
    nim = input("Masukkan NIM       : ")
    kode_input = input("Masukkan Kode Alat : ")

    ketemu = False
    kode_alat = ""

    for pinjam in data_pinjam:
        if pinjam["nim"] == nim and pinjam["kode_alat"] == kode_input and pinjam["status"] == "Dipinjam":
            pinjam["status"] = "Dikembalikan"
            kode_alat = pinjam["kode_alat"]
            ketemu = True
            break

    if ketemu:
        for alat in data_alat:
            if alat["kode"] == kode_alat:
                alat["jumlah"] = str(int(alat["jumlah"]) + 1)
                alat["status"] = "Tersedia"
                break

        simpan_alat(data_alat)
        simpan_pinjam(data_pinjam)
        print("Alat berhasil dikembalikan.")
    else:
        print("Data peminjaman tidak ditemukan.")


def lihat_antrean():
    data_pinjam = baca_pinjam()

    antrean = deque()

    for pinjam in data_pinjam:
        if pinjam["status"] == "Antre":
            antrean.append(pinjam)

    print("\n=== ANTREAN PEMINJAMAN ===")

    if len(antrean) == 0:
        print("Tidak ada antrean.")
    else:
        while antrean:
            data = antrean.popleft()
            print(data["nim"], "-", data["nama_peminjam"], "-", data["nama_alat"])


def lihat_riwayat():
    data_pinjam = baca_pinjam()

    stack = []

    for pinjam in data_pinjam:
        if pinjam["status"] == "Dikembalikan":
            stack.append(pinjam)

    print("\n=== RIWAYAT PENGEMBALIAN ===")

    if len(stack) == 0:
        print("Belum ada riwayat pengembalian.")
    else:
        while stack:
            data = stack.pop()
            print(data["nim"], "-", data["nama_peminjam"], "-", data["nama_alat"])

def menu():
    buat_file()

    while True:
        print("\n==============================================")
        print(" APLIKASI MANAJEMEN PEMINJAMAN ALAT LAB")
        print("==============================================")
        print("1. Tambah Data Alat")
        print("2. Lihat Data Alat")
        print("3. Update Data Alat")
        print("4. Hapus Data Alat")
        print("5. Cari Data Alat")
        print("6. Urutkan Data Alat")
        print("7. Pinjam Alat")
        print("8. Kembalikan Alat")
        print("9. Lihat Antrean")
        print("10. Lihat Riwayat Pengembalian")
        print("11. Keluar")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            tambah_alat()
        elif pilih == "2":
            lihat_alat()
        elif pilih == "3":
            update_alat()
        elif pilih == "4":
            hapus_alat()
        elif pilih == "5":
            cari_alat()
        elif pilih == "6":
            urutkan_alat()
        elif pilih == "7":
            pinjam_alat()
        elif pilih == "8":
            kembalikan_alat()
        elif pilih == "9":
            lihat_antrean()
        elif pilih == "10":
            lihat_riwayat()
        elif pilih == "11":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid.")


menu()