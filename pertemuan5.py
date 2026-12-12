# Mendefinisikan fungsi penjumlahan
def penjumlahan(x, y):
    hasil = x + y
    return hasil

# Menerima input data dari pengguna
print("=== Program Penjumlahan ===")
angka1 = int(input("Masukkan angka pertama: "))
angka2 = int(input("Masukkan angka kedua: "))

# Memanggil fungsi penjumlahan dengan nilai yang diinput pengguna
z = penjumlahan(angka1, angka2)

# Menampilkan hasil
print("Hasil =", z)