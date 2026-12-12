# --- JAWABAN SOAL 1 ---
# a. Menggunakan Perulangan FOR
print("a. Menggunakan Perulangan FOR")
print("Bilangan")

print("Ganjil:", end=" ")
for i in range(1, 36, 2):
    print(i, end=" ")
print() 

print("Genap :", end=" ")
for j in range(2, 35, 2):
    print(j, end=" ")
print("\n")

# b. Menggunakan Perulangan WHILE
print("b. Menggunakan Perulangan WHILE")
print("Bilangan")

print("Ganjil:", end=" ")
ganjil = 1
while ganjil <= 35:
    print(ganjil, end=" ")
    ganjil += 2
print() 

print("Genap :", end=" ")
genap = 2
while genap <= 34:
    print(genap, end=" ")
    genap += 2
print("\n")


# --- JAWABAN SOAL 2 ---
# Deret Fibonacci menggunakan perulangan WHILE
print("--- JAWABAN SOAL 2 ---")
print("Bilangan")
print("Fibonacci:", end=" ")

a = 0
b = 1

while a <= 89:
    print(a, end=" ")
    a, b = b, a + b
    
print()  