class NemHatasi(Exception):
    pass

class Bitki:
    def __init__(self, ad, ideal_nem):
        self.ad = ad
        self.ideal_nem = ideal_nem
    
    def __str__(self):
        return f"🌱 {self.ad} | İdeal Nem: %{self.ideal_nem}"
    
class Sera:
    def __init__(self):
        self.bitkiler = [
            Bitki("Domates", 60),
            Bitki("Biber", 65)
        ]
        self.anlik_nem = 55
    
    def nem_ayarla(self, yeni_nem):
        if not 40 <= yeni_nem <= 80:
            raise NemHatasi("Tehlikeli nem seviyesi!")
        self.anlik_nem = yeni_nem
    
    def kontrol_et(self):
        uygun_bitkiler = [b for b in self.bitkiler if b.ideal_nem <= self.anlik_nem]
        print("Uygun bitkiler:", *uygun_bitkiler or ["Yok"])

try:
    sera = Sera()
    sera.nem_ayarla(62)
    sera.kontrol_et()
    
    fark = list(map(lambda b: b.ideal_nem - sera.anlik_nem, sera.bitkiler))
    print("Nem farkları:", fark)

except NemHatasi as nh:
    print(f"Hata: {nh}")
except Exception:
    print("Beklenmeyen hata!")
        