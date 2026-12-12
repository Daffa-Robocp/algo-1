# === Program Pilihan Barang Berdasarkan Budget ===

# 1. Menerima input data berupa angka dan teks
budget = int(input("Masukkan budget: "))

print("Pilih barang:")
print("a. Smartphone")
print("b. Laptop")
pilihan = input("Pilihan (a/b): ")

# 2. Memeriksa lebih dari satu kondisi (IF, ELIF, ELSE dan AND)
if pilihan == "a" and budget >= 2000000:
    print("Anda dapat membeli Smartphone")
elif pilihan == "b" and budget >= 5000000:
    print("Anda dapat membeli Laptop")
else:
    print("Budget belum memenuhi syarat pilihan")