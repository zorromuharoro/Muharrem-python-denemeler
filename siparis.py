import random
import time

class Siparis:
    def __init__(self, siparis_no):
        self.siparis_no = siparis_no
        self.urunler = []
        self.toplam = 0.0
    
    def urun_ekle(self, urun_adi, fiyat):
        self.urunler.append((urun_adi, fiyat))
        self.toplam += fiyat
        
    def siparis_yazdir(self):
        print(f"Sipariş No: {self.siparis_no}")
        print("Ürünler:")
        for urun, fiyat in self.urunler:
            print(f" - {urun}: {fiyat:.2f} TL")
        print(f"Toplam: {self.toplam:.2f} TL")

def bahsis_yuzdesi_belirle(toplam):
    if toplam < 20:
        return 0.10
    elif toplam < 50:
        return 0.15
    else:
        return 0.20

indirim_uygula = lambda toplam, indirim: toplam - (toplam * indirim)

def ana():
    menu = [
        ("Burger", 8.50),
        ("Pizza", 12.00),
        ("Salata", 7.00),
        ("Makarna", 10.00),
        ("Soda", 2.50),
        ("Kahve", 3.00)
    ]
    
    siparis_listesi = []
    
    siparis_sayisi = 0
    while siparis_sayisi < 10:
        siparis = Siparis(siparis_sayisi + 1)
        urun_adedi = random.randint(1, 5)
        
        for i in range(urun_adedi):
            urun = random.choice(menu)
            siparis.urun_ekle(urun[0], urun[1])
        
        bahsis_yuzdesi = bahsis_yuzdesi_belirle(siparis.toplam)
        bahsis = siparis.toplam * bahsis_yuzdesi
        
        if siparis.toplam > 30:
            indirimli_toplam = indirim_uygula(siparis.toplam, 0.05)
        else:
            indirimli_toplam = siparis.toplam
        print(f"\nSipariş #{siparis.siparis_no} İşlendi:")
        siparis.siparis_yazdir()
        print(f"Bahşiş ({int(bahsis_yuzdesi * 100)}%): {bahsis:.2f} TL")
        
        if siparis.toplam > 30:
            print(f"İndirim uygulandı (%5): Yeni Toplam: {indirimli_toplam:.2f} TL")
        else:
            print("İndirim uygulanmadı.")
        siparis_listesi.append(siparis)
        siparis_sayisi += 1
        time.sleep(0.5)
    
    print("\n--- Sipariş Özeti ---")
    for siparis in siparis_listesi:
        print(f"Sipariş {siparis.siparis_no}: Toplam: {siparis.toplam:.2f} TL")

if __name__ == '__main__':
    ana()
        
        