import csv
from statistics import mean

class VeriHatasi(Exception):
    pass

def veri_analiz(dosya_adi, esik_deger):
    try:
        with open(dosya_adi, newline='') as dosya:
            veri = list(csv.DictReader(dosya))
            if not veri:
                raise VeriHatasi("Boş dosya!")
            
            yuksek_kapanis = list(filter(lambda x: float(x["Kapanış"]) > esik_deger, veri))
            
            gunluk_degisim = [float(g["Yüksek"]) - float(g["Düşük"]) for g in veri]
            
            return {
                "riksi_gunler": len(yuksek_kapanis),
                "ortalama_degisim": round(mean(gunluk_degisim), 2),
                "maks_kar": max([float(g["Kapanış"]) - float(g["Açılış"]) for g in veri])
            }
    except FileNotFoundError:
        raise VeriHatasi("Dosya bulunamadı!")
    
try:
    sonuc = veri_analiz("hisse_verisi.csv", 100.50)
    print(f"""📈 Borsa Analiz Sonuçları:
Riskli Gün Sayısı: {sonuc['riskli_gunler']}
Ortalama Dalgalanma: {sonuc['ortalama_degisim']} TL
Günlük Maks Kar: {sonuc['maks_kar']:.2f} TL""")

except VeriHatasi as vh:
    print(f"Hata: {vh}")
except KeyError:
    print("Geçersiz veri formatı!")