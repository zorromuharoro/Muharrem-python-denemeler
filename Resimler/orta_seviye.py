import concurrent.futures
import pathlib
import json
import time
import random
import shutil
from typing import Optional

def json_dosyasini_isle(dosya_yolu: pathlib.Path) -> Optional[dict]:
    
    try:
        veri = json.loads(dosya_yolu.read_text(encoding='utf-8'))
        deger = veri.get("deger")
        return deger if isinstance(deger, int) else None
    except (IOError, json.JSONEncoder, Exception):
        return None

if __name__=="__main__":
    gecici_dizin= pathlib.Path("./gecici_json_kisa_tr")
    dosya_adedi = 30
    
    gecici_dizin.mkdir(parents=True, exist_ok=True)
    print(f"'{gecici_dizin}' dizinine {dosya_adedi} adet dosya oluşturuluyor...")
    for i in range(dosya_adedi):
        dosya_icerigi = {"id": i + 1, "deger": random.randint(1,100)}
        (gecici_dizin / f"veri_{i+1}.json").write_text(
            json.dumps(dosya_icerigi, ensure_ascii=False), encoding='utf-8'
        )
    
    baslangic_zamani = time.perf_counter()
    toplam_deger = 0
    
    json_dosyalari = list(gecici_dizin.glob("*.json"))
    islenen_sayi = 0
    if json_dosyalari:
        print(f"{len(json_dosyalari)} adet dosya eş zamanlı işleniyor...")
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as calistirici:
            sonuclar = calistirici.map(json_dosyasini_isle, json_dosyalari)
            
            gecerli_sonuclar = [s for s in sonuclar if s is not None]
            toplam_deger = sum(gecerli_sonuclar)
            islenen_sayi = len(gecerli_sonuclar)
            
    gecen_sure = time.perf_counter() - baslangic_zamani
    
    print("\n--- Sonuçlar ---")
    print(f"Toplam işlem süresi: {gecen_sure:.4f} saniye")
    print(f"Başarıyla işlenen dosya sayısı: {islenen_sayi}")
    print(f"'deger' alanlarının toplamı: {toplam_deger}")
    
    try:
        shutil.rmtree(gecici_dizin)
        print(f"Geçici dizin '{gecici_dizin}' silindi.")
    except OSError as e:
        print(f"Dizin silinirken hata oluştu '{gecici_dizin}': {e}")