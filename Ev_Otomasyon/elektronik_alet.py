class ElektronikAlet:
    def __init__(self, ad, guc, voltaj):
        self.ad = ad
        self.guc = guc
        self.voltaj = voltaj
        self.aktif = False
    
    def toggle(self):
        self.aktif = not self.aktif
        print(f"{self.ad} {"AÇIK" if self.aktif else "KAPALI"}")
    
    def akim_hesapla(self):
        return self.guc / self.voltaj if self.aktif else 0

class GuvenlCalisma:
    def __init__(self, alet):
        self.alet = alet
        
    def __enter__(self):
        self.alet.toggle()
        return self.alet

    def __exit__(self, exc_type, exc_value, exc_tb):
        self.alet.toggle()

def voltaj_uyumu(hedef_voltaj, *aletler):
    return [a for a in aletler if a.voltaj == hedef_voltaj]

yuksek_akim = lambda alet: alet.akim_hesapla() > 1

priz_voltajlari = (220, 220, 110)

aletler = [
    ElektronikAlet("Buzdolabı", 1500, 220),
    ElektronikAlet("Bulaşık Makinesi", 2000, 220),
    ElektronikAlet("Şarj Aleti", 65, 110),
    ElektronikAlet("LED Lamba", 12, 220)
]

with GuvenlCalisma(aletler[0]) as buzdolabi:
    print(f"{buzdolabi.ad} akımı: {buzdolabi.akim_hesapla():.2f}A")
    
i = 0
while i < len(priz_voltajlari):
    if priz_voltajlari[i] != 220:
        print(f"Uyarı: {priz_voltajlari[i]}V uyumsuz priz!")
    i += 1

tehlikeli_aletler = list(filter(yuksek_akim, aletler))
print("Yüksek akımlı cihazlar:", [a.ad for a in tehlikeli_aletler])

uyumlu_aletler = voltaj_uyumu(220, *aletler)
print("220V uyumlular:", [a.ad for a in uyumlu_aletler])
    
    