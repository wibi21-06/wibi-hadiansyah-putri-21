# laporan.py

from data import absen

def laporan_absensi():
    print("\nLaporan Absensi Karyawan")
    print("-" * 35)
    if not absen:
        print("Belum ada absensi.")
        return
    for a in absen:
        print(f"{a['nama']} | Status: {a['status']}")