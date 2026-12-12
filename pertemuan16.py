# 1. Tugas Praktikum A (lat3_1) - Cek Kelulusan
print("=== 1. CEK KELULUSAN ===")
nilai = int(input("Masukkan sebuah nilai: "))
if nilai > 70:
  print("Lulus")

# 2. Tugas Praktikum B (lat3_2) - Hitung Biaya Kursus
print("\n=== 2. BIAYA KURSUS ===")
kode = int(input("Masukkan Kode [1-3]: "))
sks = int(input("Jumlah SKS per semester [20-25]: "))

if kode == 1:
  nama = "Teknik Informatika"
  jumlah = 30000 * sks
elif kode == 2:
  nama = "Akuntansi"
  jumlah = 20000 * sks
elif kode == 3:
  nama = "Manajemen"
  jumlah = 15000 * sks
else:
  nama = "Kode tidak valid"
  jumlah = 0

semester = jumlah * 2
print("Nama Kursus:", nama)
print("Pembayaran dalam 1 semester:", jumlah)
print("Pembayaran dalam 1 tahun:", semester)

# 3. Tugas Praktikum C (lat3_3) - Cek Jenis Bilangan
print("\n=== 3. CEK JENIS BILANGAN ===")
x = int(input("Masukkan nilai x: "))
if x > 0:
  print(x, "adalah bilangan positif")
elif x < 0:
  print(x, "adalah bilangan negatif")
else:
  print(x, "adalah bilangan 0")

# 4. Tugas Praktikum D (lat3_4) - Konversi Nilai ke Huruf
print("\n=== 4. KONVERSI NILAI HURUF ===")
nilai_angka = int(input("Masukkan nilai: "))
if 81 <= nilai_angka <= 100:
  huruf = "A"
elif 71 <= nilai_angka < 81:
  huruf = "B"
elif 61 <= nilai_angka < 71:
  huruf = "C"
elif 51 <= nilai_angka < 61:
  huruf = "D"
else:
  huruf = "E"

print("Nilai Angka:", nilai_angka)
print("Nilai Huruf:", huruf)

# 5. Tugas Akhir - Menentukan Nama Hari
print("\n=== 5. CEK NAMA HARI ===")
kode_hari = int(input("Masukkan kode [1-7]: "))
print("Kode:", kode_hari)

if kode_hari == 1:
  print("Hari: Senin")
elif kode_hari == 2:
  print("Hari: Selasa")
elif kode_hari == 3:
  print("Hari: Rabu")
elif kode_hari == 4:
  print("Hari: Kamis")
elif kode_hari == 5:
  print("Hari: Jumat")
elif kode_hari == 6:
  print("Hari: Sabtu")
elif kode_hari == 7:
  print("Hari: Minggu")
else:
  print("Pilihannya tidak ada")