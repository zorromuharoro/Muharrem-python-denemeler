class YagBasinc:
    def __init__(self):
        self.basinc = 0
        self.motor_durumu = False
        self.motor_devir = 0
        self.yag_sicaklik = 20
        self.uyari_durumu = False
        
    def motor_calistir(self):
        self.motor_durumu = True
        self.basinc = 30
        return "Motor çalıştırıldı, yağ basıncı oluşuyor..."
    
    def basinc_hesapla(self):
        if not self.motor_durumu:
            self.basinc = 0
            return "Motor çalışmıyor!"
        
        basinc_formul = lambda devir, sicaklik: (devir/1000 * 5) + 30 - (sicaklik/10)
        self.basinc = basinc_formul(self.motor_devir, self.yag_sicaklik)
        return self._basinc_kontrol()
    
    def _basinc_kontrol(self):
        if self.basinc < 10:
            self.uyari_durumu = True
            return "KRİTİK: Yağ basıncı çok düşük!"
        elif self.basinc < 15:
            self.uyari_durumu = True
            return "UYARI: Yağ basıncı düşük"
        elif self.basinc > 80:
            self.uyari_durumu = True
            return "UYARI: Yağ basıncı çok yüksek!"
        else:
            self.uyari_durumu = False
            return "Yağ basıncı normal"
    
    def devir_degistir(self, yeni_devir):
        if 0 <= yeni_devir <= 6000:
            self.motor_devir = yeni_devir
            return f"Devir {yeni_devir} RPM'e ayarlandı"
        return "Geçersiz devir değeri!"
    
    def sicaklik_degistir(self, yeni_sicaklik):
        if 0 <= yeni_sicaklik <= 150:
            self.yag_sicaklik = yeni_sicaklik
            return f"Yağ sıcaklığı {yeni_sicaklik}°C'ye güncellendi"
        return "Geçersiz sıcaklık değeri!"
    
    def durum_raporu(self):
        return f"""
        YAĞ DURUM RAPORU
        ----------------
        Motor: {'Çalışıyor' if self.motor_durumu else 'Kapalı'}
        Devir: {self.motor_devir} RPM
        Yağ Basıncı: {self.basinc:.1f} PSI
        Yağ Sıcaklığı: {self.yag_sicaklik}°C
        Uyarı: {'VAR!' if self.uyari_durumu else 'Yok'}
        """

def test_sensor():
    sensor = YagBasinc()
    
    while True:
        print("\n1: Motor Çalıştır")
        print("2: Devir Değiştir")
        print("3: Sıcaklık Değiştir")
        print("4: Durum Raporu")
        print("5: Çıkış")
        
        secim = input("Seçiminiz: ")
        
        if secim == "1":
            print(sensor.motor_calistir())
            print(sensor.basinc_hesapla())
        elif secim == "2":
            devir = int(input("Yeni devir (RPM): "))
            print(sensor.devir_degistir(devir))
            print(sensor.basinc_hesapla())
        elif secim == "3":
            sicaklik = int(input("Yeni sıcaklık (°C): "))
            print(sensor.sicaklik_degistir(sicaklik))
            print(sensor.basinc_hesapla())
        elif secim == '4':
            print(sensor.durum_raporu())
            
        elif secim == '5':
            print("Program sonlandırılıyor...")
            break

if __name__ == "__main__":
    test_sensor()        
            
            
            
    