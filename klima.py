class OtomobilKlima:
    def __init__(self):
        self.acik = False
        self.sicaklik = 22
        self.fan_hizi = 0
        self.mod = "kapalı"
    
    def ac_kapa(self):
        self.acik = not self.acik
        print(f"Klima {'açıldı' if self.acik else 'kapatıldı'}.")
    
    def sicaklik_ayarla(self, derece):
        if self.acik:
            if 16 <= derece <= 28:
                self.sicaklik = derece
                print(f"Sıcaklık {self.sicaklik}°C olarak ayarlandı.")
            else:
                print("Sıcaklık 16°C ile 28°C arasında olmalıdır.")
        else:
                print("Klima kapalı olduğundan sıcaklık ayarı yapılamaz.")
    
    def fan_hizini_ayarla(self, hiz):
        if self.acik:
            if 0 <= hiz <= 4:
                self.fan_hizi = hiz
                print(f"Fan hızı {self.fan_hizi} olarak ayarlandı.")
            else:
                print("Fan hızı 0 ile 4 arasında olmalıdır.") 
        else:
            print("Klima kapalı olduğundan fan hızı ayarı yapılamaz.")
    
    def mod_sec(self, mod):
        if self.acik:
            modlar = ["yüz", "ayak", "ön cam", "otomatik"]
            if mod in modlar:
                self.mod = mod
                print(f"Hava yönlendirme modu '{self.mod}' olarak ayarlandı.")
            else:
                print("Geçersiz mod. Seçenekler: yüz, ayak, ön cam, otomatik")
        else:
            print("Klima kapalı olduğundan hava yönlendirme modu ayarı yapılamaz.")
    
    def durum_goster(self):
        if self.acik:
            print(f"Sıcaklık: {self.sicaklik}°C")
            print(f"Fan hızı: {self.fan_hizi}")
            print(f"Mod: {self.mod}")
        else:
            print("Klima kapalı.")

def klima_kontrol():
    klima = OtomobilKlima()
    
    while True:
        print("\n--- Otomobil Klima Kontrol Paneli ---")
        print("1. Klimayı Aç/Kapa")
        print("2. Sıcaklık Ayarla")
        print("3. Fan Hızı Ayarla")
        print("4. Hava Yönlendirme Modu Seç")
        print("5. Durum Göster")
        print("6. Çıkış")
        
        secim = input("Seçiminiz (1-6): ")
        
        if secim == "1":
            klima.ac_kapa()
        elif secim == "2":
            sicaklik = int(input("Sıcaklık (16-28°C): "))
            klima.sicaklik_ayarla(sicaklik)
        elif secim == "3":
            hiz = int(input("Fan hızı (0-4): "))
            klima.fan_hizini_ayarla(hiz)
        elif secim == "4":
            mod = input("Mod (yüz/ayak/ön cam/otomatik): ")
            klima.mod_sec(mod)
        elif secim == "5":
            klima.durum_goster()
        elif secim == "6":
            print("Programdan çıkılıyor...")
            break
        else:
            print("Geçersiz seçim!")

if __name__ == "__main__":
    klima_kontrol()