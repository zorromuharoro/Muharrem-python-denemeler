class Urun:
    def __init__(self, isim, fiyat):
        self.isim = isim
        self.fiyat = fiyat


class Sepet:
    def __init__(self):
        self.urunler = []

    def urun_ekle(self, urun, adet):
        self.urunler.append((urun, adet))

    def toplam_fiyat(self):
        toplam = 0
        for urun, adet in self.urunler:
            toplam = urun.fiyat * adet
            return toplam

    def sepeti_goruntule(self):
        if not self.urunler:
            print("Sepetiniz boş.")
        else:
            print("Sepetinizdeki ürünler: ")
            for urun, adet in self.urunler:
                print(f"- {urun.isim} (Adet: {adet}) - {urun.fiyat * adet} TL")
            print(f"Toplam Fiyat: {self.toplam_fiyat()} TL")


elma = Urun("Elma", 3)
muz = Urun("Muz", 5)
ekmek = Urun("Ekmek", 2.5)

sepet = Sepet()

while True:
    print("\nÜrünler:")
    print("1. Elma - 3 TL")
    print("2. Muz - 5 TL")
    print("3. Ekmek - 2.5 TL")
    urun_secim = input("Bir ürün seçiniz (1-3): ")
    if urun_secim == "1":
        urun = elma
    elif urun_secim == "2":
        urun = muz
    elif urun_secim == "3":
        urun = ekmek
    else:
        print("Geçersiz seçim, lütfen tekrar deneyin.")
        continue
    adet = int(input("Adet giriniz: "))
    sepet.urun_ekle(urun, adet)
    print(f"{adet} adet {urun.isim} sepete eklendi.")
    print("\nNe yapmak istersiniz?")
    print("1. Alışverişe devam et")
    print("2. Sepeti görüntüle")
    print("3. Alışverişi tamamla")
    secim = input("Seçiminiz (1-3): ")
    if secim == "1":
        continue
    elif secim == "2":
        sepet.sepeti_goruntule()
    elif secim == "3":
        print("Alışveriş tamamlandı. Teşekkür ederiz!")
        break
    else:
        print("Geçersiz seçim, lütfen tekrar deneyin.")
