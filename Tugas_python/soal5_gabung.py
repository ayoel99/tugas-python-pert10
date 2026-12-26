import csv
import json

try:
    # Membaca data mahasiswa
    with open("mahasiswa.csv", "r", encoding="utf-8") as file:
        mahasiswa = list(csv.DictReader(file))

    # Membaca data nilai
    with open("nilai.csv", "r", encoding="utf-8") as file:
        nilai = list(csv.DictReader(file))

    # Membuat dictionary berdasarkan NIM
    data_mahasiswa = {}

    for mhs in mahasiswa:
        nim = mhs["NIM"]

        if nim in data_mahasiswa:
            raise ValueError(f"NIM mahasiswa duplikat: {nim}")

        data_mahasiswa[nim] = mhs

    # Menggabungkan data mahasiswa dan nilai
    hasil = []

    for n in nilai:
        nim = n["NIM"]

        if nim not in data_mahasiswa:
            raise KeyError(f"NIM {nim} tidak ditemukan!")

        skor = float(n["Nilai"])

        if skor < 0 or skor > 100:
            raise ValueError(f"Nilai tidak valid untuk NIM {nim}")

        gabungan = data_mahasiswa[nim].copy()
        gabungan["Nilai"] = skor

        hasil.append(gabungan)

    # Menyimpan hasil ke JSON
    with open("hasil_gabungan.json", "w", encoding="utf-8") as file:
        json.dump(hasil, file, indent=4)

    print("Data mahasiswa dan nilai berhasil digabungkan!")
    print("Hasil disimpan dalam hasil_gabungan.json")

except FileNotFoundError:
    print("File CSV tidak ditemukan!")

except (ValueError, KeyError) as error:
    print("Terjadi kesalahan:", error)

except csv.Error as error:
    print("Kesalahan membaca CSV:", error)