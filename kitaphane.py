class KitapHatasi(Exception):
    pass

class Kitap:
    def __init__(self, baslik, yazar):
        self.baslik = baslik
        self.yazar = yazar
    
    def __str__(self):
        return f"📖 {self.baslik} - {self.yazar}"

class Kutuphane:
    def __init__(self):
        self.kitaplar = []
    
    def admin_gerekli(func):
        def wrapper(self, *args):
            if not self.admin:
                raise KitapHatasi("Yetkisiz işlem!")
            return func(self, *args)
        return wrapper
    
    def kitap_ekle(self, kitap):
        self.kitaplar.append(kitap)
        print(f"Eklendi: {kitap}")
    
    @admin_gerekli
    def kitap_sil(self, kitap):
        silinecek = [k for k in self.kitaplar if k.baslik == kitap.baslik]
        if not silinecek:
            raise KitapHatasi("Kitap bulunamadı!")
        
        self.kitaplar.remove(silinecek[0])
        print(f"Silindi: {silinecek[0]}")

try:
    kutuphane = Kutuphane()
    kutuphane.admin_gerekli = True
    
    kutuphane.kitap_ekle(Kitap("1984", "George Orwell"))
    kutuphane.kitap_ekle(Kitap("Hayvan Çiftliği", "George Orwell"))
    kutuphane.kitap_sil(Kitap("1984", "George Orwell"))  
    
    brown_kitaplar = list(filter(lambda k: k.yazar == "Dan Brown", kutuphane.kitaplar))
    print("Yazarın kitapları:", *brown_kitaplar or "Yok")

except KitapHatasi as kh:
    print(f"Hata: {kh}")
        
        