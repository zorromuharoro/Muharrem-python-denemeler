import random
class HavaDurumu:
    def __init__(self,sehir, sicaklik, yagis_olasiligi, ruzgar_hizi):
        self.sehir = sehir
        self.sicaklik = sicaklik
        self.yagis_olasiligi = yagis_olasiligi
        self.ruzgar_hizi = ruzgar_hizi
    
    def tahmin_goster(self):
        return f"{self.sehir}: {self.sicaklik}°C, Yağış Olasılığı: ½{self.yagis_olasiligi}, Rüzgar Hızı: {self.ruzgar_hizi}km/s"
    
sehirler = ['İstanbul', 'Ankara', 'İzmir', 'Antalya', 'Trabzon', 'Kayseri']

rastgele = lambda min, max: random.randint(min, max)

def tahmin_olustur(sehir):
    sicaklik = rastgele(-5, 35)
    yagis_olasiligi = rastgele(0, 100)
    ruzgar_hizi = rastgele(0, 50)
    return HavaDurumu(sehir, sicaklik, yagis_olasiligi, ruzgar_hizi)

def haftalik_tahmin(sehir):
    return [tahmin_olustur(sehir) for _ in range(7)]

tum_tahminler = {sehir: haftalik_tahmin(sehir) for sehir in sehirler}

print("Haftalık Hava Durumu Tahminleri: ")

for sehir, tahminler in tum_tahminler.items():
    print(f"\n{sehir} için tahminler: ")
    for gun, tahmin in enumerate(tahminler, 1):
        print(f"Gün {gun}: {tahmin.tahmin_goster()}")
        

en_yuksek_sicaklik = max(
    (tahmin.sicaklik, sehir, gun)
    for sehir, tahminler in tum_tahminler.items()
    for gun, tahmin in enumerate(tahminler, 1)
)

print(f"\nHaftanın en yüksek sıcaklığı: {en_yuksek_sicaklik[0]}°C ({en_yuksek_sicaklik[1]}, Gün {en_yuksek_sicaklik[2]})")

print("\nYüksek yağış olasılığı olan günler (>%70):")

for sehir, tahminler in tum_tahminler.items():
    yagisli_gunler = [(gun, tahmin) for gun, tahmin in enumerate(tahminler, 1) if tahmin.yagis_olasiligi > 70]
    if yagisli_gunler:
        print(f"{sehir}:")
        for gun, tahmin in yagisli_gunler:
            print(f"  Gün {gun}: Yağış Olasılığı %{tahmin.yagis_olasiligi}")