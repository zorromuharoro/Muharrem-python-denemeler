import asyncio
import random
import threading
import time
from typing import Generator
from contextlib import contextmanager

class Cihaz:
    def __init__(self, ad: str):
        self.ad = ad
        self.acik = False
    
    def ac(self):
        self.acik = True
        print(f"{self.ad} açıldı.")
    
    def kapat(self):
        self.acik = False
        print(f"{self.ad} kapatıldı.")

class AkıllıLamba(Cihaz):
    def __init__(self, ad: str):
        super().__init__(ad)
        self.parlaklık = 0
    
    def parlaklık_ayarla(self, seviye: int):
        self.parlaklık = seviye
        print(f"{self.ad} parlaklığı {seviye}% olarak ayarlandı.")
    

class Termostat(Cihaz):
    def __init__(self, ad: str):
        super().__init__(ad)
        self.sicaklik = 20
        
    def sicaklik_ayarla(self, derece: float):
        self.sicaklik = derece
        print(f"{self.ad} sıcaklığı {derece}°C olarak ayarlandı.")

class GuvenlikKamerası(Cihaz):
    def __init__(self, ad: str):
        super().__init__(ad)
        self.kayit_yapiliyor = False
    
    def kayit_baslat(self):
        self.kayit_yapiliyor = True
        print(f"{self.ad} kaydı başlatıldı.")
    
    def kayit_durdur(self):
        self.kayit_yapiliyor = False
        print(f"{self.ad} kaydı durduruldu.")

class AkilliEv:
    def __init__(self):
        self.cihazlar: dict[str, Cihaz] = {}
    
    def cihaz_ekle(self, cihaz: Cihaz):
        self.cihazlar[cihaz.ad] = cihaz
    
    def cihaz_listele(self) -> Generator[str, None, None]:
        for cihaz in self.cihazlar.values():
            yield f"{cihaz.ad} - {'Açık' if cihaz.acik else 'Kapalı'}"

def log_islem(func):
    def wrapper(*args, **kwargs):
        print(f"İşlem başlatılıyor: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"İşlem tamamlandı: {func.__name__}")
        return result
    return wrapper

@contextmanager
def zaman_olc():
    baslangic = time.time()
    try:
        yield
    finally:
        bitis = time.time()
        print(f"İşlem süresi: {bitis - baslangic:.2f} saniye")

@log_islem
def rastgele_cihaz_islemi(ev: AkilliEv):
    cihaz = random.choice(list(ev.cihazlar.values()))
    if isinstance(cihaz, AkıllıLamba):
        cihaz.parlaklık_ayarla(random.randint(0, 100))
    elif isinstance(cihaz, Termostat):
        cihaz.sicaklik_ayarla(round(random.uniform(15, 30), 1))
    elif isinstance(cihaz, GuvenlikKamerası):
        if random.choice([True, False]):
            cihaz.kayit_baslat()
        else:
            cihaz.kayit_durdur()

async def asenkron_cihaz_kontrol(ev: AkilliEv):
    while True:
        rastgele_cihaz_islemi(ev)
        await asyncio.sleep(2)

def periyodik_durum_raporu(ev: AkilliEv):
    while True:
        print("\nAkıllı Ev Durum Raporu:")
        for cihaz_bilgisi in ev.cihaz_listele():
            print(cihaz_bilgisi)
        time.sleep(5)

if __name__ == "__main__":
    ev = AkilliEv()
    ev.cihaz_ekle(AkıllıLamba("Koridor Lambası"))
    ev.cihaz_ekle(Termostat("Oturma Odası Termostatı"))
    ev.cihaz_ekle(GuvenlikKamerası("Evin Önü"))

    with zaman_olc():
        durum_raporu_thread = threading.Thread(target=periyodik_durum_raporu, args=(ev,))
        durum_raporu_thread.daemon = True
        durum_raporu_thread.start()
        
        # Yeni asyncio döngüsü oluştur ve çalıştır
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            loop.run_until_complete(asenkron_cihaz_kontrol(ev))
        except KeyboardInterrupt:
            print("Simülasyon sonlandırılıyor...")
        finally:
            loop.close()
