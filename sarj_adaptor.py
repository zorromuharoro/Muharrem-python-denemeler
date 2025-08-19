class LaptopSarjAdaptoru:
    def __init__(self):
        self.voltaj_secenekleri = [15, 16, 18, 19, 20, 22, 24]
        self.mevcut_voltaj = 15
        self.bagli_cihazlar = {}
    
    def voltaj_ayarla(self, voltaj):
        if voltaj in self.voltaj_secenekleri:
            self.mevcut_voltaj = voltaj
            print(f"Adaptör voltajı {voltaj}V olarak ayarlandı.")
        else:
            print("Geçersiz voltaj seçimi!")
            
    def cihaz_bagla(self, cihaz_adi, gereken_voltaj):
        if gereken_voltaj in self.voltaj_secenekleri:
            self.bagli_cihazlar[cihaz_adi] = gereken_voltaj
            print(f"{cihaz_adi} bağlandı. Gereken voltaj: {gereken_voltaj}V")
        else:
            print(f"Uyarı: {cihaz_adi} için {gereken_voltaj}V desteklenmiyor!")
    
    def cihazlari_sarj_et(self):
        for cihaz, voltaj in self.bagli_cihazlar.items():
            if voltaj == self.mevcut_voltaj:
                print(f"{cihaz} şarj ediliyor ({voltaj}V)")
            else:
                print(f"Uyarı: {cihaz} için voltaj uyumsuz! (Gerekli: {voltaj}V, Mevcut: {self.mevcut_voltaj}V)")

def main():
    adaptor = LaptopSarjAdaptoru()
    
    while True:
        print("\n--- Araç Laptop Şarj Adaptörü ---")
        print("1. Voltaj Ayarla")
        print("2. Cihaz Bağla")
        print("3. Cihazları Şarj Et")
        print("4. Çıkış")
        
        secim = input("Seçiminiz (1-4): ")

        if secim == '1':
            yeni_voltaj = int(input("Yeni voltaj değerini girin (15-24): "))
            adaptor.voltaj_ayarla(yeni_voltaj)
        elif secim == '2':
            cihaz_adi = input("Cihaz adını girin: ")
            gereken_voltaj = int(input("Gereken voltajı girin: "))
            adaptor.cihaz_bagla(cihaz_adi, gereken_voltaj)
        elif secim == '3':
            adaptor.cihazlari_sarj_et()
        elif secim == '4':
            print("Program sonlandırılıyor...")
            break
        else:
            print("Geçersiz seçim!")

if __name__ == "__main__":
    main()