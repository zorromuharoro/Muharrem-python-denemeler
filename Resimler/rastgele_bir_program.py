import asyncio
import time
import random

from dataclasses import dataclass, field
from typing import List, Optional

@dataclass(frozen=True)
class VeriSonucu:
    kaynak_adi: str
    veri: Optional[str] = None
    gecikme_ms: int = field(default=0, repr=False)
    basarili: bool = field(init=False)
    
    def __post_init__(self):
        object.__setattr__(self, 'basarili', self.veri is not None)
        if self.basarili:
            print(f"✅ [{self.kaynak_adi}] başarıyla alındı ({self.gecikme_ms}ms).")
        else:
            print(f"❌ [{self.kaynak_adi}] alınamadı ({self.gecikme_ms}ms).")

async def veri_getir(kaynak: str) -> VeriSonucu:
    print(f"⏳ [{kaynak}] veri getirme işlemi başladı...")
    gecikme_saniye = random.uniform(0.5, 2.0)
    await asyncio.sleep(gecikme_saniye)
    
    gecikme_ms = int(gecikme_saniye * 1000)
    if random.random() > 0.3:
        return VeriSonucu(kaynak_adi=kaynak, veri=f"{kaynak}'tan gelen örnek veri", gecikme_ms=gecikme_ms)
    else:
        return VeriSonucu(kaynak_adi=kaynak, veri= None, gecikme_ms=gecikme_ms)

class Zamanlayici:
    def __enter__(self):
        self.baslangic = time.perf_counter()
        print("\n--- İşlem Başladı ---")
        return self
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.bitis = time.perf_counter()
        gecen_sure = self.bitis - self.baslangic
        print(f"--- İşlem {gecen_sure:.4f} saniyede Tamamlandı ---")
        return False

async def main():
    kaynaklar =  ["API_1", "Veritabanı", "DosyaSistemi", "API_2", "Cache"]
    
    with Zamanlayici():
        print("Tüm kaynaklardan veriler eş zamanlı olarak getiriliyor...")
        gorevler = [veri_getir(k) for k in kaynaklar]
        sonuclar: list[VeriSonucu] = await asyncio.gather(*gorevler)
    
    print("\n--- Toplanan Sonuçlar ---")
    basarili_sayisi = 0
    for sonuc in sonuclar:
        if sonuc.basarili:
            basarili_sayisi +=1
    print(f"\nToplam {len(sonuclar)} kaynaktan {basarili_sayisi} tanesi başarıyla getirildi.")

if __name__ == "__main__":
    asyncio.run(main())