class Hata(Exception):
    pass

class Cihaz:
    def __init__(self, ad, watt):
        self.ad = ad
        self.watt = watt
        self.acik = False
        self.calisma_suresi = 0  # Saat cinsinden

    def __str__(self):
        return f"{self.ad} | {'🟢 Açık' if self.acik else '🔴 Kapalı'} | {self.watt}W"
    
    def toggle(self):
        self.acik = not self.acik
        print(f"{self.ad} {'Açıldı' if self.acik else 'Kapandı'}")
    
    def enerji_tuketimi(self):
        return self.watt * self.calisma_suresi if self.acik else 0
    
    def durum_bilgisi(self):
        return f"""
Cihaz: {self.ad}
Durum: {'🟢 Açık' if self.acik else '🔴 Kapalı'}
Güç: {self.watt}W
Çalışma Süresi: {self.calisma_suresi} saat
Toplam Enerji Tüketimi: {self.enerji_tuketimi()} Wh
"""

def yetkili_mi(func):
    def wrapper(self, *args, **kwargs):
        if not kullanici_yetkili:
            raise Hata("Yetkisiz erişim!")
        return func(self, *args, **kwargs)
    return wrapper

class AkilliAmpul(Cihaz):
    def __init__(self, ad, watt, parlaklik):
        super().__init__(ad, watt)
        self.parlaklik = max(0, min(parlaklik, 100))
    
    @yetkili_mi
    def parlaklik_ayarla(self, deger):
        self.parlaklik = max(0, min(deger, 100))
        print(f"{self.ad} parlaklık: %{self.parlaklik}")
    
    def durum_bilgisi(self):
        return f"""
{super().durum_bilgisi()}
Parlaklık: %{self.parlaklik}
"""

def main():
    global kullanici_yetkili
    try:
        kullanici_yetkili = input("Admin misin? (e/h): ").lower() == 'e'
        
        cihazlar = [
            Cihaz("Klima", 1500),
            AkilliAmpul("Led Lamba", 20, 80)
        ]
        
        # Cihazları test et
        for cihaz in cihazlar:
            print("\nCihaz Durumu:")
            print(cihaz.durum_bilgisi())
            
            cihaz.toggle()
            cihaz.calisma_suresi = 2  # 2 saat çalıştığını varsayalım
            
            if isinstance(cihaz, AkilliAmpul):
                try:
                    cihaz.parlaklik_ayarla(75)
                except Hata as h:
                    print(f"Parlaklık ayarlanamadı: {h}")
            
            print("\nGüncel Durum:")
            print(cihaz.durum_bilgisi())
            
            print(f"Toplam Enerji Tüketimi: {cihaz.enerji_tuketimi()} Wh")

    except Exception as e:
        print(f"Beklenmeyen bir hata oluştu: {e}")

if __name__ == "__main__":
    main()