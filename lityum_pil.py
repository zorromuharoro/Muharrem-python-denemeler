import time
from abc import ABC, abstractmethod

class Pil(ABC):
    def __init__(self,kapasite):
        self.kapasite = kapasite
        self.mevcut_sarj = 0
        
    @abstractmethod
    def sarj_et(self, miktar):
        pass
    
class LityumPil(Pil):
    def sarj_et(self, miktar):
        self.mevcut_sarj = min(self.mevcut_sarj + miktar, self.kapasite)
        
class SarjYoneticisi:
    def __init__(self):
        self.piller = []
        
    def pil_ekle(self, pil):
        self.piller.append(pil)
        
    def hepsini_sarj_et(self, sarj_hizi):
        while any(pil.mevcut_sarj < pil.kapasite for pil in self.piller):
            for pil in self.piller:
                pil.sarj_et(sarj_hizi)
            time.sleep(1)
            self.durumu_goster()
            
    def durumu_goster(self):
        for i, pil in enumerate(self.piller):
            print(f"Pil {i+1}: {pil.mevcut_sarj}/{pil.kapasite} mAh")
            
        print()
        
def main():
    sarj_cihazi = SarjYoneticisi()
    
    pil_olustur = lambda kapasite: LityumPil(kapasite)
    
    piller = [pil_olustur(2000), pil_olustur(3000), pil_olustur(4000)]
    
    for pil in piller:
        sarj_cihazi.pil_ekle(pil)
        
    print("Lityum Pil Şarj Uygulaması")
    print("Şarj işlemi başlıyor...")    
    
    sarj_cihazi.hepsini_sarj_et(100)
    print("Tüm piller tamamen şarj edildi!")

if __name__ == "__main__":
    main()
        