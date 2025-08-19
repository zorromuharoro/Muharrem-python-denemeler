import os
import shutil
from pathlib import Path

def dosya_organizatoru(dizin='.'):
    klasorler = {
        "Resimler": [".jpg", ".png", ".webp"],
        "Belgeler": [".pdf", ".docx", ".xlsx"],
        "Videolar": [".mp4", ".mov", ".avi"],
        "Müzikler": [".mp3", ".wav"]
    }
    
    for dosya in Path(dizin).iterdir():
        if dosya.is_file():
            uzanti = dosya.suffix.lower()
            for klasor, uzantilar in klasorler.items():
                if uzanti in uzantilar:
                    hedef = Path(dizin) / klasor
                    hedef.mkdir(exist_ok=True)
                    shutil.move(str(dosya), str(hedef / dosya.name))
                    print(f"✅ {dosya.name} → {klasor}")
                    break
            else:
                 print(f"⚠️  Bilinmeyen uzantı: {dosya.name}")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="📂 Dosya Organizatörü")
    parser.add_argument("--dizin", help="Düzenlenecek dizin (varsayılan: bulunduğunuz dizin)")
    args = parser.parse_args()
    
    dosya_organizatoru(args.dizin or os.getcwd())
    print("✨ Düzenleme tamamlandı!")
                
    