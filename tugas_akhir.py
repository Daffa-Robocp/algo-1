def tentukan_grade_dan_status(nilai_akhir: float) -> tuple[str, str]:
    """Menentukan nilai huruf dan status kelulusan berdasarkan nilai akhir."""
    if nilai_akhir >= 85:
        grade = "A"
    elif nilai_akhir >= 75:
        grade = "B"
    elif nilai_akhir >= 65:
        grade = "C"
    elif nilai_akhir >= 50:
        grade = "D"
    else:
        grade = "E"

    if nilai_akhir >= 65 and grade not in ("D", "E"):
        status = "Lulus"
    else:
        status = "Tidak Lulus"

    return grade, status


def input_nilai_valid(label: str) -> float:
    """Memastikan input nilai berupa angka pada rentang 0 sampai 100."""
    while True:
        try:
            nilai = float(input(f"Masukkan nilai {label} (0-100): "))
            if 0 <= nilai <= 100:
                return nilai
            print("Nilai harus berada di antara 0 dan 100.")
        except ValueError:
            print("Input tidak valid. Masukkan angka yang benar.")


def main() -> None:
    # Array (list) untuk menyimpan data seluruh mahasiswa
    data_mahasiswa: list[dict] = []

    print("=== PROGRAM PENGOLAHAN NILAI MAHASISWA ===")

    while True:
        try:
            jumlah_mahasiswa = int(input("Masukkan jumlah mahasiswa: "))
            if jumlah_mahasiswa > 0:
                break
            print("Jumlah mahasiswa harus lebih dari 0.")
        except ValueError:
            print("Input tidak valid. Masukkan bilangan bulat.")

    # Perulangan for untuk menginput data setiap mahasiswa
    for i in range(jumlah_mahasiswa):
        print(f"\n--- Data Mahasiswa ke-{i + 1} ---")
        nim = input("Masukkan NIM: ").strip()
        nama = input("Masukkan Nama Mahasiswa: ").strip()

        nilai_tugas = input_nilai_valid("Tugas")
        nilai_uts = input_nilai_valid("UTS")
        nilai_uas = input_nilai_valid("UAS")

        # Operator aritmatika untuk menghitung nilai akhir
        nilai_akhir = (nilai_tugas * 0.30) + (nilai_uts * 0.30) + (nilai_uas * 0.40)
        grade, status = tentukan_grade_dan_status(nilai_akhir)

        mahasiswa = {
            "nim": nim,
            "nama": nama,
            "tugas": nilai_tugas,
            "uts": nilai_uts,
            "uas": nilai_uas,
            "nilai_akhir": nilai_akhir,
            "grade": grade,
            "status": status,
        }
        data_mahasiswa.append(mahasiswa)

    # Menampilkan seluruh data dan hasil pengolahan nilai
    print("\n" + "=" * 88)
    print("REKAPITULASI DATA DAN HASIL NILAI MAHASISWA".center(88))
    print("=" * 88)
    print(
        f"{'No':<4} {'NIM':<15} {'Nama':<22} {'Tugas':<7} {'UTS':<7} "
        f"{'UAS':<7} {'Akhir':<8} {'Huruf':<6} {'Status'}"
    )
    print("-" * 88)

    total_nilai_akhir = 0.0

    for idx, mhs in enumerate(data_mahasiswa, start=1):
        total_nilai_akhir += mhs["nilai_akhir"]
        print(
            f"{idx:<4} {mhs['nim']:<15} {mhs['nama']:<22} "
            f"{mhs['tugas']:<7.1f} {mhs['uts']:<7.1f} {mhs['uas']:<7.1f} "
            f"{mhs['nilai_akhir']:<8.2f} {mhs['grade']:<6} {mhs['status']}"
        )

    rata_rata_kelas = total_nilai_akhir / len(data_mahasiswa)

    print("-" * 88)
    print(f"Rata-rata Nilai Akhir Seluruh Mahasiswa : {rata_rata_kelas:.2f}")
    print("=" * 88)


if __name__ == "__main__":
    main()