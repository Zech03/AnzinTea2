import random

def generate_soal():
    """Generate soal operasi matematika random"""
    operasi = random.choice(['+', '-', '*', '/'])
    angka1 = random.randint(1, 100)
    angka2 = random.randint(1, 100)
    
    # Untuk pembagian, pastikan hasilnya bilangan bulat
    if operasi == '/':
        # Tukar angka agar angka1 > angka2 dan divisible
        angka1, angka2 = max(angka1, angka2), min(angka1, angka2)
        if angka2 == 0:
            angka2 = 1
        # Pastikan pembagian menghasilkan bilangan bulat
        angka1 = angka2 * random.randint(1, 10)
    
    return angka1, operasi, angka2

def hitung_jawaban_benar(angka1, operasi, angka2):
    """Hitung jawaban yang benar dari soal"""
    if operasi == '+':
        return angka1 + angka2
    elif operasi == '-':
        return angka1 - angka2
    elif operasi == '*':
        return angka1 * angka2
    elif operasi == '/':
        return int(angka1 / angka2)

def tampilkan_soal(nomor_soal, angka1, operasi, angka2):
    """Tampilkan soal"""
    print(f"\nSoal {nomor_soal}: {angka1} {operasi} {angka2} = ?")

def hitung_skor_ronde(jumlah_benar):
    """Hitung skor ronde berdasarkan jumlah benar dari 10 soal"""
    return (jumlah_benar / 10) * 100

def jalankan_ronde(nomor_ronde):
    """Jalankan 1 ronde dengan 10 soal"""
    print(f"\n{'=' * 60}")
    print(f"  RONDE {nomor_ronde}")
    print(f"{'=' * 60}")
    print("Jawab 10 soal operasi matematika dengan benar!")
    print("(Pembagian akan menghasilkan bilangan bulat)\n")
    
    jumlah_benar = 0
    
    for nomor_soal in range(1, 11):
        angka1, operasi, angka2 = generate_soal()
        jawaban_benar = hitung_jawaban_benar(angka1, operasi, angka2)
        
        tampilkan_soal(nomor_soal, angka1, operasi, angka2)
        
        # Input jawaban user
        while True:
            try:
                jawaban_user = int(input("Jawaban Anda: "))
                break
            except ValueError:
                print("Input tidak valid! Masukkan angka bulat.")
        
        # Cek jawaban
        if jawaban_user == jawaban_benar:
            print("✓ BENAR!")
            jumlah_benar += 1
        else:
            print(f"✗ SALAH! Jawaban yang benar adalah {jawaban_benar}")
    
    # Hitung skor ronde
    skor_ronde = hitung_skor_ronde(jumlah_benar)
    
    print(f"\n{'-' * 60}")
    print(f"Hasil Ronde {nomor_ronde}:")
    print(f"Jumlah Benar: {jumlah_benar}/10")
    print(f"Skor Ronde {nomor_ronde}: {skor_ronde:.1f}")
    print(f"{'-' * 60}")
    
    return skor_ronde

def main():
    print("=" * 60)
    print("  SELAMAT DATANG DI GAME OPERASI MATEMATIKA")
    print("=" * 60)
    print("\nPeraturan:")
    print("- Ada 2 ronde dalam 1 permainan")
    print("- Tiap ronde terdiri dari 10 soal operasi matematika")
    print("- Operasi: Pertambahan, Pengurangan, Perkalian, Pembagian")
    print("- Skor tiap ronde: 0-100 (10 benar = 100)")
    print("- Skor akhir: Rata-rata skor 2 ronde")
    print()
    
    daftar_skor = []
    
    # Jalankan 2 ronde
    for nomor_ronde in range(1, 3):
        skor = jalankan_ronde(nomor_ronde)
        daftar_skor.append(skor)
        
        if nomor_ronde == 1:
            input("\nTekan Enter untuk melanjutkan ke Ronde 2...")
    
    # Hitung skor akhir (rata-rata)
    skor_akhir = sum(daftar_skor) / len(daftar_skor)
    
    # Tampilkan hasil akhir
    print(f"\n{'=' * 60}")
    print("  HASIL AKHIR PERMAINAN")
    print(f"{'=' * 60}")
    print(f"Skor Ronde 1: {daftar_skor[0]:.1f}")
    print(f"Skor Ronde 2: {daftar_skor[1]:.1f}")
    print(f"\nSkor Akhir (Rata-rata): {skor_akhir:.1f}")
    print(f"{'=' * 60}")
    
    # Tampilkan grade/penilaian
    if skor_akhir >= 90:
        penilaian = "🌟 SEMPURNA! Luar Biasa!"
    elif skor_akhir >= 80:
        penilaian = "⭐ BAGUS! Teruskan!"
    elif skor_akhir >= 70:
        penilaian = "👍 CUKUP BAIK! Tingkatkan!"
    elif skor_akhir >= 60:
        penilaian = "📚 LUMAYAN! Perlu latihan lagi!"
    else:
        penilaian = "💪 COBA LAGI! Jangan menyerah!"
    
    print(f"\nPenilaian: {penilaian}")
    print()

if __name__ == "__main__":
    main()
