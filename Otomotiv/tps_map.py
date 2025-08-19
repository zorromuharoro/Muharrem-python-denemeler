import random
from typing import Dict, List
import time

class TPSensor:
    def __init__(self):
        self.gaz_konumu = 0  # 0-100 arası değer
        self.voltaj = 0      # 0-5V arası
        self.hata_durumu = False
        
    def veri_oku(self) -> Dict[str, float]:
        # Gerçek sensörü simüle ediyoruz
        self.gaz_konumu = round(random.uniform(0, 100), 1)
        # Gaz konumunu 0-5V aralığına dönüştür
        self.voltaj = round((self.gaz_konumu * 5) / 100, 2)
        
        return {
            "konum": self.gaz_konumu,
            "voltaj": self.voltaj
        }

class MAPSensor:
    def __init__(self):
        self.basinc = 0      # kPa
        self.voltaj = 0      # 0-5V
        self.hata_durumu = False
        
    def veri_oku(self, motor_devri: int) -> Dict[str, float]:
        # Motor devrine göre MAP basıncını simüle et
        baz_basinc = 101.3 * (1 - (motor_devri / 15000))
        self.basinc = round(random.uniform(baz_basinc * 0.9, baz_basinc * 1.1), 1)
        self.voltaj = round((self.basinc * 5) / 120, 2)
        
        return {
            "basinc": self.basinc,
            "voltaj": self.voltaj
        }

class YakitKontrolUnitesi:
    def __init__(self):
        self.tps = TPSensor()
        self.map = MAPSensor()
        self.yakit_haritasi = {}
        self.motor_devri = 0
        
        # Lambda ile yakıt miktarı hesaplama (mg/stroke)
        self.yakit_hesapla = lambda map, tps, devir: round(
            (map * 0.15) * (1 + tps/100) * (devir/3000) * random.uniform(0.95, 1.05), 2
        )
        
        self._yakit_haritasi_olustur()
    
    def _yakit_haritasi_olustur(self):
        # 3 boyutlu yakıt haritası (MAP, TPS, RPM)
        map_noktalari = [30, 50, 70, 90, 110]  # kPa
        tps_noktalari = [0, 25, 50, 75, 100]   # %
        rpm_noktalari = [1000, 2000, 3000, 4000, 5000]  # RPM
        
        self.yakit_haritasi = {
            rpm: {
                map_basinci: {
                    tps: self.yakit_hesapla(map_basinci, tps, rpm)
                    for tps in tps_noktalari
                }
                for map_basinci in map_noktalari
            }
            for rpm in rpm_noktalari
        }
    
    def yakit_miktar_hesapla(self, motor_devri: int) -> Dict:
        self.motor_devri = motor_devri
        tps_veri = self.tps.veri_oku()
        map_veri = self.map.veri_oku(motor_devri)
        
        # En yakın harita değerlerini bul
        yakit_miktari = self.yakit_hesapla(
            map_veri["basinc"],
            tps_veri["konum"],
            motor_devri
        )
        
        return {
            "tps": tps_veri,
            "map": map_veri,
            "yakit": yakit_miktari
        }

    def durum_raporu(self, motor_devri: int):
        veriler = self.yakit_miktar_hesapla(motor_devri)
        
        print("\n=== YAKIT KONTROL SİSTEMİ RAPORU ===")
        print(f"Motor Devri: {motor_devri} RPM")
        print("-" * 40)
        
        print("TPS Sensör:")
        print(f"  Gaz Konumu: %{veriler['tps']['konum']}")
        print(f"  Voltaj: {veriler['tps']['voltaj']}V")
        
        print("\nMAP Sensör:")
        print(f"  Basınç: {veriler['map']['basinc']} kPa")
        print(f"  Voltaj: {veriler['map']['voltaj']}V")
        
        print("\nYakıt Kontrolü:")
        print(f"  Enjeksiyon Miktarı: {veriler['yakit']} mg/stroke")
        
        # Motor yükü hesaplama
        motor_yuku = (veriler['map']['basinc'] / 101.3) * 100
        print(f"  Motor Yükü: %{round(motor_yuku, 1)}")
        
        # Çalışma modu belirleme
        if veriler['tps']['konum'] < 20:
            mod = "Rölanti/Ekonomi"
        elif veriler['tps']['konum'] > 80:
            mod = "Tam Yük"
        else:
            mod = "Normal Sürüş"
        print(f"  Çalışma Modu: {mod}")

# Test
if __name__ == "__main__":
    ecu = YakitKontrolUnitesi()
    
    # Farklı motor devirlerinde test
    test_devirleri = [800, 2500, 6000]
    
    for devir in test_devirleri:
        ecu.durum_raporu(devir)
        time.sleep(2)  # 2 saniye bekle