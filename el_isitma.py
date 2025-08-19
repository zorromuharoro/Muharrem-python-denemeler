sayilar = [1, 2, 3, 4, 5]
kareler = []
for sayi in sayilar:
    kareler.append(sayi * sayi)
    
kareler_kisa = [s**2 for s in sayilar]

def topla(a, b):
    return a + b
sonuc = topla(10, 20)
carp = lambda x, y: x * y
deger = 15
if deger > 10:
    mesaj = "Değer 10'dan büyük."
elif deger == 10:
    mesaj = "Değer 10'a eşit."
else:
    mesaj = "Değer 10'dan küçük."
    
bilgiler = {"isim": "Python", "yas": 30}
bilgiler["seviye"] = "Harika"

metin = "merhaba dünya"
buyuk_harf_metin = metin.upper()
parcalar = metin.split(" ")

print([s**2 for s in range(1, 6)])
print((lambda x,y: x+y)(7,8))

kisiler = {"Ali": 25, "Veli": 30}
print(f"Ali'nin yaşı: {kisiler.get('Ali', 'Bulunamadı')}")

class Kopek:
    def __init__(self, ad):
        self.ad = ad
    def havla(self):
        return f"{self.ad} diyor ki: Hav hav!"

karabas = Kopek("Karabaş")
print(karabas.havla())