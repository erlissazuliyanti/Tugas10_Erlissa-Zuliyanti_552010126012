"""Program utama: Sistem Nilai Modular."""
import utils  # mengimpor modul utils.py


def input_data():
    """Meminta pengguna memasukkan data mahasiswa."""
    data = []
    # Banyaknya mahasiswa ditentukan pengguna
    jumlah = int(input("Jumlah mahasiswa : "))
    for i in range(1, jumlah + 1):
        print(f"\nData mahasiswa ke-{i}")
        nama = input("Nama    : ")
        n1 = float(input("Nilai 1 : "))
        n2 = float(input("Nilai 2 : "))
        n3 = float(input("Nilai 3 : "))
        # Simpan data memakai fungsi dari modul utils
        data.append(utils.buat_mahasiswa(nama, n1, n2, n3))
    return data


def tampilkan_ekstrem(data):
    """Menampilkan mahasiswa tertinggi dan terendah."""
    tertinggi = utils.cari_tertinggi(data)
    terendah = utils.cari_terendah(data)
    print(f"Nilai tertinggi : {tertinggi['nama']} "
          f"({tertinggi['rata_rata']:.2f})")
    print(f"Nilai terendah  : {terendah['nama']} "
          f"({terendah['rata_rata']:.2f})")


def main():
    """Fungsi utama yang mengatur alur program."""
    print("=== SISTEM NILAI MODULAR ===")
    data = input_data()           # 1. simpan data mahasiswa
    utils.proses_data(data)       # 2-3. rata-rata dan status
    print("\n=== DAFTAR NILAI MAHASISWA ===")
    utils.tampilkan_tabel(data)
    print()
    tampilkan_ekstrem(data)       # 4. tertinggi dan terendah


# Program dijalankan hanya bila berkas ini dieksekusi langsung
if __name__ == "__main__":
    main()
