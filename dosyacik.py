import os
import shutil
from pathlib import Path

def dosyalari_duzenle(klasor_yolu):
    klasor = Path(klasor_yolu)
    if not klasor.is_dir():
        print(f"{klasor_yolu} geçerli bir klasör değil.")
        return
    for dosya in klasor.iterdir():
        if dosya.is_file():
            uzanti = dosya.suffix[1:].lower()
            if not uzanti:
                uzanti = "diğer"
            
            hedef_klasor = klasor / uzanti
            hedef_klasor.mkdir(exist_ok=True)
            
            hedef_dosya = hedef_klasor / dosya.name
            if hedef_dosya.exists():
                yeni_ad = f"{dosya.stem}_{dosya.suffix}"
                hedef_dosya = hedef_klasor / yeni_ad
            
            shutil.move(str(dosya), str(hedef_dosya))
            print(f"{dosya.name} -> {uzanti} klasörüne taşındı.")

if __name__ == "__main__":
    while True:
        klasor_yolu = input("Düzenlenecek klasörün yolunu girin (çıkmak için 'q'): ")
        if klasor_yolu.lower() == "q":
            print("Program sonlandırılıyor...")
            break
        dosyalari_duzenle(klasor_yolu)
        print("Düzenleme tamamlandı.")