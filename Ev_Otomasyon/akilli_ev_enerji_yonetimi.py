import random
from datetime import datetime

class EnerjiAsimiHatasi(Exception):
    pass

class Cihaz:
    def __init__(self, isim, watt):
        self.isim = isim
        self.watt = watt
        self.aktif = False
        self.olcum_gecmisi = []
    
    def __str__(self):
        return f"⚡ {self.isim} | {"Açık" if self.aktif else "Kapalı"}"
    
    def durum_degistir(self):
        self.aktif = not self.aktif
        self.kayit_olustur(f"{"Açıldı" if self.aktif else "Kapandı"}")
    
    def kayit_olustur(self, olay):
        self.olcum_gecmisi.append((datetime.now().strftime("%H:%M:%S"), olay))

class AkilliAydinlatma(Cihaz):
    def __init__(self, isim, watt, parlaklik):
        super().__init__(isim, watt)
        self.parlaklik = parlaklik
    def parlaklik_ayarla(self, yeni_deger):
        self.parlaklik = max(0, min(100, yeni_deger))
        self.kayit_olustur(f"Parlaklık: ½{self.parlaklik}")

class Termostat(Cihaz):
    def __init__(self, isim, watt):
        super().__init__(isim, watt)
        self.hedef_sicaklik = 22
    
    def sicaklik_guncelle(self, derece):
        if not 15 <= derece <= 30:
            raise ValueError("Geçersiz sıcaklık değeri!")
        self.hedef_sicaklik = derece
        self.kayit_olustur(f"Hedef: {derece}°C")

def yetki_kontrol(dekartor_fonk):
    def sarmalayici(*args):
        if args[0].yetkili_kullanici:
            return dekartor_fonk(*args)
        raise PermissionError("Yetkisiz erişim!")
    return sarmalayici

class EnerjiIzleyici:
    def __init__(self):
        self.cihazlar = [
            AkilliAydinlatma("Salon Işıkları", 60, 75),
            Termostat("Merkezi Isıtma", 1500),
            Cihaz("Buzdolabı", 200)
        ]
        self.yetkili_kullanici = False
        
    @yetki_kontrol
    def rapor_al(self):
        aktif_cihazlar = list(filter(lambda c: c.aktif, self.cihazlar))
        toplam_guc = sum(c.watt for c in aktif_cihazlar)
        
        if toplam_guc > 2000:
            raise EnerjiAsimiHatasi(f"Kritik yük: {toplam_guc}W")
        
        print("\nEnerji Raporu:")
        [print(f"- {c.isim}: {c.watt}W") for c in aktif_cihazlar]
        print(f"Toplam Tüketim: {toplam_guc}W")

izleyici = EnerjiIzleyici()

try:
    izleyici.yetkili_kullanici = (input("Kullanıcı Adı: ") == "admin" and input("Şifre: ") == "1234")
    
    izleyici.cihazlar[0].durum_degistir()
    izleyici.cihazlar[1].durum_degistir()
    izleyici.cihazlar[1].sicaklik_guncelle(24)
    
    if isinstance(izleyici.cihazlar[0], AkilliAydinlatma):
        izleyici.cihazlar[0].parlaklik_ayarla(90)
    
    izleyici.rapor_al()
    
except EnerjiAsimiHatasi as eah:
    print(f"⚡⚠️ Uyarı: {eah}")
except PermissionError as pe:
    print(f"🔒 Hata: {pe}")
except ValueError as ve:
    print(f"❌ Geçersiz Değer: {ve}")
finally:
    print("\nCihaz Geçmişi:")
    for cihaz in izleyici.cihazlar:
        print(f"\n{cihaz.isim} Log:")
        [print(f"{zaman}: {olay}") for zaman, olay in cihaz.olcum_gecmisi]