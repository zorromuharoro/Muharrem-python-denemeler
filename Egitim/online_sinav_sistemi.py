class SinavHatasi(Exception):
    pass

class Soru:
    def __init__(self, metin, cevap, puan):
        self.metin = metin
        self.cevap = cevap
        self.puan = puan

class Ogrenci:
    def __init__(self, ad):
        self.ad = ad
        self.cevaplar = {}
    
    def cevap_ver(self, soru_no, cevap):
        if soru_no not in self.cevaplar:
            self.cevaplar[soru_no] = cevap
        else:
            raise SinavHatasi("Zaten cevaplandı!")

def zaman_siniri(func):
    def wrapper(self, sure):
        if sure > 10:
            raise SinavHatasi("Süre aşımı!")
        return func(self, sure)
    return wrapper

class Sinav:
    def __init__(self):
        self.sorular = [
            Soru("Python'da kalıtım için hangi anahtar kelime?", "class", 10),
            Soru("'Hello'[::-1] çıktısı?", "olleH", 15)
        ]
    
    @zaman_siniri
    def baslat(self, sure):
        print(f"Sınav başladı! Kalan süre: {sure}dk")

# Kullanım
try:
    ogrenci = Ogrenci("Ali")
    sinav = Sinav()
    
    # Decorator ile süre kontrolü
    sinav.baslat(8)
    
    # Cevaplama işlemi
    ogrenci.cevap_ver(0, "class")
    ogrenci.cevap_ver(1, "olleH")
    
    # Puan hesaplama (lambda + list comprehension)
    dogrular = list(filter(lambda x: x[1] == sinav.sorular[x[0]].cevap, ogrenci.cevaplar.items()))
    toplam_puan = sum(sinav.sorular[i].puan for i, _ in dogrular)
    
    print(f"{ogrenci.ad} | Puan: {toplam_puan}")

except SinavHatasi as sh:
    print(f"Hata: {sh}")
except KeyError:
    print("Geçersiz soru numarası!")