from datetime import datetime
import time

class GiyotinMakinasi:
    def __init__(self):
        self.guc_durumu = False
        self.bicak_pozisyonu = "yukari"
        self.kesim_sayaci = 0
        self.basinc = 0
        self.mukavva_kalinlik = 0
        self.kesim_uzunlugu = 0
        self.acil_durum = False
        self._bakim_tarihi = datetime.now()

    @property
    def bakim_durumu(self):
        gun_farki = (datetime.now() - self._bakim_tarihi).days
        return "Bakım Gerekli!" if gun_farki > 30 else f"Sonraki bakıma {30 - gun_farki} gün var"

    def guc_ac(self):
        if not self.acil_durum:
            self.guc_durumu = True
            return "Makina çalıştırıldı"
        return "ACİL DURUM AKTİF! Makina çalıştırılamaz"

    def mukavva_ayarla(self, kalinlik, uzunluk):
        try:
            assert 0.1 <= kalinlik <= 5.0, "Kalınlık 0.1-5.0 mm arasında olmalı"
            assert 1 <= uzunluk <= 100, "Uzunluk 1-100 cm arasında olmalı"
            self.mukavva_kalinlik = kalinlik
            self.kesim_uzunlugu = uzunluk
            return self.basinc_hesapla()
        except AssertionError as e:
            return str(e)

    def basinc_hesapla(self):
        # Kalınlığa göre gerekli basıncı hesapla
        self.basinc = self.mukavva_kalinlik * 20  # Her 1mm için 20 birim basınç
        return f"Gerekli basınç: {self.basinc} bar"

    def kesim_yap(self):
        if not self.guc_durumu:
            return "Makina kapalı!"
        
        if self.mukavva_kalinlik == 0 or self.kesim_uzunlugu == 0:
            return "Önce mukavva ayarlarını yapın!"

        print("Kesim başlıyor...")
        for i in range(3):  # Kesim simülasyonu
            time.sleep(1)
            print(f"Kesim aşaması: {i+1}/3")
            
        self.kesim_sayaci += 1
        return self._kesim_raporu()

    def _kesim_raporu(self):
        return f"""
        Kesim Tamamlandı!
        ----------------
        Kesilen Mukavva Kalınlığı: {self.mukavva_kalinlik} mm
        Kesim Uzunluğu: {self.kesim_uzunlugu} cm
        Uygulanan Basınç: {self.basinc} bar
        Toplam Kesim Sayısı: {self.kesim_sayaci}
        """

class KesimIslemleri:
    def __init__(self):
        self.makina = GiyotinMakinasi()
        self.kesim_listesi = []

    def toplu_kesim(self, kesim_listesi):
        """
        kesim_listesi format: [(kalınlık, uzunluk), ...]
        """
        self.makina.guc_ac()
        
        for kalinlik, uzunluk in kesim_listesi:
            print(f"\nYeni Kesim Ayarları: {kalinlik}mm x {uzunluk}cm")
            self.makina.mukavva_ayarla(kalinlik, uzunluk)
            self.kesim_listesi.append(self.makina.kesim_yap())

def main():
    islemler = KesimIslemleri()
    
    kesimler = [
        (2.5, 50),
        (1.8, 30),
        (3.0, 75)
    ]
    
    print("Toplu Kesim Başlatılıyor...")
    islemler.toplu_kesim(kesimler)
    
    print("\nKesim Geçmişi:")
    for i, kesim in enumerate(islemler.kesim_listesi, 1):
        print(f"\nKesim #{i}{kesim}")
    
    print("\nBakım Durumu:", islemler.makina.bakim_durumu)

if __name__ == "__main__":
    main()