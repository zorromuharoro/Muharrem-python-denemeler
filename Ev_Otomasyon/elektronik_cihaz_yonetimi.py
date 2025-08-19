class AuthError(Exception):
    pass
class ElektronikCihaz:
    def __init__(self, ad, guc, voltaj):
        self.ad = ad
        self.guc = guc
        self.voltaj = voltaj
        self.aktif = False
    
    def durum_degistir(self):
        self.aktif = not self.aktif
        print(f"{self.ad} {"AÇILDI" if self.aktif else "KAPANDI"}")
    
    def akim_hesapla(self):
        return self.guc / self.voltaj if self.aktif else 0

class EndustriyelCihaz(ElektronikCihaz):
    def __init__(self, ad, guc, voltaj, sicaklik):
        super().__init__(ad, guc, voltaj)
        self.max_sicaklik = 80
        self.sicaklik = sicaklik
    
    def sicaklik_kontrol(self):
        if self.sicaklik > self.max_sicaklik:
            raise ValueError("AŞIRI ISINMA!")
        return f"{self.sicaklik}°C"
    
class BataryaliCihaz(ElektronikCihaz):
    def __init__(self, ad, guc, voltaj, batarya):
        super().__init__(ad, guc, voltaj)
        self.batarya = batarya
    
    def sarj_durumu(self):
        return f"🔋 {self.batarya}%"

try:
    users = {"teknisyen": "123", "muhendis": "456"}
    user = input("Kullanıcı Adı: ")
    pwd = input("Şifre: ")
    
    if users.get(user) != pwd:
        raise AuthError("ERİŞİM ENGELLENDİ!")

except AuthError as ae:
    print(f"Hata!: {ae}")
    exit()

cihazlar = [
    EndustriyelCihaz("Endüstiriyel Motor", 5000, 380, 75),
    BataryaliCihaz("Drone", 200, 24, 65),
    ElektronikCihaz("LED Projektör", 150, 220)
]

aktifler = list(filter(lambda x: x.aktif, cihazlar))

rapor = [f"{c.ad} | {c.sarj_durumu() if isinstance(c, BataryaliCihaz) else 'N/A'}" for c in cihazlar]

try:
    cihazlar[0].durum_degistir()
    print(f"Motor Akımı: ", cihazlar[0].akim_hesapla())
    
    print("Sıcaklık: ", cihazlar[0].sicaklik_kontrol())
    
    print(cihazlar[2].sarj_durumu())
except AttributeError:
    print("Bu cihazda batarya yok!")
except ValueError as ve:
    print(f"Kritik Uyarı: {ve}")

print("\nCihaz Raporu:")
print(*rapor, sep="\n")