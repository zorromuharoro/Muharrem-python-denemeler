import random
from collections import deque
from time import sleep

class SensörHatasi(Exception):
    pass

class Sensör:
    def __init__(self, isim, min_deger, max_deger):
        self.isim = isim
        self.min = min_deger
        self.max = max_deger
        self.baglanti = False
        
    def baglan(self):
        self.baglanti = random.choice([True, False, True])  # %33 hata simülasyonu
        if not self.baglanti:
            raise SensörHatasi(f"{self.isim} bağlantı hatası!")
            
    def veri_oku(self):
        if not self.baglanti:
            raise SensörHatasi("Sensör bağlı değil!")
        return random.uniform(self.min, self.max)

class AkilliSensör(Sensör):
    def __init__(self, isim, min_deger, max_deger, kalibrasyon):
        super().__init__(isim, min_deger, max_deger)
        self.kalibrasyon = kalibrasyon
        
    def kalibre_veri(self):
        ham_veri = self.veri_oku()
        return ham_veri * self.kalibrasyon

def yetki_gerekli(func):
    def sarmalayici(self, *args):
        if not self.oturum_acik:
            raise PermissionError("İşlem için yetki gerekli!")
        return func(self, *args)
    return sarmalayici

class IzlemeSistemi:
    def __init__(self):
        self.sensörler = [
            AkilliSensör("Termal Kamera", 20, 40, 1.1),
            Sensör("Nem Sensörü", 30, 80),
            AkilliSensör("Gaz Sensörü", 0, 1000, 0.95)
        ]
        self.veri_tamponu = deque(maxlen=10)
        self.oturum_acik = False

    @yetki_gerekli
    def izlemeyi_baslat(self):
        try:
            while True:
                okumalar = [
                    (s.isim, s.kalibre_veri() if isinstance(s, AkilliSensör) else s.veri_oku()) 
                    for s in self.sensörler if s.baglanti
                ]
                self.veri_tamponu.extend(okumalar)
                
                anormallikler = list(filter(lambda x: x[1] > x[0].max if isinstance(x[0], Sensör) else x[1] > 900, okumalar))
                if anormallikler:
                    print(f"⚠️ Anomali tespit edildi: {anormallikler}")
                
                sleep(1)
                
        except SensörHatasi as sh:
            print(f"Sistem Hatası: {sh}")

# Kullanıcı Etkileşimi
izleyici = IzlemeSistemi()

try:
    izleyici.oturum_acik = (input("Kullanıcı Adı: ") == "admin" and input("Şifre: ") == "iot123")
    
    for sensör in izleyici.sensörler:
        try:
            sensör.baglan()
            print(f"{sensör.isim} ▶️ {'Bağlandı' if sensör.baglanti else 'Hata'}")
        except SensörHatasi as h:
            print(h)

    izleyici.izlemeyi_baslat()

except PermissionError as pe:
    print(f"Erişim Engellendi: {pe}")
except KeyboardInterrupt:
    print("\nİzleme durduruldu")
    print("Son 10 Ölçüm:", list(izleyici.veri_tamponu))