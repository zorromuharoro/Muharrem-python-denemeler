import random
from datetime import datetime
import time

class SensorManager:
    def __init__(self):
        self.sicaklik = 0
        self.nem = 0
        self.ph = 0
        self.isik_seviyesi = 0
        self.sensör_aktif = False

    def sensörleri_baslat(self):
        """Sensörleri başlatır"""
        self.sensör_aktif = True
        print("Sensörler başlatıldı...")

    def sensörleri_durdur(self):
        """Sensörleri durdurur"""
        self.sensör_aktif = False
        print("Sensörler durduruldu...")

    def sicaklik_oku(self):
        """Sıcaklık sensöründen veri okur"""
        if self.sensör_aktif:
            # Gerçek sensör entegrasyonu burada yapılacak
            self.sicaklik = random.uniform(15, 35)
            return self.sicaklik
        return None

    def nem_oku(self):
        """Nem sensöründen veri okur"""
        if self.sensör_aktif:
            # Gerçek sensör entegrasyonu burada yapılacak
            self.nem = random.uniform(30, 80)
            return self.nem
        return None

    def ph_oku(self):
        """PH sensöründen veri okur"""
        if self.sensör_aktif:
            # Gerçek sensör entegrasyonu burada yapılacak
            self.ph = random.uniform(4.0, 8.0)
            return self.ph
        return None

    def isik_seviyesi_oku(self):
        """Işık seviyesi sensöründen veri okur"""
        if self.sensör_aktif:
            # Gerçek sensör entegrasyonu burada yapılacak
            self.isik_seviyesi = random.randint(0, 100)
            return self.isik_seviyesi
        return None

    def tum_sensorleri_oku(self):
        """Tüm sensörlerden veri okur"""
        if self.sensör_aktif:
            return {
                'sicaklik': self.sicaklik_oku(),
                'nem': self.nem_oku(),
                'ph': self.ph_oku(),
                'isik_seviyesi': self.isik_seviyesi_oku(),
                'timestamp': datetime.now()
            }
        return None

    def sensör_durumunu_kontrol_et(self):
        """Sensörlerin durumunu kontrol eder"""
        if not self.sensör_aktif:
            return False, "Sensörler aktif değil"
        
        try:
            self.tum_sensorleri_oku()
            return True, "Sensörler normal çalışıyor"
        except Exception as e:
            return False, f"Sensör hatası: {str(e)}" 