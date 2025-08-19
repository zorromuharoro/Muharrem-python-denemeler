class KagitBobin:
    def __init__(self, agirlik, genislik, gramaj, renk):
        self.agirlik = agirlik
        self.genislik = genislik
        self.gramaj = gramaj
        self.renk = renk
        self.uzunluk = self.hesapla_uzunluk()
    
    def hesapla_uzunluk(self):
        return (self.agirlik * 1000) / (self.genislik / 100 * self.gramaj)

class KesmeMakinasi:
    def __init__(self):
        self.kesim_sayisi = 0
    
    def kes(self, bobin, parca_sayisi):
        parca_genislik = bobin.genislik / parca_sayisi
        kesilen_parcalar = []
        
        for i in range(parca_sayisi):
            yeni_parca = KagitBobin(
                agirlik=bobin.agirlik / parca_sayisi,
                genislik=parca_genislik,
                gramaj=bobin.gramaj,
                renk=bobin.renk
            )
            kesilen_parcalar.append(yeni_parca)
            self.kesim_sayisi += 1
            
        return kesilen_parcalar
    
def rapor_yazdir(parcalar):
    print(f"Toplam {len(parcalar)} parça kesildi:")
    for i, parca in enumerate(parcalar, 1):
        print(f"Parça {i}:")
        print(f"  Ağırlık: {parca.agirlik:.2f} kg")
        print(f"  Genişlik: {parca.genislik:.2f} cm")
        print(f"  Uzunluk: {parca.uzunluk:.2f} m")
        print(f"  Gramaj: {parca.gramaj} gr/m²")
        print(f"  Renk: {parca.renk}")
        print()

if __name__ == "__main__":
    
    kg_to_gr = lambda x : x * 1000
    
    ana_bobin = KagitBobin(780, 102, 380, "gri")
    
    print("Orijinal Bobin Bilgileri:")
    print(f"Ağırlık: {ana_bobin.agirlik} kg ({kg_to_gr(ana_bobin.agirlik)} gr)")
    print(f"Genişlik: {ana_bobin.genislik} cm")
    print(f"Uzunluk: {ana_bobin.uzunluk:.2f} m")
    print(f"Gramaj: {ana_bobin.gramaj} gr/m²")
    print(f"Renk: {ana_bobin.renk}")
    print()
    
    makina = KesmeMakinasi()
    
    kesilen_parcalar = makina.kes(ana_bobin, 12)
    
    rapor_yazdir(kesilen_parcalar)
    
    print(f"Toplam kesim sayısı: {makina.kesim_sayisi}")