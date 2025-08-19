class KaloiferKazani:
    def __init__(self):
        self.sicaklik = 20
        self.basinc = 1.0
        self.su_seviyesi = 100
        self.komur_miktari = 0
        self.yanma_durumu = False
        self.fan_hizi = 0
        
    def komur_ekle(self, miktar):
        if miktar + self.komur_miktari <= 50:
            self.komur_miktari += miktar
            return f"{miktar} kg kömür eklendi. Toplam: {self.komur_miktari} kg"
        return "Hata: Kapasite aşımı!"
    
    def kazan_calistir(self):
        if not self._sistem_kontrol():
            return "Sistem çalıştırılamıyor!"
        
        self.yanma_durumu = True
        return self._isitma_dongusu()
    
    def _isitma_dongusu(self):
        while self.yanma_durumu and self.komur_miktari > 0:
            if self.sicaklik < 80:
                self.sicaklik += 3
                self.komur_miktari -= 0.5
                self.fan_hizi = self._fan_hizi_ayarla()
                yield self._durum_raporu()
            else:
                self.yanma_durumu = False
                yield "Maksimum sıcaklığa ulaşıldı!"
                
    def _fan_hizi_ayarla(self):
        if self.sicaklik < 40: return 100
        elif self.sicaklik < 60: return 75
        else: return 50
    def _sistem_kontrol(self):
        return (self.basinc < 2.5 and
                self.su_seviyesi > 40 and
                self.komur_miktari > 5)
        
    def _durum_raporu(self):
        return f"""
        Sıcaklık: {self.sicaklik}°C
        Basınç: {self.basinc} bar
        Su Seviyesi: %{self.su_seviyesi}
        Fan Hızı: %{self.fan_hizi}
        Kalan Kömür: {self.komur_miktari} kg
        """
def main():
    kazan = KaloiferKazani()
    
    print(kazan.komur_ekle(30))
    print("\nKazan çalıştırılıyor...")
    
    for durum in kazan.kazan_calistir():
        print(durum)
        if kazan.sicaklik >= 80:
            break
        
if __name__ == "__main__":
    main()
