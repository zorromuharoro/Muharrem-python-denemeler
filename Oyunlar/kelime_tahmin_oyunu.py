import random

class KelimeTahminOyunu:
    def __init__(self):
        self.kelimeler = ["python", "programlama", "bilgisayar", "algoritma", "yazılım", "geliştirici", "veri", "yapay", "zeka", "öğrenme"]
        self.kelime = random.choice(self.kelimeler)
        self.tahmin_edilen = ["_" for _ in self.kelime]
        self.kalan_hak = 6
        self.tahmin_edilen_harfler = set()
        
    def oyunu_goster(self):
        print(f"\nKelime: {''.join(self.tahmin_edilen)}")
        print(f"\nKalan Hak: {self.kalan_hak}")
        print(f"Tahmin Edilen Harfler: {', '.join(sorted(self.tahmin_edilen_harfler))}")
        
    def harf_tahmin_et(self, harf):
        harf = harf.lower()
        if harf in self.tahmin_edilen_harfler:
            return "Bu harfi zaten tahmin ettiniz"
        
        self.tahmin_edilen_harfler.add(harf)
        
        if harf in self.kelime:
            for i, char in enumerate(self.kelime):
                if char == harf:
                    self.tahmin_edilen[i] = harf
            return "Doğru tahmin"
        
        else:
            self.kalan_hak -= 1
            return "Yanlış tahmin!"
        
    
    def oyun_bitti_mi(self):
        if "_" not in self.tahmin_edilen:
            return "Kazandınız."
        elif self.kalan_hak == 0:
            return "Kaybettiniz"
        return None
    
    def oyna(self):
        print("Kelime Tahmin Oyununa Hoş Geldiniz!")
        while True:
            self.oyunu_goster()
            sonuc = self.oyun_bitti_mi()
            if sonuc:
                if sonuc == "Kazandınız.":
                    print(f"\nTebrikler! Kelimeyi doğru tahmin ettiniz: {self.kelime}")
                else:
                    print(f"\nÜzgünüm, kaybettiniz. Doğru kelime: {self.kelime}")
                break
            
            tahmin = input("Bir harf tahmin edin: ").strip()
            if len(tahmin) != 1:
                print("Lütfen sadece bir harf girin!")
                continue
            
            print(self.harf_tahmin_et(tahmin))
            
if __name__ == "__main__":
    oyun = KelimeTahminOyunu()
    oyun.oyna()
        
        