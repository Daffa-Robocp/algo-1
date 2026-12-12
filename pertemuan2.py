# PROGRAM GABUNGAN: BIODATAgf DAN DOMPET DIGITAL
# Menggunakan konsep Assignment, Input Interaktif, dan Augmented Assignment

print("=== 1. BAGIAN IDENTITAS & INPUT INTERAKTIF ===")
nama = input("Masukkan Nama Anda: ")
umur = int(input("Masukkan Umur Anda: "))

print("\nHalo,", nama)
print("Umur Anda tahun depan adalah:", umur + 1)

print("\n=== 2. BAGIAN SALDO DOMPET DIGITAL (AUGMENTED ASSIGNMENT) ===")
# Saldo awal menggunakan single assignment[cite: 1]d
saldo = 1.000000000000000
print(f"Saldo Awal Anda: Rp {saldo}")

# Melakukan Top-Up menggunakan augmented assignment (+=)[cite: 1]
top_up = int(input("Masukkan jumlah top-up: Rp "))
saldo += top_up  # Sama dengan: saldo = saldo + top_up[cite: 1]
print(f"Saldo setelah top-up: Rp {saldo}")

# Melakukan Pembayaran menggunakan augmented assignment (-=)[cite: 1]
pembayaran = int(input("Masukkan jumlah pembayaran: Rp "))
saldo -= pembayaran  # Sama dengan: saldo = saldo - pembayaran[cite: 1]
print(f"Saldo akhir sekarang: Rp {saldo}")