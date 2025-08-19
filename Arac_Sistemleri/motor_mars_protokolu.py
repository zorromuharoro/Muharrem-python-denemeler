class Motor:
    def __init__(self):
        self.aku = 12.6
        self.yakit = 100
        self.kontak = False
        self.calisiyor = False
        self.debriyaj = False
        self.vites = "N"
        
    def kontak_ac(self):
        if self.aku < 10.5:
            return "HATA: Akü yetersiz!"
        self.kontak = True
        return "Kontak açıldı"
    
    def mars_bas(self):
        if not self._kontroller():
            return "HATA: Marş şartları sağlanmadı!"
        for durum in self._mars_sureci():
            print(durum)
            
        self.aku -=  0.2
        return "Motor çalıştı!" if self.calisiyor else "Çalıştırma başarısız!"
   
    def _kontroller(self):
        return (
            self.kontak and
            self.debriyaj and
            self.vites == "N" and
            self.yakit > 5 and
            self.aku >= 10.5
        )
    
    def _mars_sureci(self):
        import random
        yield "Marş motoru devrede..."
        
        if random.random() < 0.3:
            self.calisiyor = True
            yield "Motor ateşleme yaptı!"
        else:
            self.calisiyor = False
            yield "Motor ateşleme yapamadı!"
        
    def hazirlik(self):
        self.debriyaj = True
        self.vites = "N"
        return "Hazırlık tamam"
    
    def durum(self):
        return f"""
        Akü: {self.aku}V
        Yakıt: %{self.yakit}
        Motor: {"Çalışıyor" if self.calisiyor else "Kapalı"}
        """

def test_mars():
    m = Motor()
    print("1. Kontak açılıyor...")
    print(m.kontak_ac())
    
    print("\n2. Hazırlık yapılıyor...")
    print(m.hazirlik())
    
    print("\n3. Marş basılıyor...")
    print(m.mars_bas())
    
    print("\nSon durum:")
    print(m.durum())

if __name__ == "__main__":
    test_mars()
        
        
            