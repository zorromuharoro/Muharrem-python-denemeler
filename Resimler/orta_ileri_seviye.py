import time
import functools
from typing import Callable, Any, Generator

def zamanlayici(func: Callable) -> Callable:
    @functools.wraps(func)
    def sarmalayici(*args, **kwargs) -> Any:
        baslangic_zamani = time.perf_counter()
        sonuc = func(*args, **kwargs)
        bitis_zamani = time.perf_counter()
        calisma_suresi = bitis_zamani - baslangic_zamani
        print(f"'{func.__name__}' fonksiyonu {calisma_suresi:.4f} saniyede çalıştı.")
        return sonuc
    return sarmalayici

@zamanlayici
def buyuk_veri_uretici(adet: int) -> Generator[int, None, None]:
    print(f"{adet} adet kare değeri üretiliyor...")
    for i in range(adet):
        yield i * i

if __name__ == "__main__":
    uretici = buyuk_veri_uretici(100000)
    print("\nGenerator üzerinden değerler alınıyor:")
    toplam = 0
    
    for deger in uretici:
        toplam += deger
        time.sleep(0.1)
    print(f"\nÜretilen değerlerin toplamı: {toplam}")
        