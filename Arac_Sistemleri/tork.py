import math

class Otomobil:
    def __init__(self, motor_gucu, vites_sayisi, difransiyel_orani, lastik_capi):
        self.motor_gucu = motor_gucu
        self.vites_sayisi = vites_sayisi
        self.difransiyel_orani = difransiyel_orani
        self.lastik_capi = lastik_capi
        self.vites_oranlari = []
    
    def vites_orani_ekle(self, oran):
        if len(self.vites_oranlari) < self.vites_sayisi:
            self.vites_oranlari.append(oran)
        else:
            print("Maksimum vites sayısına ulaşıldı!")

def hiz_hesapla(motor_devri, vites_orani, difransiyel_orani, lastik_capi):
    # 336 sayısı bir sabit olarak kabul edilmiştir.
    # Bu sayının ne olduğu açıklanmalıdır.
    lastik_cevresi = math.pi * lastik_capi * 0.0254
    hiz = (motor_devri * lastik_cevresi) / (vites_orani * difransiyel_orani * 336)
    return hiz * 3.6

def rapor_olustur(otomobil, motor_devri):
    print(f"\nMotor Devri: {motor_devri} RPM")
    print(f"Lastik Çapı: {otomobil.lastik_capi} inç")
    print(f"Diferansiyel Oranı: {otomobil.difransiyel_orani}")
    print("\nVites | Oran | Hız (km/s)")
    print("-" * 30)
    for i, oran in enumerate(otomobil.vites_oranlari, 1):
        hiz = hiz_hesapla(motor_devri, oran, otomobil.difransiyel_orani, otomobil.lastik_capi)
        print(f"{i:5d} | {oran:.2f} | {hiz:.2f}")

def hp_to_kw(hp):
    # Beygir gücünü kilowata çevirir.
    return hp * 0.7457

if __name__ == "__main__":
    araba = Otomobil(motor_gucu=250, vites_sayisi=5, difransiyel_orani=1.58, lastik_capi=15)
    
    vites_oranlari = [3.77, 2.14, 1.39, 1.05, 0.77, 0.59]
    for oran in vites_oranlari:
        araba.vites_orani_ekle(oran)
    print(f"Otomobil Gücü: {araba.motor_gucu} HP ({hp_to_kw(araba.motor_gucu):.2f} kW)")
    
    while True:
        try:
            motor_devri = int(input("\nMotor devrini girin (RPM) (Çıkış için 0): "))
            if motor_devri == 0:
                break
            rapor_olustur(araba, motor_devri)
        except ValueError:
            print("Geçersiz giriş. Lütfen bir sayı girin.")

    print("Program sonlandırılıyor...")