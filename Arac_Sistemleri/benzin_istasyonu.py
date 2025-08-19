class BenzinSayaci:
    def __init__(self):
        self.depo_kapasite = 50
        self.mevcut_benzin = 45
        self.yakit_tuketimi = 0.08
        self.toplam_km = 0
        self.rezerv_seviye = 5
        
    def yolculuk_yap(self, mesafe, hiz):
        if self.mevcut_benzin <=0:
            return "Yakıt bitti!"
        tuketim = self.yakit_tuketimi * (1 + ((hiz - 90) / 100) if hiz > 90 else 1)
        gerekli_yakit = mesafe * tuketim
        
        if gerekli_yakit <= self.mevcut_benzin:
            self.mevcut_benzin -= gerekli_yakit
            self.toplam_km += mesafe
            return self.durum_raporu()
        return "Yetersiz yakıt!"
    
    def yakit_ekle(self, miktar):
        if (self.mevcut_benzin + miktar) > self.depo_kapasite:
            self.mevcut_benzin = self.depo_kapasite
            return "Depo doldu!"
        self.mevcut_benzin += miktar
        return f"{miktar}L eklendi. Yeni durum: {self.mevcut_benzin}L"
    
    def durum_raporu(self):
        return f"""
        YAKIT DURUMU
        ------------
        Mevcut: {self.mevcut_benzin:.1f}L
        Toplam Yol: {self.toplam_km:.1f} km
        Menzil: {(self.mevcut_benzin / self.yakit_tuketimi):.1f} km
        Durum: {'REZERV!' if self.mevcut_benzin <= self.rezerv_seviye else 'Normal'}
        """

def main():
    sayac = BenzinSayaci()
    while True:
        print("\n1:Yolculuk 2:Yakıt Ekle 3:Durum 4:Çıkış")
        secim = input("Seçim: ")
        
        if secim == '1':
            print(sayac.yolculuk_yap(float(input("Mesafe(km): ")), 
                                   float(input("Hız(km/s): "))))
        elif secim == '2':
            print(sayac.yakit_ekle(float(input("Miktar(L): "))))
        elif secim == '3':
            print(sayac.durum_raporu())
        elif secim == '4':
            break

if __name__ == "__main__":
    main()