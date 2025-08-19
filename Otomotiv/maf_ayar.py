import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
import matplotlib.pyplot as plt

class MAFSensoru:
    def __init__(self):
        self.voltaj = 0
        self.hava_akisi = 0
    
    def olcum(self, motor_devri, gaz_konumu):
        self.voltaj = np.random.normal(2.5, 0.5) * (motor_devri / 5000) * (gaz_konumu / 100)
        self.hava_akisi = self.voltaj * 10
        return self.voltaj, self.hava_akisi
    
def veri_uret(ornek_sayisi=1000):
    maf_sensoru = MAFSensoru()
    veri = []
    
    for _ in range(ornek_sayisi):
        devir = np.random.randint(800, 6000)
        gaz = np.random.randint(0, 100)
        voltaj, hava_akisi = maf_sensoru.olcum(devir, gaz)
        veri.append([devir, gaz, voltaj, hava_akisi])

    
    return pd.DataFrame(veri, columns= ['Devir', 'Gaz', 'Voltaj', 'HavaAkisi'])
df = veri_uret(5000)
print("Üretilen veri örneği:")
print(df.head())

x = df[['Devir', 'Gaz', 'Voltaj']]
y = df[["HavaAkisi"]]

x_egitim, x_test, y_egitim, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

ro_model = RandomForestRegressor(n_estimators=100, random_state=42)
ro_model.fit(x_egitim, y_egitim.values.ravel())


y_tahmin = ro_model.predict(x_test)

oke = mean_squared_error(y_test, y_tahmin)
r2 = r2_score(y_test, y_tahmin)

print(f"\nModel Performansı:")
print(f"Ortalama Kare Hata (OKH): {oke:.2f}")
print(f"R-kare (R2) Skoru: {r2:.2f}")

ozellik_onem = ro_model.feature_importances_
ozellikler = x.columns
plt.figure(figsize=(10, 6))
plt.bar(ozellikler, ozellik_onem)
plt.title("MAF Sensörü Veri Analizi - Özellik Önem Derecesi")
plt.xlabel("Özellikler")
plt.ylabel("Önem Derecesi")
plt.show()

def maf_sensoru_teshis(voltaj, hava_akisi, devir, gaz):
    beklenen_hava_akisi = ro_model.predict(pd.DataFrame([[devir, gaz, voltaj]], columns=x.columns))[0]

    hata_yuzdesi = abs(hava_akisi - beklenen_hava_akisi) / beklenen_hava_akisi  * 100
    
    if hata_yuzdesi > 15:
        return f"MAF sensörü arızalı olabilir. Hata oranı: {hata_yuzdesi:.2f}%"
    elif hata_yuzdesi > 10:
        return f"MAF sensörü kontrol edilmeli. Hata oranı: {hata_yuzdesi:.2f}%"
    else:
        return f"MAF sensörü normal çalışıyor. Hata oranı: {hata_yuzdesi:.2f}%"

# Örnek MAF sensörü teşhisi
print("\nMAF Sensörü Arıza Teşhisi Örnekleri:")
print(maf_sensoru_teshis(2.5, 25, 3000, 50))
print(maf_sensoru_teshis(3.5, 50, 4000, 80))
print(maf_sensoru_teshis(1.5, 10, 1000, 20))


