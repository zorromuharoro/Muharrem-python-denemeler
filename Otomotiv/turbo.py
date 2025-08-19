
import random, time
class TurboKontrol:
    def __init__(self):
        self.max_basinc = 2.0  # bar cinsinden maksimum güvenli basınç
        self.min_basinc = 0.3  # bar cinsinden minimum çalışma basıncı
        self.anlik_basinc = 0.5  # başlangıç basıncı
        self.motor_calisiyormu = False
        self.boost_controller_acik = False
    
    def motoru_calistir(self):
        if not self.motor_calisiyormu:
            self.motor_calisiyormu = True
            print("Motor çalıştırıldı.")
        else:
            print("Motor zaten çalışıyor.")
    
    def motor_durdur(self):
        if self.motor_calisiyormu:
            self.motor_calisiyormu = False
            self.anlik_basinc = 0
            self.boost_controller_acik = False
            print("Motor durduruldu. Turbo basıncı sıfırlandı.")
        else:
            print("Motor zaten kapalı.")
    
    def boost_controller_ac(self):
        if self.motor_calisiyormu:
            self.boost_controller_acik = True
            print("Boost controller açıldı.")
        else:
            print("Önce motoru çalıştırın.")
    
    def boost_controller_kapat(self):
        if self.boost_controller_acik:
            self.boost_controller_acik = False
            print("Boost controller kapatıldı.")
        else:
            print("Boost controller zaten kapalı.")
    
    def basinc_artir(self, miktar):
        if self.motor_calisiyormu and self.boost_controller_acik:
            yeni_basinc = max(self.anlik_basinc + miktar, self.max_basinc)
            if yeni_basinc > self.anlik_basinc:
                self.anlik_basinc = yeni_basinc
                print(f"Basınç {self.anlik_basinc:.2f} bar'a yükseltildi.")
            else:
                print(f"Maksimum güvenli basınç sınırına ulaşıldı: {self.max_basinc} bar")
        else:
            print("Motor çalışmıyor veya boost controller kapalı.")
    
    def basinc_azalt(self, miktar):
        if self.motor_calisiyormu and self.boost_controller_acik:
            yen_basinc = min(self.anlik_basinc - miktar, self.min_basinc)
            if yen_basinc < self.anlik_basinc:
                self.anlik_basinc = yen_basinc
                print(f"Basınç {self.anlik_basinc:.2f} bar'a düşürüldü.")
            else:
                print(f"Minimum çalışma basıncı sınırına ulaşıldı: {self.min_basinc} bar")
        else:
            print("Motor çalışmıyor veya boost controller kapalı.")
    
    def anlik_basinc_goster(self):
        if self.motor_calisiyormu:
            gercek_basinc = self.anlik_basinc + random.uniform(-0.05, 0.05)
            gercek_basinc = max(min(gercek_basinc, self.max_basinc), self.min_basinc)
            print(f"Anlık turbo basıncı: {gercek_basinc:.2f} bar")
        else:
            print("Motor çalışmıyor. Basınç ölçülemiyor.")

def turbo_kontrol_paneli():
    turbo = TurboKontrol()
    
    while True:
        print("\n--- Turbo Basıncı Kontrol Paneli ---")
        print("1. Motoru Çalıştır")
        print("2. Motoru Durdur")
        print("3. Boost Controller Aç")
        print("4. Boost Controller Kapat")
        print("5. Basıncı Artır")
        print("6. Basıncı Azalt")
        print("7. Anlık Basıncı Göster")
        print("8. Çıkış")
        
        secim = input("Seçiminiz (1-8): ")
        
        if secim == "1":
            turbo.motoru_calistir()
        elif secim == "2":
            turbo.motor_durdur()
        elif secim == "3":
            turbo.boost_controller_ac()
        elif secim == "4":
            turbo.boost_controller_kapat()
        elif secim == "5":
            miktar = float(input("Artırılacak basınç miktarı (bar): "))
            turbo.basinc_artir(miktar)
        elif secim == "6":
            miktar = float(input("Azaltılacak basınç miktarı (bar): "))
            turbo.basinc_azalt(miktar)
        elif secim == "7":
            turbo.anlik_basinc_goster()
        elif secim == "8":
            print("Programdan çıkılıyor...")
            break
        else:
            print("Geçersiz seçim!")
        
        time.sleep(1)  # İşlemler arasında kısa bir bekleme

if __name__ == "__main__":
    turbo_kontrol_paneli()

        