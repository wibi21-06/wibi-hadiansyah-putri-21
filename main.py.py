# main.py

from data import tampilkan_karyawan
from absensi import absen_masuk
from laporan import laporan_absensi

while True:
    print("\nSISTEM ABSENSI KARYAWAN")
    print("1. Tampilkan Karyawan")
    print("2. Absen Masuk")
    print("3. Laporan Absensi")
    print("4. Keluar")

    pilih = input("Pilih menu: ")

    if pilih == "1":
        tampilkan_karyawan()
    elif pilih == "2":
        id_k = int(input("Masukkan ID karyawan: "))
        status = input("Status (Hadir/Alfa/Sakit/Izin): ")
        absen_masuk(id_k, status)
    elif pilih == "3":
        laporan_absensi()
    elif pilih == "4":
        print("Terima kasih, program selesai.")
        break
    else:
        print("Pilihan tidak valid!")