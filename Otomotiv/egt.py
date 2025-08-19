import random
import time

class EGTSensoru:
    def __init__(self):
        self.min_sicaklik = 100  # Minimum sıcaklık (Celsius)
        self.maks_sicaklik = 900  # Maksimum sıcaklık (Celsius)
        self.mevcut_sicaklik = 100
        self.uyari_sicakligi = 750
        self.kritik_sicaklik = 850
        self.motor_yuku = 0

    def sicaklik_oku(self):
        yuk_faktoru = self.motor_yuku / 100
        sicaklik_artisi = random.uniform(0, 10) * yuk_faktoru
        self.mevcut_sicaklik = min(self.maks_sicaklik, self.mevcut_sicaklik + sicaklik_artisi)
        return round(self.mevcut_sicaklik, 1)
    
    def motor_yuku_ayarla(self, yuk):
        self.motor_yuku = max(0, min(100, yuk))
        
    def sicaklik_kontrol(self):
        if self.mevcut_sicaklik >= self.kritik_sicaklik:
            return "KRİTİK: Sıcaklık çok yüksek! Motoru hemen kapatın!"
        elif self.mevcut_sicaklik >= self.uyari_sicakligi:
            return "UYARI: Sıcaklık yükseliyor. Motor yükünü azaltın."
        else:
            return "Normal: Sıcaklık kabul edilebilir sınırlar içinde."
    
def ana_program():
    sensor = EGTSensoru()
    print("EGT Sensörü Simülasyonu")
    print("------------------------")
        
    while True:
        sicaklik = sensor.sicaklik_oku()
        durum = sensor.sicaklik_kontrol()
            
        print(f"\nEgzoz Gazı Sıcaklığı: {sicaklik}°C")
        print(f"Durum: {durum}")
        print(f"Motor Yükü: %{sensor.motor_yuku}")
            
        secim = input("\nDevam etmek için Enter'a basın, motor yükünü değiştirmek için 'y', çıkmak için 'q': ")
        if secim.lower() == 'q':
            break
        elif secim.lower() == 'y':
            yeni_yuk = int(input("Yeni motor yükünü girin (0-100): "))
            sensor.motor_yuku_ayarla(yeni_yuk)
            
        time.sleep(1)

if __name__ == "__main__":
    ana_program()
