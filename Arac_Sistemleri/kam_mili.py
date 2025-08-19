class Motor:
    def __init__(self):
        self.emme_acilma = 0
        self.emme_kapanma = 0
        self.egzoz_acilma = 0
        self.egzoz_kapanma = 0
        self.overlap = 0
        self._motor_devri = 1000

    @property
    def motor_devri(self):
        return self._motor_devri
    
    @motor_devri.setter
    def motor_devri(self, devir):
        if 800 <= devir <= 8500:
            self._motor_devri = devir
        else:
            raise ValueError("Motor devri 800-8500 RPM arasında olmalıdır!")

class KamMili:
    def __init__(self, lift=0, duration=0):
        self.lift = lift  # Kam yüksekliği (mm)
        self.duration = duration  # Kam süresi (derece)
        
    def kam_hesapla(self, krank_derecesi):
        # Basit bir sinüs fonksiyonu ile kam profilini hesapla
        import math
        if 0 <= krank_derecesi <= self.duration:
            return self.lift * math.sin((krank_derecesi/self.duration) * math.pi)
        return 0

class ValfZamanlama:
    def __init__(self):
        self.motor = Motor()
        self.emme_kam = KamMili(lift=11.2, duration=260)
        self.egzoz_kam = KamMili(lift=10.8, duration=252)
    
    def valf_durumu_hesapla(self, krank_derecesi):
        # Emme valfi hesaplama
        emme_aciklik = self.emme_kam.kam_hesapla(krank_derecesi % 720)
        
        # Egzoz valfi hesaplama (180 derece faz farklı)
        egzoz_aciklik = self.egzoz_kam.kam_hesapla((krank_derecesi + 360) % 720)
        
        return emme_aciklik, egzoz_aciklik

    def zamanlama_analizi(self):
        print("\nValf Zamanlama Analizi:")
        print("-" * 40)
        
        # Lambda kullanarak açıklık değerlerini formatlama
        format_aciklik = lambda x: f"{x:.2f}mm" if x > 0 else "Kapalı"
        
        # For döngüsü ile krank mili pozisyonlarını kontrol
        for derece in range(0, 720, 90):
            emme, egzoz = self.valf_durumu_hesapla(derece)
            print(f"Krank: {derece}°")
            print(f"Emme Valfi: {format_aciklik(emme)}")
            print(f"Egzoz Valfi: {format_aciklik(egzoz)}")
            print("-" * 40)

def main():
    # While döngüsü ile kullanıcı arayüzü
    valf_sistem = ValfZamanlama()
    while True:
        print("\n1- Anlık Valf Durumu Kontrol")
        print("2- Tam Zamanlama Analizi")
        print("3- Motor Devri Değiştir")
        print("4- Çıkış")
        
        secim = input("Seçiminiz (1-4): ")
        
        if secim == "1":
            try:
                derece = float(input("Krank mili derecesi (0-720): "))
                emme, egzoz = valf_sistem.valf_durumu_hesapla(derece)
                print(f"\nEmme Valfi Açıklığı: {emme:.2f}mm")
                print(f"Egzoz Valfi Açıklığı: {egzoz:.2f}mm")
            except ValueError:
                print("Geçersiz değer girdiniz!")
                
        elif secim == "2":
            valf_sistem.zamanlama_analizi()
            
        elif secim == "3":
            try:
                yeni_devir = int(input("Yeni motor devrini girin (RPM): "))
                valf_sistem.motor.motor_devri = yeni_devir
                print(f"Motor devri {yeni_devir} RPM'e ayarlandı.")
            except ValueError as e:
                print(f"Hata: {e}")
                
        elif secim == "4":
            print("Program sonlandırılıyor...")
            break
            
        else:
            print("Geçersiz seçim!")

if __name__ == "__main__":
    main()