
import csv

# Menyimpan data gaji berdasarkan jabatan
data_gaji = {}

# Membaca file CSV
with open("karyawan.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for baris in reader:
        jabatan = baris["Jabatan"]
        gaji = float(baris["Gaji"])

        # Mengelompokkan gaji berdasarkan jabatan
        if jabatan not in data_gaji:
            data_gaji[jabatan] = []

        data_gaji[jabatan].append(gaji)

# Menampilkan hasil rata-rata gaji
print("================================")
print("   RATA-RATA GAJI KARYAWAN")
print("================================")

for jabatan, daftar_gaji in data_gaji.items():
    rata_rata = sum(daftar_gaji) / len(daftar_gaji)

    print(f"{jabatan}: Rp {rata_rata:,.0f}")

print("================================")
