import random

class SanalEvcilHayvan:
    def __init__(self, isim):
        self.isim = isim
        self.aclik = 50
        self.enerji = 50
        self.mutluluk = 50
        
    def besleme(self):
        self.aclik -= 10
        self.enerji += 5
        print(f"{self.isim} beslendi. Açlık: {self.aclik}, Enerji: {self.enerji}")
        
    def uyutma(self):
        self.enerji += 20
        self.aclik += 5
        print(f"{self.isim} uyudu. Enerji: {self.enerji}, Açlık: {self.aclik}")
        
    def oynama(self):
        self.mutluluk += 15
        self.enerji -=10
        self.aclik += 5
        print(f"{self.isim} oynadı. Mutluluk: {self.mutluluk}, Enerji: {self.enerji}, Açlık: {self.aclik}")
    
    def durum_kontrolu(self):
        if self.açlık > 80:
            print(f"{self.isim} çok aç!")
        if self.enerji < 20:
            print(f"{self.isim} çok yorgun!")
        if self.mutluluk < 30:
            print(f"{self.isim} mutsuz görünüyor.")
    
    def rastgele_olay(self):
        olaylar = [
            f"{self.isim} pencereden dışarı bakıyor.",
            f"{self.isim} kendi kuyruğunu kovalıyor.",
            f"{self.isim} garip sesler çıkarıyor.",
            f"{self.isim} size sevgiyle bakıyor."
            ]
        
        return random.choice(olaylar)

# Kullanım Örneği

evcil_hayvan = SanalEvcilHayvan("Pati")

for _ in range(5):
    eylem = random.choice(["besleme", "uyutma", "oynama", "durum_kntrolu", "rastgele_olay"])
    if eylem == "besleme":
        evcil_hayvan.besleme()
    elif eylem == "uyutma":
        evcil_hayvan.uyutma()
    elif eylem == "oynama":
        evcil_hayvan.oynama()
    elif eylem == "durum_kontrolu":
        evcil_hayvan.durum_kontrolu()
    else:
        evcil_hayvan.rastgele_olay()
        print("___")
        
