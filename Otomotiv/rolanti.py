import random
import time

class C20NeMotor:
    def __init__(self):
        self.rolanti_devri = 800
        self.hedef_rolanti_devri = 850
        self.motor_sicakligi = 20
        self.hava_sicakligi = 20
        self.yakit_kalitesi = 85
        self.gaz_kelebeği_temizligi = 90
        self.oksijen_sensor_durumu = 90
    
    def motor_calistir(self):
        print("Motor çalıştırılıyor...")
        time.sleep(2)
        self.rolanti_devri = random.randint(700, 900)
        self.motor_sicakligi = 20
        print(f"Motor çalıştı. Mevcut rölanti devri: {self.rolanti_devri} RPM")
    
    def motor_isinma(self):
        print("Motor ısınıyor...")
        for _ in range(5):
            self.motor_sicakligi += random.randint(10, 20)
            self.rolanti_devri += random.randint(-50, 50)
            time.sleep(1)
            print(f"Motor sıcaklığı: {self.motor_sicakligi}°C, Rölanti devri: {self.rolanti_devri} RPM")
            
    def rolanti_ayarla(self):
        print("\nRölanti ayarı yapılıyor...")
        
        if self.gaz_kelebeği_temizligi < 80:
            print("Gaz kelebeği kirli. Temizlenmesi gerekiyor.")
            self.gaz_kelepcesi_temizle()
            
        if self.oksijen_sensor_durumu < 80:
            print("Oksijen sensörü arızalı olabilir. Kontrol edilmesi önerilir.")
        
        while abs(self.rolanti_devri - self.hedef_rolanti_devri) > 20:
            if self.rolanti_devri < self.hedef_rolanti_devri:
                print("Rölanti ayar vidası saat yönünde çevriliyor...")
                self.rolanti_devri += random.randint(10, 30)
            else:
                print("Rölanti ayar vidası saat yönünün tersine çevriliyor...")
                self.rolanti_devri -= random.randint(10, 30)
            time.sleep(1)
            print(f"Mevcut rölanti devri: {self.rolanti_devri} RPM")
            
        print(f"Rölanti ayarı tamamlandı. Son rölanti devri: {self.rolanti_devri} RPM")
    
    def gaz_kelebegi_temizle(self):
        print("Gaz kelebeği temizleniyor...")
        time.sleep(2)
        self.gaz_kelebeği_temizligi = random.randint(90, 100)  # Burada "gaz_kelepcesi_temizligi" yerine doğru isimlendirme
        print(f"Gaz kelebeği temizliği tamamlandı. Yeni temizlik oranı: {self.gaz_kelebeği_temizligi}%")

        
    def durum_raporu(self):
        return f"""
        Motor Durumu:
        -------------
        Rölanti Devri: {self.rolanti_devri} RPM
        Motor Sıcaklığı: {self.motor_sicakligi}°C
        Hava Sıcaklığı: {self.hava_sicakligi}°C
        Yakıt Kalitesi: {self.yakit_kalitesi}%
        Gaz Kelebeği Temizliği: {self.gaz_kelebeği_temizligi}%
        Oksijen Sensör Durumu: {self.oksijen_sensor_durumu}%
        """

def main():
    motor = C20NeMotor()
    
    while True:
        print("\n1. Motoru Çalıştır")
        print("2. Motoru Isıt")
        print("3. Rölanti Ayarı Yap")
        print("4. Durum Raporu")
        print("5. Çıkış")
        
        secim = input("Seçiminiz (1-5): ")
        
        if secim == "1":
            motor.motor_calistir()
        elif secim == "2":
            motor.motor_isinma()
        elif secim == "3":
            motor.rolanti_ayarla()
        elif secim == "4":
            print(motor.durum_raporu())
        elif secim == "5":
            print("Programdan çıkılıyor...")
            break
        else:
            print("Geçersiz seçim. Lütfen tekrar deneyin.")

if __name__ == "__main__":
    main()