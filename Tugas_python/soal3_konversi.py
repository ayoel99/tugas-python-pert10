import csv
import json

def convert_csv_to_json(file_csv, file_json):
    # Membaca file CSV
    with open(file_csv, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        data = list(reader)

    # Mengubah data CSV menjadi JSON
    with open(file_json, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print("File CSV berhasil dikonversi menjadi JSON!")
    print("Hasil disimpan dalam:", file_json)


# Menjalankan fungsi
convert_csv_to_json("data.csv", "hasil.json")