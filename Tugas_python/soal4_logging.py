from datetime import datetime

def catat_log(level, pesan):
    # Mengambil tanggal dan waktu sekarang
    waktu = datetime.now()

    # Membuat nama file berdasarkan tanggal
    nama_file = waktu.strftime("log_%Y-%m-%d.txt")

    # Membuat format pesan log
    format_log = waktu.strftime("%Y-%m-%d %H:%M:%S")

    # Menyimpan log ke file
    with open(nama_file, "a", encoding="utf-8") as file:
        file.write(f"[{format_log}] [{level}] {pesan}\n")


# Contoh penggunaan
catat_log("INFO", "Program dimulai")
catat_log("WARNING", "Memori hampir penuh")
catat_log("ERROR", "Terjadi kesalahan pada sistem")

print("Log berhasil dicatat!")