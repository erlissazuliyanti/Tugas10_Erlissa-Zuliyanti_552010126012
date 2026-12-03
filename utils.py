"""Modul utils: fungsi-fungsi pengolah data nilai mahasiswa."""

# Batas nilai rata-rata minimal agar mahasiswa dinyatakan lulus
BATAS_LULUS = 70


def buat_mahasiswa(nama, nilai1, nilai2, nilai3):
    """Membuat data satu mahasiswa (nama + 3 nilai)."""
    # Data disimpan dalam dictionary agar mudah diakses
    return {"nama": nama, "nilai": [nilai1, nilai2, nilai3]}


def hitung_rata_rata(daftar_nilai):
    """Menghitung rata-rata dari sebuah list nilai."""
    # Rata-rata = jumlah seluruh nilai dibagi banyaknya nilai
    return sum(daftar_nilai) / len(daftar_nilai)


def tentukan_status(rata_rata):
    """Menentukan status kelulusan berdasarkan rata-rata."""
    # Lulus jika rata-rata mencapai atau melebihi batas lulus
    if rata_rata >= BATAS_LULUS:
        return "LULUS"
    return "TIDAK LULUS"


def proses_data(data_mahasiswa):
    """Menambahkan rata-rata dan status ke setiap mahasiswa."""
    # Ulangi untuk setiap mahasiswa pada list
    for mhs in data_mahasiswa:
        mhs["rata_rata"] = hitung_rata_rata(mhs["nilai"])
        mhs["status"] = tentukan_status(mhs["rata_rata"])
    return data_mahasiswa


def cari_tertinggi(data_mahasiswa):
    """Mencari mahasiswa dengan rata-rata tertinggi."""
    # max() membandingkan berdasarkan nilai kunci "rata_rata"
    return max(data_mahasiswa, key=lambda mhs: mhs["rata_rata"])


def cari_terendah(data_mahasiswa):
    """Mencari mahasiswa dengan rata-rata terendah."""
    # min() membandingkan berdasarkan nilai kunci "rata_rata"
    return min(data_mahasiswa, key=lambda mhs: mhs["rata_rata"])


def tampilkan_tabel(data_mahasiswa):
    """Menampilkan seluruh data mahasiswa dalam bentuk tabel."""
    garis = "-" * 56
    print(garis)
    print(f"{'No':<4}{'Nama':<18}{'N1':>5}{'N2':>5}{'N3':>5}"
          f"{'Rata2':>8}  Status")
    print(garis)
    # enumerate() memberi nomor urut mulai dari 1
    for no, mhs in enumerate(data_mahasiswa, start=1):
        n1, n2, n3 = mhs["nilai"]
        print(f"{no:<4}{mhs['nama']:<18}"
              f"{n1:>5.0f}{n2:>5.0f}{n3:>5.0f}"
              f"{mhs['rata_rata']:>8.2f}  {mhs['status']}")
    print(garis)
