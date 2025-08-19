import random
import time

class LpgEcuSistemi:
    def __init__(self):
        self.yakit_tipi = "benzin"
        self.motor_devri = 0
        self.gaz_pedali_pozisyonu = 0
        self.motor_sicakligi = 0
        self.lpg_seviyesi = 100
        self.benzin_seviyesi = 100

    def yakit_sec(self, yakit):
        if yakit in ["lpg", "benzin"]:
            self.yakit_tipi = yakit
            print(f"Yakıt tipi {yakit.upper()} olarak değiştirildi.")
        else:
            print("Geçersiz yakıt tipi. 'lpg' veya 'benzin' seçin.")

    def motor_calistir(self):
        self.motor_devri = 800
        self.motor_sicakligi = 20
        print("Motor çalıştırıldı.")

    def gaz_pedali_simulasyonu(self):
        self.gaz_pedali_pozisyonu = random.randint(0, 100)
        self.motor_devri = 800 + (self.gaz_pedali_pozisyonu * 50)
        self.motor_sicakligi += random.randint(0, 2)
        
        if self.yakit_tipi == "lpg":
            self.lpg_seviyesi -= 0.1 * (self.gaz_pedali_pozisyonu / 100)
        else:
            self.benzin_seviyesi -= 0.08 * (self.gaz_pedali_pozisyonu / 100)

    def yakit_enjeksiyonu(self):
        if self.yakit_tipi == "lpg":
            return f"LPG enjektörleri açık. Enjeksiyon miktarı: {self.gaz_pedali_pozisyonu / 10:.2f} ms"
        else:
            return f"Benzin enjektörleri açık. Enjeksiyon miktarı: {self.gaz_pedali_pozisyonu / 12:.2f} ms"

    def durum_raporu(self):
        return f"""
        Yakıt Tipi: {self.yakit_tipi.upper()}
        Motor Devri: {self.motor_devri} RPM
        Gaz Pedalı Pozisyonu: %{self.gaz_pedali_pozisyonu}
        Motor Sıcaklığı: {self.motor_sicakligi}°C
        LPG Seviyesi: %{self.lpg_seviyesi:.2f}
        Benzin Seviyesi: %{self.benzin_seviyesi:.2f}
        {self.yakit_enjeksiyonu()}
        """

def main():
    ecu = LpgEcuSistemi()
    ecu.motor_calistir()
    
    while True:
        print("\n1. Yakıt Tipi Seç")
        print("2. Gaz Pedalı Simülasyonu")
        print("3. Durum Raporu")
        print("4. Çıkış")
        
        secim = input("Seçiminiz (1-4): ")
        
        if secim == "1":
            yakit = input("Yakıt tipini girin (lpg/benzin): ").lower()
            ecu.yakit_sec(yakit)
        elif secim == "2":
            for _ in range(5):  # 5 saniye boyunca simülasyon
                ecu.gaz_pedali_simulasyonu()
                print(ecu.durum_raporu())
                time.sleep(1)
        elif secim == "3":
            print(ecu.durum_raporu())
        elif secim == "4":
            print("Programdan çıkılıyor...")
            break
        else:
            print("Geçersiz seçim. Lütfen tekrar deneyin.")

if __name__ == "__main__":
    main()