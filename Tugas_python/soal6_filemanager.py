
import csv
import json
import shutil
from pathlib import Path


class FileManager:

    # Membaca file CSV
    def read_csv(self, nama_file):
        with open(nama_file, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            return list(reader)

    # Menulis file CSV
    def write_csv(self, nama_file, data, fieldnames):
        with open(nama_file, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)

    # Membaca file JSON
    def read_json(self, nama_file):
        with open(nama_file, "r", encoding="utf-8") as file:
            return json.load(file)

    # Menulis file JSON
    def write_json(self, nama_file, data):
        with open(nama_file, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    # Membuat backup file
    def backup(self, nama_file):
        sumber = Path(nama_file)
        tujuan = sumber.with_suffix(sumber.suffix + ".bak")

        shutil.copy2(sumber, tujuan)
        print("Backup berhasil dibuat:", tujuan)

    # Mengembalikan file dari backup
    def restore(self, nama_backup, nama_file):
        shutil.copy2(nama_backup, nama_file)
        print("File berhasil dikembalikan:", nama_file)


# Membuat objek FileManager
fm = FileManager()

# Contoh data mahasiswa
data = [
    {"NIM": "101", "Nama": "Andi", "Jurusan": "Manajemen"},
    {"NIM": "102", "Nama": "Budi", "Jurusan": "Akuntansi"},
    {"NIM": "103", "Nama": "Citra", "Jurusan": "Ekonomi"}
]

# Menulis data ke JSON
fm.write_json("data_mahasiswa.json", data)
print("File JSON berhasil dibuat!")

# Membaca data JSON
hasil = fm.read_json("data_mahasiswa.json")
print("\nData mahasiswa:")
print(hasil)

# Membuat backup
fm.backup("data_mahasiswa.json")

# Mengubah data JSON
data_baru = [
    {"NIM": "104", "Nama": "Dina", "Jurusan": "Bisnis"}
]
fm.write_json("data_mahasiswa.json", data_baru)

# Mengembalikan data dari backup
fm.restore("data_mahasiswa.json.bak", "data_mahasiswa.json")

# Menulis data ke CSV
fm.write_csv(
    "data_mahasiswa.csv",
    data,
    ["NIM", "Nama", "Jurusan"]
)

# Membaca data CSV
hasil_csv = fm.read_csv("data_mahasiswa.csv")
print("\nData dari CSV:")
print(hasil_csv)

print("\nSemua proses File Manager berhasil!")
