class DijitalKumpas:
    def __init__(self):
        self.olcum_birimi = "mm"
        self.hassasiyet = 0.01
        self.pil_durumu = 100
        self.kalibrasyon_tarihi = None
        self.hafiza = []
        self.max_olcum = 150  # mm cinsinden maksimum ölçüm kapasitesi

    def birim_degistir(self):
        if self.olcum_birimi == "mm":
            self.olcum_birimi = "inch"
            self.hassasiyet = 0.0004
        else:
            self.olcum_birimi = "mm"
            self.hassasiyet = 0.01
        return f"Ölçüm birimi {self.olcum_birimi} olarak değiştirildi"

    def olcum_yap(self, deger_mm):
        if self.pil_durumu <= 5:
            return "Pil seviyesi düşük! Ölçüm yapılamaz."
        
        try:
            if not 0 <= deger_mm <= self.max_olcum:
                raise ValueError("Ölçüm aralık dışında!")
            
            olcum = deger_mm if self.olcum_birimi == "mm" else self._mm_to_inch(deger_mm)
            self.pil_durumu -= 0.5  # Her ölçümde pil seviyesi azalır
            
            sonuc = self._olcum_formatla(olcum)
            self.hafiza.append(sonuc)
            return sonuc
            
        except ValueError as e:
            return f"Hata: {e}"

    def _mm_to_inch(self, mm):
        return mm / 25.4

    def _olcum_formatla(self, deger):
        birim = self.olcum_birimi
        return f"{deger:.3f} {birim}"

    @property
    def son_olcumler(self):
        return self.hafiza[-5:] if self.hafiza else "Henüz ölçüm yapılmadı"

    def kalibre_et(self):
        from datetime import datetime
        self.kalibrasyon_tarihi = datetime.now()
        return "Kalibrasyon tamamlandı"

class KumpasOlcumManager:
    def __init__(self):
        self.kumpas = DijitalKumpas()
        self.olcum_notlari = {}

    def olcum_al_ve_kaydet(self, deger, not_=None):
        sonuc = self.kumpas.olcum_yap(deger)
        if not_:
            self.olcum_notlari[sonuc] = not_
        return sonuc

    def rapor_olustur(self):
        print("\nÖLÇÜM RAPORU")
        print("-" * 30)
        for i, olcum in enumerate(self.kumpas.hafiza, 1):
            not_ = self.olcum_notlari.get(olcum, "Not girilmedi")
            print(f"Ölçüm {i}: {olcum} - Not: {not_}")
        print(f"\nPil Durumu: %{self.kumpas.pil_durumu:.1f}")

def main():
    manager = KumpasOlcumManager()
    
    # Örnek ölçümler ve notlar
    olcumler = [
        (25.4, "Mil çapı"),
        (10.2, "Delik çapı"),
        (45.7, "Parça genişliği"),
        (12.8, "Kanal derinliği")
    ]

    print("Ölçümler Başlıyor...")
    for deger, not_ in olcumler:
        sonuc = manager.olcum_al_ve_kaydet(deger, not_)
        print(f"Ölçüm: {sonuc}")

    # Birim değiştirme testi
    print("\nBirim Değiştiriliyor...")
    print(manager.kumpas.birim_degistir())
    
    # Yeni ölçüm
    print("\nYeni ölçüm (inch biriminde):")
    print(manager.olcum_al_ve_kaydet(50.8, "2 inch kontrol"))

    # Rapor oluşturma
    manager.rapor_olustur()

if __name__ == "__main__":
    main()