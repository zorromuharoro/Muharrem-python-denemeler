import random

class LPGSistemi:
    def __init__(self, marka):
        self.marka = marka
        self.kalibrasyon_degeri = 100.0
        
    def kalibre_et(self):
        eski = self.kalibrasyon_degeri
        self.kalibrasyon_degeri = round(random.uniform(95.0, 105.0), 2)
        return eski, self.kalibrasyon_degeri
    
def rapor_yaz(marka, eski, yeni):
    print(f"{marka}: {eski:.2f} -> {yeni:.2f}")
    
degisim = lambda eski, yeni : ((yeni - eski) / eski) * 100

if __name__ == "__main__":
    sistemler = [LPGSistemi(m) for m in ["BRC", "Lovato", "Prins"]]
    
    for sistem in sistemler:
        eski, yeni = sistem.kalibre_et()
        rapor_yaz(sistem.marka, eski, yeni)
        print(f"Değişim: %{degisim(eski, yeni):.2f}")
        
    while True:
        secim = input("\nBaşka kalibrasyon? (E/H): ").upper()
        if secim ==  "E":
            index = int(input("Hangi sistem? (1-3): ")) - 1
            if 0 < index < len(sistemler):
                eski ,yeni = sistemler[index].kalibre_et()
                rapor_yaz(sistemler[index].marka, eski, yeni)
            else:
                print("Geçersiz Seçim!")
        elif secim == 'H':
            break