import random
import time
from datetime import datetime

class KnockSensor:
    def __init__(self):
        self.sensor_durumu = True
        self.vuruntu_esigi = 6.5
        self.silindir_sayisi = 4
        self.motor_devri = 0
        
        self.vuruntu_siddeti = lambda x: round(x * random.uniform(0.8, 1.2), 2)
        
    def vuruntu_olc(self, motor_devri: int) -> dict:
        self.motor_devri = motor_devri
        
        silindirler = {}
        for silindir in range(1, self.silindir_sayisi +1):
            sinyal = self.vuruntu_siddeti(random.uniform(0, 10))
            
            durum = self._vuruntu_analiz(sinyal)
            silindirler[f"silindir_{silindir}"] = {
                "sinyal": sinyal,
                "durum": durum
            }
            
        return silindirler
    
    def _vuruntu_analiz(self, sinyal: float) -> str:
        if sinyal > self.vuruntu_esigi:
            return "YÜKSEK VURUNTU"
        elif sinyal > self.vuruntu_esigi * 0.7:
            return "Hafif vuruntu"
        return "Normal"

class MotorKontrol:
    def __init__(self):
        self.knock_sensor = KnockSensor()
        self.atesleme_zamani = 0
    
    def atesleme_ayarla(self, vuruntu_durumu: str) -> float:
        if vuruntu_durumu == "YÜKSEK VURUNTU":
            self.atesleme_zamani -= 4
        elif vuruntu_durumu == "Hafif vuruntu":
            self.atesleme_zamani -= 2
        else:
            self.atesleme_zamani += 1 if self.atesleme_zamani < 0 else 0
        return self.atesleme_zamani
    
    def motor_durumu_rapor(self, motor_devri: int):
        vuruntu_verileri = self.knock_sensor.vuruntu_olc(motor_devri)
        
        print(f"\n=== KNOCK SENSÖR RAPORU ===")
        print(f"Zaman: {datetime.now().strftime('%H:%M:%S')}")
        print(f"Motor Devri: {motor_devri} RPM")
        print("-" * 35)        
        
        for silindir, veri in vuruntu_verileri.items():
            print(f"{silindir}:")
            print(f"  Sinyal: {veri['sinyal']} kHz")
            print(f"  Durum: {veri['durum']}")
            
            yeni_atesleme = self.atesleme_ayarla(veri["durum"])
            if veri["durum"] != "Normal":
                print(f"  Eylem: Ateşleme {abs(yeni_atesleme)}° geciktirildi")
        
        print(f"\nGüncel Ateşleme Zamanı: {self.atesleme_zamani}°")

# Test
if __name__ == "__main__":
    motor = MotorKontrol()
    
    test_devirleri = [2000, 3500, 5000]
    
    for devir in test_devirleri:
        motor.motor_durumu_rapor(devir)
        time.sleep(2)

