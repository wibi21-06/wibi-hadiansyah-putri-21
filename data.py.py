# data.py

karyawan = [
    {"id": 1, "nama": "Rudi"},
    {"id": 2, "nama": "Sinta"},
    {"id": 3, "nama": "Dewi"}
]

absen = []  # menampung record absensi

def tampilkan_karyawan():
    print("\nDaftar Karyawan:")
    for k in karyawan:
        print(f"{k['id']} - {k['nama']}")