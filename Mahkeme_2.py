import datetime
class TasinmazVekalet:
    def __init__(self, vekil, muvekkil, tasinmaz_bilgisi, yetki_listesi):
        self.vekil = vekil
        self.muvekkil = muvekkil
        self.tasinmaz_bilgisi = tasinmaz_bilgisi
        self.yetki_listesi = yetki_listesi
        self.verilis_tarihi = datetime.date.today()
        self.gecerlilik_suresi = 2  # Yıl cinsinden
    
    def vekalet_bilgisi(self):
        return f"{self.muvekkil} tarafından {self.vekil}'e verilen {self.tasinmaz_bilgisi} için vekalet"
    
    def gecerli_mi(self):
        bugun = datetime.date.today()
        bitis_tarihi = self.verilis_tarihi.replace(year=self.verilis_tarihi.year + self.gecerlilik_suresi)
        return bugun <= bitis_tarihi

def vekalet_olustur():
    vekil = input("Vekilin adı: ")
    muvekkil = input("Müvekkilin adı: ")
    tasinmaz = input("Taşınmaz bilgisi: ")
    
    print("Yetki listesi (her yetki için 'evet' veya 'hayır' yazın):")
    yetkiler = ["Satış", "Kiralama", "İpotek", "İfraz", "Tevhid"]
    yetki_listesi = []
    
    for yetki in yetkiler:
        cevap = input(f"{yetki} yetkisi varmı? (evet/hayır): ").lower()
        while cevap not in ["evet", "hayır"]:
            cevap = input("Lütfen 'evet' veya 'hayır' yazın: ").lower()
        yetki_listesi.append((yetki, cevap == "evet"))
    return TasinmazVekalet(vekil, muvekkil, tasinmaz, yetki_listesi)

vekaletler = []

while True:
    print("\n1. Yeni vekalet oluştur")
    print("2. Vekaletleri listele")
    print("3. Vekalet geçerliliğini kontrol et")
    print("4. Çıkış")
    
    secim = input("Seçiminiz (1-4): ")
    
    if secim == "1":
        vekaletler.append(vekalet_olustur())
        print("Vekalet oluşturuldu.")
    elif secim == "2":
        for i, vekalet in enumerate(vekaletler, 1):
            print(f"\n{i}. {vekalet.vekalet_bilgisi()}")
            print("Yetkiler:")
            
            for yetki, var_mi in vekalet.yetki_listesi:
                print(f"  - {yetki}: {'Var' if var_mi else 'Yok'}")
        
    elif secim == 3:
        if vekaletler:
            for i, vekalet in enumerate(vekalet, 1):
                gecerlilik= "Geçerli" if vekalet.gecerli_mi() else "Geçersiz"
                print(f"{i}. {vekalet.vekalet_bilgisi()}: {gecerlilik}")
                
        else:
            print("Henüz vekalet oluşturulmamış.")
    
    elif secim == '4':
        print("Program sonlandırılıyor...")
        break
    
    else:
        print("Geçersiz seçim. Lütfen tekrar deneyin.")