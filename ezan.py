from dataclasses import dataclass
from typing import List, Dict, Optional
import datetime
import json
import matplotlib.pyplot as plt
import pandas as pd
from decimal import Decimal
import logging

# Loglama konfigürasyonu
logging.basicConfig(
    filename='yakit_analiz.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

@dataclass
class YakitFiyatlari:
    dizel: float
    benzin: float
    tarih: datetime.date

@dataclass
class AracBilgileri:
    marka: str
    model: str
    yil: int
    motor_hacmi: float
    yakit_tipi: str
    yakit_tuketimi: float  # 100 km'deki tüketim
    bakim_maliyeti: float
    vergi_tutari: float
    sigorta_tutari: float

class YakitAnalizci:
    def __init__(self):
        self.yakit_fiyatlari_listesi: List[YakitFiyatlari] = []
        self.araclar: Dict[str, AracBilgileri] = {}
        self.sonuclar: Dict[str, Dict] = {}
        
    def yakit_fiyati_ekle(self, dizel: float, benzin: float, tarih: datetime.date = None):
        """Yakıt fiyatlarını sisteme ekler."""
        try:
            if tarih is None:
                tarih = datetime.date.today()
            
            yeni_fiyat = YakitFiyatlari(dizel=dizel, benzin=benzin, tarih=tarih)
            self.yakit_fiyatlari_listesi.append(yeni_fiyat)
            logging.info(f"Yeni yakıt fiyatı eklendi: Dizel={dizel}, Benzin={benzin}, Tarih={tarih}")
            
        except Exception as e:
            logging.error(f"Yakıt fiyatı eklenirken hata oluştu: {str(e)}")
            raise
    
    def arac_ekle(self, id: str, **kwargs):
        """Sisteme yeni araç ekler."""
        try:
            arac = AracBilgileri(**kwargs)
            self.araclar[id] = arac
            logging.info(f"Yeni araç eklendi: ID={id}, Araç={arac}")
            return True
            
        except Exception as e:
            logging.error(f"Araç eklenirken hata oluştu: {str(e)}")
            return False

    def yillik_yakit_maliyeti_hesapla(self, arac_id: str, yillik_km: float) -> Optional[float]:
        """Bir aracın yıllık yakıt maliyetini hesaplar."""
        try:
            arac = self.araclar[arac_id]
            guncel_fiyat = self.yakit_fiyatlari_listesi[-1]
            
            if arac.yakit_tipi.lower() == "dizel":
                yakit_fiyati = guncel_fiyat.dizel
            else:
                yakit_fiyati = guncel_fiyat.benzin
                
            yillik_tuketim = (yillik_km / 100) * arac.yakit_tuketimi
            maliyet = yillik_tuketim * yakit_fiyati
            
            return round(maliyet, 2)
            
        except Exception as e:
            logging.error(f"Yıllık yakıt maliyeti hesaplanırken hata oluştu: {str(e)}")
            return None

    def toplam_masraf_hesapla(self, arac_id: str, yillik_km: float, yil: int) -> Dict:
        """Bir aracın tüm masraflarını hesaplar."""
        try:
            arac = self.araclar[arac_id]
            
            yakit_maliyeti = self.yillik_yakit_maliyeti_hesapla(arac_id, yillik_km)
            toplam_bakim = arac.bakim_maliyeti * yil
            toplam_vergi = arac.vergi_tutari * yil
            toplam_sigorta = arac.sigorta_tutari * yil
            
            return {
                "yakit_maliyeti": yakit_maliyeti * yil,
                "bakim_maliyeti": toplam_bakim,
                "vergi": toplam_vergi,
                "sigorta": toplam_sigorta,
                "toplam": (yakit_maliyeti * yil) + toplam_bakim + toplam_vergi + toplam_sigorta
            }
            
        except Exception as e:
            logging.error(f"Toplam masraf hesaplanırken hata oluştu: {str(e)}")
            return {}

    def karsilastirma_raporu_olustur(self, arac_id1: str, arac_id2: str, yillik_km: float, yil: int) -> Dict:
        """İki aracı karşılaştıran detaylı rapor oluşturur."""
        try:
            arac1 = self.araclar[arac_id1]
            arac2 = self.araclar[arac_id2]
            
            arac1_masraflar = self.toplam_masraf_hesapla(arac_id1, yillik_km, yil)
            arac2_masraflar = self.toplam_masraf_hesapla(arac_id2, yillik_km, yil)
            
            fark = arac1_masraflar["toplam"] - arac2_masraflar["toplam"]
            
            rapor = {
                "arac1": {
                    "bilgiler": vars(arac1),
                    "masraflar": arac1_masraflar
                },
                "arac2": {
                    "bilgiler": vars(arac2),
                    "masraflar": arac2_masraflar
                },
                "karsilastirma": {
                    "fark": abs(fark),
                    "avantajli_arac": arac_id1 if fark < 0 else arac_id2,
                    "yillik_km": yillik_km,
                    "hesaplanan_yil": yil
                }
            }
            
            self.sonuclar[f"{arac_id1}_vs_{arac_id2}"] = rapor
            return rapor
            
        except Exception as e:
            logging.error(f"Karşılaştırma raporu oluşturulurken hata oluştu: {str(e)}")
            return {}

    def grafik_olustur(self, arac_id1: str, arac_id2: str):
        """Karşılaştırma sonuçlarını görselleştirir."""
        try:
            rapor = self.sonuclar.get(f"{arac_id1}_vs_{arac_id2}")
            if not rapor:
                raise ValueError("Bu araçlar için karşılaştırma raporu bulunamadı!")

            kategoriler = ['Yakıt', 'Bakım', 'Vergi', 'Sigorta', 'Toplam']
            arac1_degerler = [
                rapor['arac1']['masraflar']['yakit_maliyeti'],
                rapor['arac1']['masraflar']['bakim_maliyeti'],
                rapor['arac1']['masraflar']['vergi'],
                rapor['arac1']['masraflar']['sigorta'],
                rapor['arac1']['masraflar']['toplam']
            ]
            arac2_degerler = [
                rapor['arac2']['masraflar']['yakit_maliyeti'],
                rapor['arac2']['masraflar']['bakim_maliyeti'],
                rapor['arac2']['masraflar']['vergi'],
                rapor['arac2']['masraflar']['sigorta'],
                rapor['arac2']['masraflar']['toplam']
            ]

            x = range(len(kategoriler))
            width = 0.35

            fig, ax = plt.subplots(figsize=(12, 6))
            ax.bar([i - width/2 for i in x], arac1_degerler, width, label=arac_id1)
            ax.bar([i + width/2 for i in x], arac2_degerler, width, label=arac_id2)

            ax.set_ylabel('Maliyet (TL)')
            ax.set_title('Araç Karşılaştırma Grafiği')
            ax.set_xticks(x)
            ax.set_xticklabels(kategoriler)
            ax.legend()

            plt.xticks(rotation=45)
            plt.tight_layout()
            
            # Grafiği kaydet
            plt.savefig(f'karsilastirma_{arac_id1}_vs_{arac_id2}.png')
            plt.close()
            
            logging.info(f"Karşılaştırma grafiği oluşturuldu: {arac_id1} vs {arac_id2}")
            
        except Exception as e:
            logging.error(f"Grafik oluşturulurken hata oluştu: {str(e)}")

    def raporu_kaydet(self, arac_id1: str, arac_id2: str, dosya_adi: str = None):
        """Karşılaştırma raporunu JSON formatında kaydeder."""
        try:
            if dosya_adi is None:
                dosya_adi = f"rapor_{arac_id1}_vs_{arac_id2}_{datetime.date.today()}.json"
                
            rapor = self.sonuclar.get(f"{arac_id1}_vs_{arac_id2}")
            if not rapor:
                raise ValueError("Bu araçlar için karşılaştırma raporu bulunamadı!")
                
            with open(dosya_adi, 'w', encoding='utf-8') as f:
                json.dump(rapor, f, ensure_ascii=False, indent=4, default=str)
                
            logging.info(f"Rapor kaydedildi: {dosya_adi}")
            
        except Exception as e:
            logging.error(f"Rapor kaydedilirken hata oluştu: {str(e)}")

# Örnek Kullanım
if __name__ == "__main__":
    # Analizci örneği oluştur
    analizci = YakitAnalizci()
    
    # Güncel yakıt fiyatlarını ekle
    analizci.yakit_fiyati_ekle(dizel=30.5, benzin=32.1)
    
    # Örnek araçları ekle
    analizci.arac_ekle(
        "arac1",
        marka="Volkswagen",
        model="Golf",
        yil=2022,
        motor_hacmi=1.6,
        yakit_tipi="dizel",
        yakit_tuketimi=5.2,
        bakim_maliyeti=5000,
        vergi_tutari=2500,
        sigorta_tutari=3500
    )
    
    analizci.arac_ekle(
        "arac2",
        marka="Toyota",
        model="Corolla",
        yil=2022,
        motor_hacmi=1.6,
        yakit_tipi="benzin",
        yakit_tuketimi=6.1,
        bakim_maliyeti=4500,
        vergi_tutari=2300,
        sigorta_tutari=3300
    )
    
    # Karşılaştırma raporu oluştur
    rapor = analizci.karsilastirma_raporu_olustur("arac1", "arac2", yillik_km=20000, yil=5)
    
    # Grafik oluştur
    analizci.grafik_olustur("arac1", "arac2")
    
    # Raporu kaydet
    analizci.raporu_kaydet("arac1", "arac2")