import random
import time
from datetime import datetime
from typing import Dict, List

class LPGRegulator:
    def __init__(self):
        self.giris_basinci = 0.0
        self.cikis_basinci = 0.0
        self.gaz_sicakligi = 0.0
        self.su_sicakligi = 0.0
        
        self.hedef_cikis_basinci = 1.2
        self.ideal_sicaklik_araligi = (75, 85)
        
        self.min_giris_basinci = 2.0
        self.max_giris_basinci = 15.0
        self.min_cikis_basinci = 0.8
        self.max_cikis_basinci = 1.6
        
    def sensor_verileri_oku(self, motor_devri: int) -> Dict:
        baz_cikis = 10.0  # Temel giriş basıncı değeri
        
        self.giris_basinci = round(random.uniform(
            baz_cikis * 0.95,
            baz_cikis * 1.05
        ), 2)
        
        self.su_sicakligi = round(random.uniform(70, 90), 1)  # Gerçekçi sıcaklık aralığı
        
        return {
            "giris_basinci": self.giris_basinci,
            "cikis_basinci": self.cikis_basinci,
            "gaz_sicakligi": self.gaz_sicakligi,
            "su_sicakligi": self.su_sicakligi
        }
    
class RegulatorKontrolSistemi:
    def __init__(self):
        self.regulator = LPGRegulator()
        self.basinc_durumu = "Normal"
        self.sicaklik_durumu = "Normal"
        
        self.basinc_kontrol = lambda x: "Düşük" if x < 1.0  else "Yüksek" if x > 1.4 else "Normal"
        self.sicaklik_kontrol = lambda x: "Düşük" if x < 70 else "Yüksek" if x > 90 else "Normal"
        
    def basinc_ayari_hesapla(self, cikis_basinci: float) -> Dict:
        sapma = round(cikis_basinci - self.regulator.hedef_cikis_basinci, 3)
        ayar_onerileri = {
            "sapma": sapma,
            "yön": "saat yönünde" if sapma > 0 else "saat yönünün tersine",
            "tur_miktari": abs(round(sapma * 2, 1)),  # Her 0.5 bar için 1 tur
            "oncelik": "Acil" if abs(sapma) > 0.3 else "Normal" if abs(sapma) > 0.1 else "İzle"
        }
        
        return ayar_onerileri
    
    def durum_analizi(self, motor_devri: int) -> Dict:
        veriler = self.regulator.sensor_verileri_oku(motor_devri)
        
        # Basınç ve sıcaklık durumlarını kontrol et
        self.basinc_durumu = self.basinc_kontrol(veriler["cikis_basinci"])
        self.sicaklik_durumu = self.sicaklik_kontrol(veriler["su_sicakligi"])
        
        # Basınç ayar önerilerini hesapla
        ayar_onerileri = self.basinc_ayari_hesapla(veriler["cikis_basinci"])
        
        return {
            "veriler": veriler,
            "durumlar": {
                "basinc": self.basinc_durumu,
                "sicaklik": self.sicaklik_durumu
            },
            "ayar_onerileri": ayar_onerileri
        }

    def durum_raporu(self, motor_devri: int):
        analiz = self.durum_analizi(motor_devri)
        veriler = analiz["veriler"]
        
        print(f"\n=== LPG REGÜLATÖR DURUM RAPORU ===")
        print(f"Zaman: {datetime.now().strftime('%H:%M:%S')}")
        print(f"Motor Devri: {motor_devri} RPM")
        print("-" * 40)
        
        print("BASINÇ DEĞERLERİ:")
        print(f"  Tank Basıncı: {veriler['giris_basinci']} Bar")
        print(f"  Çıkış Basıncı: {veriler['cikis_basinci']} Bar")
        print(f"  Hedef Basınç: {self.regulator.hedef_cikis_basinci} Bar")
        print(f"  Basınç Durumu: {analiz['durumlar']['basinc']}")
        
        print("\nSICAKLIK DEĞERLERİ:")
        print(f"  Su Sıcaklığı: {veriler['su_sicakligi']}°C")
        print(f"  Gaz Sıcaklığı: {veriler['gaz_sicakligi']}°C")
        print(f"  Sıcaklık Durumu: {analiz['durumlar']['sicaklik']}")
        
        if analiz['durumlar']['basinc'] != "Normal":
            print("\nAYAR ÖNERİLERİ:")
            print(f"  Sapma: {analiz['ayar_onerileri']['sapma']} Bar")
            print(f"  Ayar Yönü: {analiz['ayar_onerileri']['yön']}")
            print(f"  Ayar Miktarı: {analiz['ayar_onerileri']['tur_miktari']} tur")
            print(f"  Öncelik: {analiz['ayar_onerileri']['oncelik']}")

# Test
if __name__ == "__main__":
    kontrol_sistemi = RegulatorKontrolSistemi()
    
    # Farklı motor devirlerinde test
    test_devirleri = [800, 2500, 4000]
    
    for devir in test_devirleri:
        kontrol_sistemi.durum_raporu(devir)
        time.sleep(2)