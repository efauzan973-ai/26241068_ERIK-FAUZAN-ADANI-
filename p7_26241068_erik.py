nama = input("Masukkan nama: ").strip()
nim = input("Masukkan NIM : ").strip()

print("======= MANIPULASI STRING =======")
# 1. Tampilkan nama dalam huruf kapital semua
print("Nama Kapital :", nama.upper())
# 2. Tampilkan nama dengan title()
print("Nama Title   :", nama.title())
# 3. Hitung panjang nama
print("Panjang Nama :", len(nama))
# 4. Tampilkan huruf pertama dan terakhir nama
print("Huruf Awal   :", nama[0])
print("Huruf Akhir  :", nama[-1])
# 5. Ambil dua karakter awal dan akhir NIM
print("Awal NIM     :", nim[:2])
print("Akhir NIM    :", nim[-2:])
# 6. Ulangi NIM sebanyak dua kali
print("NIM Diulang  :", nim * 2)
print("=================================")