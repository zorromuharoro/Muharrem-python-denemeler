class TransmikserKontrol:
    def __init__(self):
        self.max_kapasite = 12  # m³
        self.mevcut_doluluk = 0
        self.karistirma_hizi = 0
        self.su_miktari = 0
        self.cimento_miktari = 0
        self.agrega_miktari = 0

    def malzeme_ekle(self, malzeme_tipi, miktar):
        if self.mevcut_doluluk + miktar <= self.max_kapasite:
            if malzeme_tipi == "su":
                self.su_miktari += miktar
            elif malzeme_tipi == "cimento":
                self.cimento_miktari += miktar
            elif malzeme_tipi == "agrega":
                self.agrega_miktari += miktar
            self.mevcut_doluluk += miktar
            return True
        return False

    def karistirma_baslat(self, hiz):
        if 0 <= hiz <= 100:
            self.karistirma_hizi = hiz
            return self._karistirma_kalite_kontrolu()
        return "Hız değeri 0-100 arasında olmalıdır!"

    def _karistirma_kalite_kontrolu(self):
        # Su/Çimento oranı kontrolü
        if self.cimento_miktari == 0:
            return "Hata: Çimento miktarı 0 olamaz!"
        
        su_cimento_orani = self.su_miktari / self.cimento_miktari
        return self._kalite_siniflandirma(su_cimento_orani)

    @staticmethod
    def _kalite_siniflandirma(oran):
        siniflandirma = lambda x: "Çok Sulu" if x > 0.6 else ("İdeal" if 0.4 <= x <= 0.6 else "Çok Kuru")
        return f"Beton Kalitesi: {siniflandirma(oran)} (Su/Çimento Oranı: {oran:.2f})"

def main():
    mixer = TransmikserKontrol()
    
    # Malzeme ekleme işlemleri
    malzemeler = [
        ("su", 2),
        ("cimento", 4),
        ("agrega", 5)
    ]
    
    for malzeme, miktar in malzemeler:
        if mixer.malzeme_ekle(malzeme, miktar):
            print(f"{malzeme.capitalize()}: {miktar} m³ eklendi.")
        else:
            print(f"Hata: {malzeme.capitalize()} eklenemedi! Kapasite aşımı.")

    # Karıştırma işlemi
    print("\nKarıştırma Başlatılıyor...")
    while mixer.karistirma_hizi < 60:
        mixer.karistirma_hizi += 20
        print(f"Hız: {mixer.karistirma_hizi}")
    
    print("\nKalite Kontrol Sonucu:")
    print(mixer.karistirma_baslat(60))

if __name__ == "__main__":
    main()