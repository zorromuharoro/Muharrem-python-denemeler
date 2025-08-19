import random

def kelime_sec():
    """Rastgele bir kelime seç"""
    kelimeler = ["python", "programlama", "yapayzeka", "teknoloji", "geliştirme"]
    return random.choice(kelimeler)

def durum_goster(kelime, tahminler):
    """Doğru tahmin edilen harfleri göster"""
    return " ".join([harf if harf in tahminler else "_" for harf in kelime])

def oyun():
    kelime = kelime_sec()
    tahminler = set()
    hak = 7
    
    print("🎮 Kelime Tahmin Oyunu Başladı!")
    print(durum_goster(kelime, tahminler))
    
    while hak > 0:
        tahmin = input("\nBir harf tahmin edin: ").lower()
        
        if not tahmin.isalpha() or len(tahmin) != 1:
            print("❌ Geçersiz giriş! Tek harf girin.")
            continue
        if tahmin in tahminler:
            print("⚠️ Bu harfi zaten denediniz!")
            continue
        tahminler.add(tahmin)
        
        if tahmin in kelime:
            print("✅ Doğru tahmin!")
        else:
            hak -= 1
            print(f"❌ Yanlış! Kalan hak: {hak}")
        print(durum_goster(kelime, tahminler))
        
        if "_" not in durum_goster(kelime, tahminler):
            print(f"\n🎉 Tebrikler! Kelime: {kelime}")
            return
    print(f"\n💥 Kaybettiniz! Doğru kelime: {kelime}")

if __name__ == "__main__":
    oyun()