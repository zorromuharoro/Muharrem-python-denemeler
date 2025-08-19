import random

class DNAAnalizci:
    def __init__(self, dna_dizisi):
        self.dna = dna_dizisi.upper()
        self.gecerli_nukleotidler = set('ATCG')

    def gecerli_mi(self):
        return all(nukleotid in self.gecerli_nukleotidler for nukleotid in self.dna)

    def nukleotid_frekansi(self):
        return {nukleotid: self.dna.count(nukleotid) for nukleotid in self.gecerli_nukleotidler}

    def rna_ya_cevir(self):
        return self.dna.replace('T', 'U')

    def tamamlayici_dizi(self):
        tamamlayici_sozluk = {'A': 'T', 'T': 'A', 'C': 'G', 'G': 'C'}
        return ''.join(tamamlayici_sozluk[nukleotid] for nukleotid in self.dna)

    def gc_icerigi(self):
        gc_sayisi = self.dna.count('G') + self.dna.count('C')
        return (gc_sayisi / len(self.dna)) * 100

    @staticmethod
    def rastgele_dna_uret(uzunluk):
        return ''.join(random.choice('ATCG') for _ in range(uzunluk))

# Örnek kullanım
rastgele_dna = DNAAnalizci.rastgele_dna_uret(50)
analizci = DNAAnalizci(rastgele_dna)

print(f"DNA Dizisi: {analizci.dna}")
print(f"Geçerli mi: {analizci.gecerli_mi()}")
print(f"Nükleotid Frekansı: {analizci.nukleotid_frekansi()}")
print(f"RNA Transkripsiyonu: {analizci.rna_ya_cevir()}")
print(f"Tamamlayıcı Dizi: {analizci.tamamlayici_dizi()}")
print(f"GC İçeriği: {analizci.gc_icerigi():.2f}%")