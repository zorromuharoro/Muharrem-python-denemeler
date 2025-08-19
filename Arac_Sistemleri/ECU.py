import random

class ArabaEcu:
    def __init__(self):
        self.motor_calisma = False
        self.hiz = 0
        self.yakit_tüketimi = 0
        self.motor_sicakligi = 0
        
    
    def motoru_calistir(self):
        self.motor_calisma = True
        print("Motor çalıştırıldı.")
        
    def motoru_durdur(self):
        self.motor_calisma = False
        self.hiz = 0
        print("Motor durduruldu.")
        
    def veri_oku(self):
        if self.motor_calisma:
            self.hiz = random.randint(0, 120)
            self.yakit_tüketimi = random.uniform(0, 15)
            self.motor_sicakligi = random.randint(60, 110)
    
    def performans_optimize_et(self):
        if self.motor_calisma:
            if self.motor_sicakligi > 95:
                print("Motor sıcaklığı yüksek. Soğutma sistemi devrede.")
            
            if self.yakit_tüketimi >12:
                print("Yakıt tüketimi yüksek. Enjeksiyon sistemi optimize ediliyor.")
                
            if self.hiz > 100:
                print("Hız yüksek. Sürüş modu değiştiriliyor.")
    
    def durum_raporu(self):
        if self.motor_calisma:
            print(f"Hız: {self.hiz} km/s")
            print(f"Yakıt Tüketimi: {self.yakit_tüketimi:.2f} L/100km")
            print(f"Motor Sıcaklığı: {self.motor_sicakligi}°C")
        else:
            print("Motor çalışmıyor.")
    
hiz_limiti_kontrol_et = lambda hiz: "Hız limiti aşıldı!" if hiz >120 else "hız limiti içinde."

ecu = ArabaEcu()

for i in range(5):
    print(f"\n--- Döngü {i+1} ---")
    if i == 0:
        ecu.motoru_calistir()
        
    ecu.veri_oku()
    ecu.performans_optimize_et()
    ecu.durum_raporu()
    print(hiz_limiti_kontrol_et(ecu.hiz))
    
    while ecu.motor_sicakligi > 100:
        print("Motor aşırı ısındı! Soğuması bekleniyor...")
        ecu.motor_sicakligi -= 5
        
    if i ==4:
        ecu.motoru_durdur()
        
