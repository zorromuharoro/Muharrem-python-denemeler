from datetime import datetime

class SiparisHatasi(Exception):
    pass

class Kullanici:
    def __init__(self, ad, bakiye=0):
        self.ad = ad
        self.bakiye = bakiye
        self.sepet = []
        self.siparis_gecmisi = []

class Urun:
    def __init__(self, ad, fiyat, stok):
        self.ad = ad
        self.fiyat = fiyat
        self.stok = stok

def admin_kontrol(func):
    def wrapper(self, *args):
        if not getattr(self, 'admin', False):
            raise SiparisHatasi("Yetkisiz işlem!")
        return func(self, *args)
    return wrapper

class Restoran:
    def __init__(self):
        self.menu = {
            "1": Urun("Margarita Pizza", 85, 10),
            "2": Urun("Izgara Köfte", 120, 8),
            "3": Urun("Su", 10, 20)
        }
        self.kullanicilar = {}
        self.aktif_kullanici = None

    def kayit_ol(self):
        ad = input("Kullanıcı adı: ")
        if ad in self.kullanicilar:
            raise SiparisHatasi("Bu kullanıcı zaten var!")
        self.kullanicilar[ad] = Kullanici(ad)
        print(f"{ad} başarıyla kaydedildi!")

    def giris_yap(self):
        ad = input("Kullanıcı adı: ")
        if ad not in self.kullanicilar:
            raise SiparisHatasi("Kullanıcı bulunamadı!")
        self.aktif_kullanici = self.kullanicilar[ad]
        print(f"Hoş geldin {ad}!")

    def sepete_ekle(self, urun_id, adet):
        urun = self.menu.get(urun_id)
        if not urun or urun.stok < adet:
            raise SiparisHatasi("Stok yetersiz!")
        self.aktif_kullanici.sepet.append((urun, adet))
        urun.stok -= adet
        print(f"{urun.ad} ×{adet} sepete eklendi!")

    def siparisi_tamamla(self, indirim_kodu=None):
        toplam = sum(urun.fiyat * adet for urun, adet in self.aktif_kullanici.sepet)
        if indirim_kodu == "YEMEK20":
            toplam *= 0.8
        
        if self.aktif_kullanici.bakiye < toplam:
            raise SiparisHatasi("Yetersiz bakiye!")
        
        self.aktif_kullanici.bakiye -= toplam
        self.aktif_kullanici.siparis_gecmisi.append((datetime.now(), toplam))
        print(f"Sipariş tamamlandı! Kalan bakiye: {self.aktif_kullanici.bakiye}₺")

# Kullanım Örneği
restoran = Restoran()
restoran.kullanicilar["admin"] = Kullanici("admin", 1000)
restoran.kullanicilar["admin"].admin = True

try:
    restoran.giris_yap()
    print("\nMenü:")
    [print(f"{no}. {urun.ad} - {urun.fiyat}₺") for no, urun in restoran.menu.items()]
    
    urun_sec = input("\nÜrün no: ")
    adet = int(input("Adet: "))
    restoran.sepete_ekle(urun_sec, adet)
    
    indirim = input("İndirim kodu (varsa): ") or None
    restoran.siparisi_tamamla(indirim)

except SiparisHatasi as sh:
    print(f"Hata: {sh}")
except Exception as e:
    print(f"Beklenmeyen hata: {e}")