from datetime import datetime, timedelta

class KutuphaneHatasi(Exception):
    pass

class Kitap:
    def __init__(self, isbn, baslik, yazar):
        self.isbn = isbn
        self.baslik = baslik
        self.yazar = yazar
        self.odunc_alma_tarihi = None
    
    @property
    def durum(self):
        return f"Mevcut" if not self.odunc_alma_tarihi else "Ödünçte"
    
class Kullanici:
    def __init__(self, kullanici_adi, sifre, admin = False):
        self.kullanici_adi = kullanici_adi
        self.sifre = sifre
        self.admin = admin
        self.odun_kitaplar = []

def login_gerekli(func):
    def wrapper(self, kullanici, *args):
        if not kullanici:
            raise KutuphaneHatasi("Giriş yapmalısınız!")
        return func(self, kullanici, *args)
    return wrapper

class Kutuphane:
    def __init__(self):
        self.kitaplar = [
            Kitap("978-975", "Dijital Kale", "Dan Brown"),
            Kitap("978-605", "Kürk Mantolu Madonna", "Sabahattin Ali")
        ]
        self.kullanicilar = {
            "admin": Kullanici("admin", "1234", admin=True),
            "ahmet": Kullanici("ahmet", "1234")
            
        }
        self.aktif_kullanici = None
    
    def giris_yap(self):
        k_adi = input("Kullanıcı Adı: ")
        sifre = input("Şifre: ")
        
        if k_adi in self.kullanicilar and self.kullanicilar[k_adi].sifre == sifre:
            self.aktif_kullanici = self.kullanicilar[k_adi]
            print(f"Hoş geldiniz {k_adi}!")
        else:
            raise KutuphaneHatasi("Geçersiz kimlik bilgileri!")
    
    @login_gerekli
    def kitap_ara(self, kullanici, kelime):
        return [k for k in self.kitaplar
                if kelime.lower() in k.baslik.lower() or 
                kelime.lower() in k.yazar.lower()]

    @login_gerekli
    def odunc_al(self, kullanici, isnb):
        for kitap in self.kitaplar:
            if kitap.isnb == isnb:
                if kitap.durum == "Ödünçte":
                    raise KutuphaneHatasi("Kitap zaten ödünçte!")
                kitap.odunc_alma_tarihi = datetime.now()
                kullanici.odunc_kitaplar.append(kitap)
                return f"{kitap.baslik} ödünç alındı. Son tarih: {(datetime.now() + timedelta(days=14)).strftime('%d/%m/%Y')}"
        
        raise KutuphaneHatasi("Kitap bulunamadı!")

kutuphane = Kutuphane()

try:
    kutuphane.giris_yap()
    
    aranan = input("Arama kelimesi: ")
    sonuclar = kutuphane.kitap_ara(kutuphane.aktif_kullanici, aranan)
    print("\nArama Sonuçları:")
    
    [print(f"{k.baslik} - {k.yazar}({k.durum})") for k in sonuclar]
    
    if sonuclar and sonuclar[0].durum == "Mevut":
        print(kutuphane.odunc_al(kutuphane.aktif_kullanici, sonuclar[0].isbn))
        
except KutuphaneHatasi as kh:
    print(f"Hata: {kh}")
except Exception as e:
    print(f"Beklenmeyen hata: {e}")
            
