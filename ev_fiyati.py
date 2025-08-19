import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

class EvFiyatTahmini:
    def __init__(self):
        self.model = LinearRegression()
        self.x = None
        self.y = None
        
    def veri_olustur(self, orneklem_sayisi=1000):
        np.random.seed(42)
        self.x = np.random.rand(orneklem_sayisi, 3) * 100
        self.y = 50 + 30 * self.x[:, 0] + 20 * self.x[:, 1] + 10 * self.x[:, 2] + np.random.randn(orneklem_sayisi) * 10
        
    def model_egit(self):
        x_train, x_test, y_train, y_test = train_test_split(self.x, self.y, test_size=0.2, random_state=42)
        self.model.fit(x_train, y_train)
        y_pred = self.model.predict(x_test)
        
        mse = mean_squared_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)
        
        print(f"Model Performansı:")
        print(f"Ortalama Kare Hata (MSE): {mse:.2f}")
        print(f"R-kare (R²) Skoru: {r2:.2f}")
        
    def fiyat_tahmin_et(self, alan, oda_sayisi, yas):
        tahmin = self.model.predict([[alan, oda_sayisi, yas]])
        return tahmin[0]

def kullanici_girisi_al():
    alan = float(input("Evin alanını girin (m²): "))
    oda_sayisi = float(input("Oda sayısını girin: "))
    yas = float(input("Evin yaşını girin: "))
    return alan, oda_sayisi, yas 

def model_detaylarini_goster(model):
    print("\nModel Detayları:")
    print(f"Kesme terimi (intercept): {model.intercept_:.2f}")
    print("Katsayılar:")
    for i, katsayi in enumerate(model.coef_):
        print(f"  Özellik {i+1}: {katsayi:.2f}")

def main():
    ev_fiyat_tahmini = EvFiyatTahmini()
    ev_fiyat_tahmini.veri_olustur()
    ev_fiyat_tahmini.model_egit()
    
    # Model detaylarını göster
    model_detaylarini_goster(ev_fiyat_tahmini.model)
    
    while True:
        print("\nEv fiyatı tahmini için bilgileri girin:")
        alan, oda_sayisi, yas = kullanici_girisi_al()
        tahmin = ev_fiyat_tahmini.fiyat_tahmin_et(alan, oda_sayisi, yas)
        print(f"\nTahmini ev fiyatı: {tahmin:.2f} birim")
        
        devam = input("\nBaşka bir tahmin yapmak ister misiniz? (e/h): ")
        
        if devam.lower() != "e":
            break
    
    print("Program sonlandırıldı.")

if __name__ == "__main__":
    main()
