def sezar_sifreleme(metin, anahtar):
    sifreli = ""
    for harf in metin:
        if harf.isalpha():
            ascii_offset = 65 if harf.isupper() else 97
            sifreli += chr((ord(harf) - ascii_offset + anahtar) % 26 + ascii_offset)
        else:
            sifreli += harf
    return sifreli

def sezar_coz(sifreli_metin, anahtar):
    return sezar_sifreleme(sifreli_metin, -anahtar)

while True:
    print("\n1. Şifrele")
    print("2. Şifre Çöz")
    print("3. Çıkış")
    
    secim = input("Seçiminiz (1/2/3): ")
    
    if secim == "3":
        print("Programdan çıkılıyor...")
        break
    if secim in ("1", "2"):
        metin = input("Metni girin: ")
        anahtar = int(input("Anahtar sayısını girin (1-25): "))
        
        if secim == "1":
            sonuc = sezar_sifreleme(metin, anahtar)
            print(f"Şifrelenmiş metin: {sonuc}")
        else:
            sonuc = sezar_coz(metin, anahtar)
            print(f"Çözülmüş metin: {sonuc}")
    else:
        print("Geçersiz seçim. Lütfen tekrar deneyin.")