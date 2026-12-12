def max_tiga_bilangan():
    print("\n--- 1. CARI MAX 3 BILANGAN (NESTED IF) ---")
    pertama = int(input("Input bilangan pertama : "))
    kedua = int(input("Input bilangan kedua   : "))
    ketiga = int(input("Input bilangan ketiga  : "))

    print("Bilangan terbesar: ", end="")
    if pertama > kedua:
        if pertama > ketiga:
            print(pertama)
        else:
            print(ketiga)
    else:
        if kedua > ketiga:
            print(kedua)
        else:
            print(ketiga)


def pilihan_pulau_kota():
    print("\n--- 2. KODE PULAU DAN KOTA ---")
    kode_pulau = input("Masukan Kode Pulau (J/S/K): ").upper()

    if kode_pulau == 'J':
        kode_kota = int(input("Masukan Kode Kota di Pulau Jawa: "))
        if kode_kota == 1:
            print("\nJakarta")
        elif kode_kota == 2:
            print("\nSurabaya")
        elif kode_kota == 3:
            print("\nBandung")
        elif kode_kota == 4:
            print("\nSemarang")
        else:
            print("\nKode Kota di Pulau JAWA SALAH")

    elif kode_pulau == 'S':
        kode_kota = int(input("Masukan Kode Kota di Pulau Sumatra: "))
        if kode_kota == 1:
            print("\nMedan")
        elif kode_kota == 2:
            print("\nPalembang")
        elif kode_kota == 3:
            print("\nPadang")
        elif kode_kota == 4:
            print("\nBengkulu")
        else:
            print("\nKode Kota di Sumatra Salah")

    elif kode_pulau == 'K':
        kode_kota = int(input("Masukan Kode Kota di Pulau Kalimantan: "))
        if kode_kota == 1:
            print("\nBanjarmasin")
        elif kode_kota == 2:
            print("\nPontianak")
        elif kode_kota == 3:
            print("\nSamarinda")
        else:
            print("\nKode Kota di Kalimantan Salah")

    else:
        print("\nKode Pulau Salah")


def max_empat_bilangan():
    print("\n--- 3. CARI MAX 4 BILANGAN (SOAL LATIHAN) ---")
    a = int(input("Masukkan bilangan ke-1: "))
    b = int(input("Masukkan bilangan ke-2: "))
    c = int(input("Masukkan bilangan ke-3: "))
    d = int(input("Masukkan bilangan ke-4: "))

    if a >= b and a >= c and a >= d:
        terbesar = a
    elif b >= c and b >= d:
        terbesar = b
    elif c >= d:
        terbesar = c
    else:
        terbesar = d

    print(f"Bilangan terbesar adalah: {terbesar}")


def main():
    while True:
        print("\n==========================================")
        print("     MENU UTAMA ALGORITMA PERTEMUAN 9     ")
        print("==========================================")
        print("1. Cari Max dari 3 Bilangan (Nested IF)")
        print("2. Cek Kode Pulau & Kota")
        print("3. Cari Max dari 4 Bilangan (Soal Latihan)")
        print("0. Keluar")
        print("==========================================")

        pilihan = input("Pilih menu (0-3): ")

        if pilihan == '1':
            max_tiga_bilangan()
        elif pilihan == '2':
            pilihan_pulau_kota()
        elif pilihan == '3':
            max_empat_bilangan()
        elif pilihan == '0':
            print("\nProgram selesai.")
            break
        else:
            print("\nPilihan gak valid, coba lagi ya!")


if __name__ == "__main__":
    main()