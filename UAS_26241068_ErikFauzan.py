print("="*45)
print("  PROGRAM PENILAIAN NILAI AKHIR UAS")
print("="*45)

# 1. VARIABEL
nama = ""
nim = ""
nilai_tugas = 0
nilai_uts = 0
nilai_uas = 0
nilai_akhir = 0.0
grade = ""
keterangan = ""

# 2. INPUT DATA DARI PENGGUNA
nama = input("Masukkan Nama Mahasiswa : ")
nim = input("Masukkan NIM Mahasiswa  : ")
nilai_tugas = float(input("Masukkan Nilai Tugas (0-100) : "))
nilai_uts = float(input("Masukkan Nilai UTS (0-100)   : "))
nilai_uas = float(input("Masukkan Nilai UAS (0-100)   : "))

# 3. OPERASI ARITMATIKA
# Tugas 30%, UTS 30%, UAS 40%
nilai_akhir = (nilai_tugas * 0.30) + (nilai_uts * 0.30) + (nilai_uas * 0.40)
total_nilai = nilai_tugas + nilai_uts + nilai_uas
rata_rata = total_nilai / 3

# 4. KOMPARASI & 5. LOGIKA BOOLEAN
# Cek apakah semua nilai valid dan apakah lulus
nilai_valid = (nilai_tugas >= 0 and nilai_tugas <= 100) and (nilai_uts >= 0 and nilai_uts <= 100) and (nilai_uas >= 0 and nilai_uas <= 100)
lulus_nilai = nilai_akhir >= 60
lulus_kehadiran = True  # Anggap hadir, bisa diubah jadi input
lulus_semua = lulus_nilai and lulus_kehadiran

print("\n" + "="*45)
print("HASIL PENILAIAN")
print("="*45)
print(f"Nama         : {nama}")
print(f"NIM          : {nim}")
print(f"Nilai Akhir  : {nilai_akhir:.2f}")
print(f"Rata-rata    : {rata_rata:.2f}")

# 6. IF ELSE DAN ELIF
if not nilai_valid:
    print("Status       : Nilai tidak valid! Harus 0-100")
    grade = "Tidak Valid"
    keterangan = "Periksa kembali input nilai"

elif nilai_akhir >= 85:
    grade = "A"
    keterangan = "Sangat Baik"

elif nilai_akhir >= 75:
    grade = "B"
    keterangan = "Baik"

elif nilai_akhir >= 60:
    grade = "C"
    keterangan = "Cukup"

elif nilai_akhir >= 40:
    grade = "D"
    keterangan = "Kurang"

else:
    grade = "E"
    keterangan = "Sangat Kurang / Tidak Lulus"

# IF ELSE untuk kelulusan
if lulus_semua and nilai_valid:
    status = "LULUS"
else:
    if not nilai_valid:
        status = "TIDAK VALID"
    else:
        status = "TIDAK LULUS"

print(f"Grade        : {grade}")
print(f"Keterangan   : {keterangan}")
print(f"Status       : {status}")
print("="*45)
print("Terima kasih, program selesai.")