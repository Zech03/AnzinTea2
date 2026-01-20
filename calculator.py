def tambah(a, b):
    """Pertambahan"""
    return a + b

def kurang(a, b):
    """Pengurangan"""
    return a - b

def kali(a, b):
    """Perkalian"""
    return a * b

def bagi(a, b):
    """Pembagian"""
    if b == 0:
        return "Error: Tidak boleh dibagi dengan 0"
    return a // b

def tampilkan_menu():
    """Tampilkan menu pilihan operasi"""
    print("\n" + "=" * 50)
    print("  KALKULATOR SEDERHANA BILANGAN BULAT")
    print("=" * 50)
    print("Pilih operasi:")
    print("1. Pertambahan (+)")
    print("2. Pengurangan (-)")
    print("3. Perkalian (*)")
    print("4. Pembagian (/)")
    print("5. Keluar")
    print("=" * 50)

def main():
    while True:
        tampilkan_menu()
        pilihan = input("Masukkan pilihan (1-5): ")
        
        if pilihan == '5':
            print("\nTerima kasih telah menggunakan kalkulator. Sampai jumpa!")
            break
        
        if pilihan not in ['1', '2', '3', '4']:
            print("Pilihan tidak valid! Silakan pilih 1-5.")
            continue
        
        # Input angka
        try:
            angka1 = int(input("Masukkan angka pertama: "))
            angka2 = int(input("Masukkan angka kedua: "))
        except ValueError:
            print("Input tidak valid! Silakan masukkan bilangan bulat.")
            continue
        
        # Proses operasi
        if pilihan == '1':
            hasil = tambah(angka1, angka2)
            operasi = "+"
        elif pilihan == '2':
            hasil = kurang(angka1, angka2)
            operasi = "-"
        elif pilihan == '3':
            hasil = kali(angka1, angka2)
            operasi = "*"
        elif pilihan == '4':
            hasil = bagi(angka1, angka2)
            operasi = "/"
        
        # Tampilkan hasil
        print(f"\nHasil: {angka1} {operasi} {angka2} = {hasil}")
        
        input("Tekan Enter untuk melanjutkan...")

if __name__ == "__main__":
    main()
