class Ogrenci:
    def __init__(self, ad, yas):
        self.ad = ad
        self.yas = yas
    
    def bilgi_goster(self):
        return f"{self.ad}, {self.yas} yaşında"
    
ogrenciler = [
    Ogrenci("Ali", 20),
    Ogrenci("Ayşe", 22),
    Ogrenci("Mehmet", 19),
    Ogrenci("Zeynep", 21)
]

yas_sirala = lambda x: x.yas

sirali_ogrenciler = sorted(ogrenciler, key=yas_sirala)


print("Öğrenciler (yaşa göre sıralı): ")
for ogrenci in sirali_ogrenciler:
    print(ogrenci.bilgi_goster())
    
i = 0

print("\nYaşı 20'den büyük öğrenciler:")

while i < len(ogrenciler):
    if ogrenciler[i].yas > 20:
        print(ogrenciler[i].bilgi_goster())
    else:
        print(f"{ogrenciler[i].ad} 20 yaşından küçük veya 20 yaşında")
    i += 1
    