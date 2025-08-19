import random
import time

class YolBilgisayari:
    def __init__(self):
        self.toplam_mesafe = 0.0
        self.anlik_hiz = 0
        self.ortalama_hiz = 0
        self.yakit_tuketimi = 0.0
        self.kalan_yakit = 50.0
        self.seyahat_suresi = 0  # 'seyehat_suresi' yerine 'seyahat_suresi' olarak düzeltildi
        
    def guncelle(self, gecen_sure):
        self.anlik_hiz += random.randint(-5, 5)
        self.anlik_hiz = max(0, min(self.anlik_hiz, 120))
        
        mesafe = (self.anlik_hiz * gecen_sure) / 3600
        self.toplam_mesafe += mesafe
        
        self.yakit_tuketimi = 5 + (self.anlik_hiz / 20)
        tuketilen_yakit = (self.yakit_tuketimi * mesafe) / 100
        self.kalan_yakit -= tuketilen_yakit
        
        self.seyahat_suresi += gecen_sure
        
        if self.seyahat_suresi > 0:
            self.ortalama_hiz = (self.toplam_mesafe / self.seyahat_suresi) * 3600
            
    def durum_raporu(self):
        return f"""
        Anlık Hız: {self.anlik_hiz} km/s
        Toplam Mesafe: {self.toplam_mesafe:.2f} km
        Ortalama Hız: {self.ortalama_hiz:.2f} km/s
        Yakıt Tüketimi: {self.yakit_tuketimi:.2f} L/100km
        Kalan Yakıt: {self.kalan_yakit:.2f} L
        Seyahat Süresi: {self.seyahat_suresi // 3600} saat {(self.seyahat_suresi % 3600) // 60} dakika
        """
    
def similasyon(sure):
    bilgisayar = YolBilgisayari()
    baslangic = time.time()
    
    while time.time() - baslangic < sure:
        bilgisayar.guncelle(1)
        time.sleep(0.1)
        
        if random.random() < 0.1:
            print(bilgisayar.durum_raporu())
    print("\nSimülasyon tamamlandı. Son durum:")
    print(bilgisayar.durum_raporu())
    
    return bilgisayar

hesapla_kalan_menzil = lambda bilgisayar: bilgisayar.kalan_yakit / (bilgisayar.yakit_tuketimi / 100)
hesapla_yakit_verimliligi = lambda bilgisayar: bilgisayar.toplam_mesafe / (50 - bilgisayar.kalan_yakit)

if __name__ == "__main__":
    print("Yol bilgisayarı simülasyonu başlıyor...")
    similasyon_suresi = 3600
    son_durum = similasyon(similasyon_suresi)
    
    kalan_menzil = hesapla_kalan_menzil(son_durum)
    yakit_verimliligi = hesapla_yakit_verimliligi(son_durum)
    
    print(f"\nEk Bilgiler:")
    print(f"Tahmini Kalan Menzil: {kalan_menzil:.2f} km")
    print(f"Genel Yakıt Verimliliği: {yakit_verimliligi:.2f} km/L")
    
    def surus_modu_onerisi(bilgisayar):
        if bilgisayar.yakit_tuketimi > 10:
            return "Ekonomi modu önerilir. Yakıt tüketimini azaltmak için hızınızı düşürün."
        elif bilgisayar.anlik_hiz > 100:
            return "Yüksek hız modu. Güvenli sürüş için hız limitlerini aşmamaya dikkat edin."
        else:
            return "Normal sürüş modu. İyi yolculuklar!"

    print(f"\nSürüş Modu Önerisi: {surus_modu_onerisi(son_durum)}")