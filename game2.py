import random

def tampilkan_pilihan_komputer(pilihan):
    """Menampilkan pilihan komputer"""
    pilihan_dict = {
        1: "Batu",
        2: "Gunting",
        3: "Kertas"
    }
    return pilihan_dict.get(pilihan, "Tidak Valid")

def tampilkan_pilihan_pemain(pilihan):
    """Menampilkan pilihan pemain"""
    pilihan_dict = {
        "batu": "Batu",
        "gunting": "Gunting",
        "kertas": "Kertas"
    }
    return pilihan_dict.get(pilihan.lower(), "Tidak Valid")

def konversi_pilihan_pemain(pilihan):
    """Konversi input pemain ke angka"""
    pilihan_dict = {
        "batu": 1,
        "gunting": 2,
        "kertas": 3
    }
    return pilihan_dict.get(pilihan.lower(), -1)

def tentukan_pemenang(pilihan_pemain, pilihan_komputer):
    """
    Tentukan pemenang satu ronde
    Return: 1 jika pemain menang, -1 jika komputer menang, 0 jika seri
    """
    if pilihan_pemain == pilihan_komputer:
        return 0  # Seri
    
    # Pemain menang
    if (pilihan_pemain == 1 and pilihan_komputer == 2) or \
       (pilihan_pemain == 2 and pilihan_komputer == 3) or \
       (pilihan_pemain == 3 and pilihan_komputer == 1):
        return 1
    
    # Komputer menang
    return -1

def tampilkan_hasil_ronde(ronde, pemain_pilihan, komputer_pilihan, hasil):
    """Tampilkan hasil satu ronde"""
    hasil_text = {
        1: "PEMAIN MENANG!",
        -1: "KOMPUTER MENANG!",
        0: "SERI!"
    }
    
    print(f"\n--- Ronde {ronde} ---")
    print(f"Pemain memilih: {tampilkan_pilihan_pemain(pemain_pilihan)}")
    print(f"Komputer memilih: {tampilkan_pilihan_komputer(komputer_pilihan)}")
    print(f"Hasil: {hasil_text[hasil]}")

def main():
    print("=" * 50)
    print("  SELAMAT DATANG DI GAME SUIT JEPANG")
    print("  Batu vs Gunting vs Kertas")
    print("=" * 50)
    print("\nPeraturan:")
    print("- Main sebanyak 5 ronde")
    print("- Siapa yang menang 3 kali lebih dulu = JUARA")
    print("- Atau jika sudah 5 ronde selesai, yang paling banyak menang = JUARA")
    print()
    
    skor_pemain = 0
    skor_komputer = 0
    ronde = 0
    
    while ronde < 5:
        ronde += 1
        print(f"\n{'=' * 50}")
        print(f"RONDE {ronde} (Skor - Pemain: {skor_pemain}, Komputer: {skor_komputer})")
        print(f"{'=' * 50}")
        
        # Input pemain
        while True:
            pilihan = input("Masukkan pilihan Anda (Batu/Gunting/Kertas): ")
            pilihan_angka = konversi_pilihan_pemain(pilihan)
            if pilihan_angka != -1:
                break
            print("Input tidak valid! Silakan masukkan: Batu, Gunting, atau Kertas")
        
        # Pilihan komputer
        komputer_pilihan = random.randint(1, 3)
        
        # Tentukan pemenang ronde
        hasil = tentukan_pemenang(pilihan_angka, komputer_pilihan)
        
        # Tampilkan hasil ronde
        tampilkan_hasil_ronde(ronde, pilihan, komputer_pilihan, hasil)
        
        # Update skor
        if hasil == 1:
            skor_pemain += 1
        elif hasil == -1:
            skor_komputer += 1
        
        # Cek apakah sudah ada pemenang (skor 3-0)
        if skor_pemain == 3 or skor_komputer == 3:
            break
    
    # Tampilkan hasil akhir
    print(f"\n{'=' * 50}")
    print("  GAME SELESAI!")
    print(f"{'=' * 50}")
    print(f"Skor Akhir - Pemain: {skor_pemain}, Komputer: {skor_komputer}")
    
    if skor_pemain > skor_komputer:
        print("\n🎉 SELAMAT! PEMAIN MENANG! 🎉")
    elif skor_komputer > skor_pemain:
        print("\n😢 KOMPUTER MENANG! COBA LAGI YUK! 😢")
    else:
        print("\n🤝 HASIL SERI! PERMAINAN YANG SERU! 🤝")
    
    print()

if __name__ == "__main__":
    main()
