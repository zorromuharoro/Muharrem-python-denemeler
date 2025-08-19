import random
from typing import Dict

class LPGMapSensor:
    def __init__(self):
        self.map_basinci = 0.0
        self.atmosfer_basinci = 101.3
        
    def veri_oku(self, motor_devri: int, gaz_konumu: float) -> Dict:
        baz_basinc = self.atmosfer_basinci * (1 - (motor_devri / 15000))
        yuk_etkisi = (gaz_konumu / 100) * 0.3
        
        self.map_basinci = round(
            baz_basinc * (1 + yuk_etkisi) * random.uniform(0.95, 1.05),
            1
        )
        
        return {
            "basinc_kpa": self.map_basinci,
            "basinc_bar": round(self.map_basinci / 100, 2)
        }

class LPGEnjektör:
    def __init__(self, id: int):
        self.id = id
        self.ms_degeri = 0.0
        self.min_ms = 2.0
        self.max_ms = 20.0
    
    def ms_hesapla(self, benzin_ms: float, lpg_faktoru: float) -> float:
        self.ms_degeri = round(min(max(benzin_ms * lpg_faktoru, self.min_ms), self.max_ms), 2)
        return self.ms_degeri

class LPGKontrolUnitesi:
    def __init__(self, silindir_sayisi: int = 4):
        self.map_sensor = LPGMapSensor()
        self.enjektorler = [LPGEnjektör(i+1) for i in range(silindir_sayisi)]
        self.lpg_enerji_faktoru = 0.84
        
    def _benzin_ms_hesapla(self, devir: int, map_basinci: float, gaz: float) -> float:
        baz_ms = 2.0 + (map_basinci / 100) * 8
        devir_etkisi = 1 + (devir / 10000)
        return round(baz_ms * devir_etkisi * (1 + (gaz / 100) * 0.5), 2)
    
    def enjeksiyon_hesapla(self, motor_devri: int, gaz_konumu: float) -> Dict:
        map_veri = self.map_sensor.veri_oku(motor_devri, gaz_konumu)
        benzin_ms = self._benzin_ms_hesapla(motor_devri, map_veri["basinc_kpa"], gaz_konumu)
        lpg_faktoru = 1.15 * (1 + (map_veri["basinc_bar"] - 1) * 0.1) * self.lpg_enerji_faktoru
        
        enjektorler_data = []
        for enjektor in self.enjektorler:
            ms = enjektor.ms_hesapla(benzin_ms, lpg_faktoru)
            enjektorler_data.append({"id": enjektor.id, "ms": ms})
        
        return {
            "map": map_veri,
            "benzin_ms": benzin_ms,
            "lpg_faktoru": round(lpg_faktoru, 3),
            "enjektorler": enjektorler_data
        }

    def durum_raporu(self, motor_devri: int, gaz_konumu: float):
        veriler = self.enjeksiyon_hesapla(motor_devri, gaz_konumu)
        
        print(f"\nMotor: {motor_devri} RPM, Gaz: %{gaz_konumu}")
        print(f"MAP Basıncı: {veriler['map']['basinc_kpa']} kPa ({veriler['map']['basinc_bar']} Bar)")
        print(f"Benzin MS: {veriler['benzin_ms']} ms")
        print(f"LPG Faktörü: {veriler['lpg_faktoru']}")
        
        print("\nEnjektör MS Değerleri:")
        for enj in veriler['enjektorler']:
            print(f"Enjektör {enj['id']}: {enj['ms']} ms")

# Test
if __name__ == "__main__":
    ecu = LPGKontrolUnitesi(4)
    test_kosullari = [(800, 10), (2500, 40), (4000, 80)]
    
    for devir, gaz in test_kosullari:
        ecu.durum_raporu(devir, gaz)