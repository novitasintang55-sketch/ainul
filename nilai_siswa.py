data_siswa = [
    {"nama": "Fahri", "nilai": [85, 78, 92]},
    {"nama": "Gita", "nilai": [70, 65, 75]},
    {"nama": "Hadi", "nilai": [90, 95, 88]},
    {"nama": "Ira", "nilai": [55, 60, 50]}
]

# Batas-batas Penilaian
BATAS_LULUS = 70  # Nilai rata-rata minimum untuk status LULUS
BATAS_A = 90
BATAS_B = 80
BATAS_C = 70
BATAS_D = 60

print("===================================================================")
print("             LAPORAN PENILAIAN SISWA LENGKAP ")
print(f"(Batas Lulus: {BATAS_LULUS})")
print("===================================================================")

# Perulangan FOR utama untuk setiap siswa
for siswa in data_siswa:
    nama = siswa["nama"]
    daftar_nilai = siswa["nilai"]
    
    # Menghitung Rata-rata
    total_nilai = sum(daftar_nilai) # Menggunakan fungsi sum() untuk menjumlahkan semua nilai
    rata_rata = total_nilai / len(daftar_nilai)
    
    # 1. Menentukan Status LULUS atau GAGAL (IF/ELSE)
    status = ""
    if rata_rata >= BATAS_LULUS:
        status = "**LULUS**"
    else:
        status = "GAGAL"

    # 2. Menentukan GRADE (A, B, C, D, E) (IF/ELIF/ELSE)
    grade = ""
    if rata_rata >= BATAS_A:
        grade = "A"
    elif rata_rata >= BATAS_B:
        grade = "B"
    elif rata_rata >= BATAS_C:
        grade = "C"
    elif rata_rata >= BATAS_D:
        grade = "D"
    else:
        grade = "E"
        
    # 3. Mencetak Hasil
    print(f"Nama Siswa  : {nama}")
    print(f"Rata-rata   : {rata_rata:.2f}") 
    print(f"Grade Nilai : **{grade}**")
    print(f"Status Akhir: {status}")
    print("-------------------------------------------------------------------")
    