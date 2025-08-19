class Motor:
    def __init__(self, silindir_sayisi, ateslenme_sirasi):
        self.silindir_sayisi = silindir_sayisi
        self.ateslenme_sirasi = ateslenme_sirasi
        self.devir = 0

    def devir_ayarla(self, yeni_devir):
        self.devir = yeni_devir

class AteslemeSistemi:
    @staticmethod
    def ateslenme_araliği_hesapla(motor):
        # 2 devir = 720 derece (4 zamanlı motor için)
        # Her silindirin ateşlenmesi arasındaki açı
        açı = 720 / motor.silindir_sayisi
        # Saniye cinsinden ateşlenme aralığı
        aralik = (60 / motor.devir) * (açı / 360)
        return aralik

def ateslenme_raporu(motor, aralik):
    print(f"\nMotor Durumu:")
    print(f"Silindir Sayısı: {motor.silindir_sayisi}")
    print(f"Ateşlenme Sırası: {motor.ateslenme_sirasi}")
    print(f"Motor Devri: {motor.devir} RPM")
    print(f"Ateşlenme Aralığı: {aralik:.4f} saniye")

    for i, silindir in enumerate(motor.ateslenme_sirasi, 1):
        zaman = i * aralik
        print(f"Silindir {silindir} ateşleme zamanı: {zaman:.4f} saniye")

# Lambda fonksiyonu ile RPM'i RPS'ye çevirme
rpm_to_rps = lambda rpm: rpm / 60

if __name__ == "__main__":
    # 4 silindirli bir motor oluştur
    motor = Motor(4, [1, 3, 4, 2])

    while True:
        try:
            devir = int(input("Motor devrini girin (RPM) (Çıkış için 0): "))
            if devir == 0:
                break
            
            motor.devir_ayarla(devir)
            aralik = AteslemeSistemi.ateslenme_araliği_hesapla(motor)
            ateslenme_raporu(motor, aralik)
            
            print(f"\nMotor saniyede {rpm_to_rps(devir):.2f} devir atıyor.")
        except ValueError:
            print("Geçersiz giriş. Lütfen bir sayı girin.")

    print("Program sonlandırılıyor...")