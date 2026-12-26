import json

# Membaca file JSON
try:
    with open("config.json", "r", encoding="utf-8") as file:
        config = json.load(file)

    print("Konfigurasi awal:")
    print(config)

    # Mengubah konfigurasi
    config["database"] = "192.168.1.10"
    config["debug"] = True

    # Menyimpan perubahan ke file JSON
    with open("config.json", "w", encoding="utf-8") as file:
        json.dump(config, file, indent=4)

    print("\nKonfigurasi berhasil diubah!")
    print(config)

except FileNotFoundError:
    print("File config.json tidak ditemukan!")

except json.JSONDecodeError:
    print("Format file JSON tidak valid!")