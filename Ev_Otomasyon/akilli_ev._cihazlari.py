class LoginError(Exception):
    pass

class AkilliCihaz:
    def __init__(self, ad, guc):
        self.ad = ad
        self.guc = guc
        self.acik = False
        
    def durum_guncelle(self):
        self.acik = not self.acik
        return f"{self.ad} {"AÇIK" if self.acik else "KAPALI"}"
    
class Kullanici:
    def __init__(self, kullanici_adi, sifre, cihazlar):
        self.kullanici_adi = kullanici_adi
        self.sifre = sifre
        self.cihazlar = cihazlar

def giris_yap(kullanici_listesi):
    try:
        k_adi = input("Kullanıcı adınızı girin: ")
        sifre = input("Şifrenizi girin: ")
        
        for kullanici in kullanici_listesi:
            if k_adi == kullanici.kullanici_adi and sifre == kullanici.sifre:
                print(f"Hoş geldin {k_adi}!")
                return kullanici
        
        raise LoginError("Hatalı giriş! ")
    
    except LoginError as e:
        print(f"Hata: {e}")
        exit()

cihazlar = [
    AkilliCihaz("Akıllı Klima", 2500),
    AkilliCihaz("Akıllı Lamba", 15),
    AkilliCihaz("Akıllı TV", 500)
]

kullanicilar = (
    Kullanici("muharrem", "1234", cihazlar[:2]),
    Kullanici("misafir", "5678", cihazlar[2])
)

try:
    kullanici = giris_yap(kullanicilar)
    
    yuksek_guc = lambda c: c.guc > 100
    aktif_cihazlar = [c for c in kullanici.cihazlar if yuksek_guc(c)]
    
    print("\nYüksek Güçlü Cihazlar:")
    [print(f"- {c.ad} ({c.guc}W)") for c in aktif_cihazlar]
    
    try:
        cihazlar[1].durum_guncelle()
    except AttributeError:
        print("\nSistemde bir yapılandırma hatası!")

except Exception as genel_hata:
    print(f"Beklenmeyen hata: {genel_hata}")
    
    
        