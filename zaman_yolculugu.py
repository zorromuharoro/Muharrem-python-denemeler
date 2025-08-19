from datetime import datetime, timedelta

class ZamanYolculugu:
    def __init__(self):
        self.mevcut_zaman = datetime.now()
        self.zaman_cizgisi = {}
        
    def yolculuk_yap(self, yil, ay, gun):
        hedef = datetime(yil, ay, gun)
        fark = hedef - self.mevcut_zaman
        yon = "ileri" if fark.total_seconds() > 0 else "geri"
        print(f"{abs(fark)} kadar {yon} gidiliyor...")
        self.mevcut_zaman = hedef
        return f"Şu anki zaman: {self.mevcut_zaman}"
    
    def olay_ekle(self, olay):
        if self.mevcut_zaman not in self.zaman_cizgisi:
            self.zaman_cizgisi[self.mevcut_zaman] = []
        self.zaman_cizgisi[self.mevcut_zaman].append(olay)
        print(f"'{olay}' olayı eklendi.")
    
    def olaylari_goster(self):
        for tarih, olaylar in sorted(self.zaman_cizgisi.items()):
            print(f"{tarih.date()}: {', '.join(olaylar)}")
    
zaman_makinesi = ZamanYolculugu()

while True:
    print("\n1: Zaman Yolculuğu Yap")
    print("2: Olay Ekle")
    print("3: Olayları Göster")
    print("4: Çıkış")
    secim = input("Seçiminiz (1-4): ")
    
    if secim == '1':
        yil = int(input("Yıl: "))
        ay = int(input("Ay: "))
        gun = int(input("Gün: "))
        print(zaman_makinesi.yolculuk_yap(yil, ay, gun))
    elif secim == '2':
        olay = input("Olay: ")
        zaman_makinesi.olay_ekle(olay)
    elif secim == '3':
        zaman_makinesi.olaylari_goster()
    elif secim == '4':
        print("Zaman yolculuğu sona erdi.")
        break
    else:
        print("Geçersiz seçim, tekrar deneyin.")