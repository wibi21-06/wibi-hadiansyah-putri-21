# absensi.py

from data import karyawan, absen

def absen_masuk(id_karyawan, status):
    for k in karyawan:
        if k["id"] == id_karyawan:
            absen.append({"nama": k["nama"], "status": status})
            print(f"{k['nama']} berhasil diabsen ({status})")
            return
    print("ID karyawan tidak ditemukan!")