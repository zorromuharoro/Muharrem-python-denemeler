import json
import time
from database.db_manager import DatabaseManager
from sensors.sensor_manager import SensorManager
from datetime import datetime
import os

class SeraKontrol:
    def __init__(self):
        self.secilmis_uretilecek_urun = []
        self.su_depo_seviyesi = 0
        self.uretilmeye_gecilen_urun_ve_adeti = {}
        self.ph_arttirici = 0
        self.ph_dusurucu = 0
        self.yapay_isik = False
        self.yapay_isik_siddeti = 0
        self.ortam_sicaklik = 0
        
        # Yeni bileşenler
        self.db = DatabaseManager()
        self.sensor = SensorManager()
        self.bitki_profilleri = self._bitki_profillerini_yukle()
        
    def _bitki_profillerini_yukle(self):
        """Bitki profillerini JSON dosyasından yükler"""
        try:
            with open('config/bitki_profilleri.json', 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print("Bitki profilleri dosyası bulunamadı!")
            return {}
            
    def uretilecek_urun(self):
        print("Lütfen üretilmesini istediğiniz ürünü seçiniz!!\n")
        print("""
              
              - Marul
              - Bamya
              - Çilek
              
              \n""")
        
        try:
            secim = input("Lütfen birini seçiniz ve ismini yazınız : ")
            
            if secim.lower() in self.bitki_profilleri:
                self.secilmis_uretilecek_urun.append(secim)
                print(f"Seçilen ürün : {self.secilmis_uretilecek_urun[0]} olarak belirlendi!\n")
                return True
            else:
                print("Geçersiz ürün seçimi!\n")
                return False
        except ValueError:
            print("Lütfen sayısal değerler girmeyiniz!\n")
            return False
            
    def depo_su_doldur(self):
        print("Su deposunu doldurma işlemi...\n")
        try:
            max_su = 10000
            eklenebilir_su_miktari = max_su - self.su_depo_seviyesi
            doldur = int(input("Kaç litre su doldurmak istersiniz? (1/10000)L : "))
            
            if 1 <= doldur <= 10000:
                if doldur > eklenebilir_su_miktari:
                    self.su_depo_seviyesi += eklenebilir_su_miktari
                    print(f"Eklemek istedğiniz miktar {doldur}L kapasiteyi aştığı için max eklenebilir miktar eklenecektir {eklenebilir_su_miktari}L eklenecektir.\n")
                    print(f"Depo seviyesi {self.su_depo_seviyesi}L\n")
                else:
                    self.su_depo_seviyesi += doldur
                    print(f"Su deponuza {doldur}L eklendi ve şuanki seviye {self.su_depo_seviyesi}L\n")
                
                # Veritabanına kaydet
                self.db.sistem_durumu_guncelle(
                    self.su_depo_seviyesi,
                    self.ph_arttirici,
                    self.ph_dusurucu,
                    self.yapay_isik,
                    self.yapay_isik_siddeti
                )
                return True
        except ValueError:
            print("Lütfen sayısal değerler giriniz!\n")
        return False
    
    def uretime_gec_hazirlik(self):
        if not self.secilmis_uretilecek_urun:
            print("Önce üretilecek ürünü seçmelisiniz!\n")
            return False
            
        print("Üretim hazırlıkları başladı!...\n")
        print(f"Seçilen ürün : {self.secilmis_uretilecek_urun[0]}\n")
        try:
            secim = int(input(f"{self.secilmis_uretilecek_urun[0]} Kaç kök yetiştirmek istersiniz? : "))
            print(f"{secim} adet {self.secilmis_uretilecek_urun[0]} kökü seçtiniz!...\n")
            
            if self.secilmis_uretilecek_urun[0] in self.bitki_profilleri:
                self.uretilmeye_gecilen_urun_ve_adeti[self.secilmis_uretilecek_urun[0]] = secim
                print(f"Üretilecek ürün ve adeti : {self.uretilmeye_gecilen_urun_ve_adeti}\n")
                
                # Veritabanına kaydet
                uretim_id = self.db.uretim_kaydi_ekle(
                    self.secilmis_uretilecek_urun[0],
                    secim
                )
                
                # Sensörleri başlat
                self.sensor.sensörleri_baslat()
                
                return True
            else:
                print("Hatalı işlemler yapıldı!\n")
                return False
        except ValueError:
            print("Lütfen sadece sayısal değerler giriniz...\n")
            return False
            
    def kaynak_kontrol(self):
        if not self.secilmis_uretilecek_urun:
            return False
            
        urun = self.secilmis_uretilecek_urun[0]
        adet = self.uretilmeye_gecilen_urun_ve_adeti[urun]
        profil = self.bitki_profilleri[urun]
            
        gerekli_su = adet * profil["su_per_kok"]
        if self.su_depo_seviyesi < gerekli_su:
            print(f"Yetersiz su!. Gereli su:  {gerekli_su}L. Mevcut su: {self.su_depo_seviyesi}L")
            return False
            
        # Sensör verilerini kontrol et
        sensor_verileri = self.sensor.tum_sensorleri_oku()
        if sensor_verileri:
            if sensor_verileri['sicaklik'] != profil["sicaklik"]:
                print(f"Sıcaklık : {profil['sicaklik']}°C olmalı!")
                return False
                
            if not (profil["ph_araligi"][0] <= sensor_verileri['ph'] <= profil["ph_araligi"][1]):
                print(f"PH değeri {profil['ph_araligi'][0]} - {profil['ph_araligi'][1]} arasında olmalı!")
                return False
        
        return True
    
    def anlik_ph(self):
        sensor_verileri = self.sensor.tum_sensorleri_oku()
        if not sensor_verileri:
            print("Sensör verileri okunamıyor!")
            return False
            
        urun = self.secilmis_uretilecek_urun[0]
        profil = self.bitki_profilleri[urun]
        
        if sensor_verileri['ph'] < profil["ph_araligi"][0]:
            print("Düşük ph lütfen artırın")
            ph_farki = profil["ph_araligi"][0] - sensor_verileri['ph']
            gerekli_artirici = ph_farki / 0.3  # 1L artırıcı = PH +0.3
            if self.ph_arttirici >= gerekli_artirici:
                print(f"Kullanılan artırıcı {gerekli_artirici}L\n")
                self.ph_arttirici -= gerekli_artirici
                return True
            else:
                print("Yetersiz PH artırıcı!")
                return False
                
        elif sensor_verileri['ph'] > profil["ph_araligi"][1]:
            print("Yüksek ph lütfen düşürün")
            ph_farki = sensor_verileri['ph'] - profil["ph_araligi"][1]
            gerekli_dusurucu = ph_farki / 0.3  # 1L düşürücü = PH -0.3
            if self.ph_dusurucu >= gerekli_dusurucu:
                print(f"Kullanılan düşürücü {gerekli_dusurucu}L\n")
                self.ph_dusurucu -= gerekli_dusurucu
                return True
            else:
                print("Yetersiz PH düşürücü!")
                return False
                
        return True
    
    def uretim(self):
        if not self.secilmis_uretilecek_urun:
            print("Önce üretilecek ürünü seçmelisiniz!\n")
            return False
            
        secim = input("Üretim süreci başlatılsınmı? (E/H):")
        if secim.lower() == "e":
            print("Üretim başlamıştır...\n")
            
            # Sensör verilerini sürekli oku ve kaydet
            urun = self.secilmis_uretilecek_urun[0]
            uretim_id = self.db.uretim_kaydi_ekle(urun, self.uretilmeye_gecilen_urun_ve_adeti[urun])
            
            try:
                while True:
                    sensor_verileri = self.sensor.tum_sensorleri_oku()
                    if sensor_verileri:
                        self.db.sensor_verisi_ekle(
                            uretim_id,
                            sensor_verileri['sicaklik'],
                            sensor_verileri['nem'],
                            sensor_verileri['ph'],
                            sensor_verileri['isik_seviyesi']
                        )
                        
                        # Sistem durumunu güncelle
                        self.db.sistem_durumu_guncelle(
                            self.su_depo_seviyesi,
                            self.ph_arttirici,
                            self.ph_dusurucu,
                            self.yapay_isik,
                            self.yapay_isik_siddeti
                        )
                        
                    time.sleep(60)  # Her dakika veri topla
                    
            except KeyboardInterrupt:
                print("\nÜretim süreci durduruldu.")
                self.sensor.sensörleri_durdur()
                return True
                
        else:
            print("hatalı işlem yaptınız!\n")
            return False
    
    def ph_sivilari(self):
        print("PH sıvı takviyesi işlemi\n")
        try:
            secim = input("PH yükseltici ve düşürücü eklemek için (+ veya -) ifadelerini giriniz : ")
            
            if secim == "+":
                global_variable = "ph_arttirici"
            elif secim == "-":
                global_variable = "ph_dusurucu"
            else:
                print("Hatalı seçim yaptınız. Lütfen sadece '+' veya '-' giriniz.")
                return False
            
            ilgili_ph = getattr(self, global_variable)
            max_ph_seviyesi = 1000
            eklenebilir_seviye = max_ph_seviyesi - ilgili_ph

            doldur = int(input(f"Lütfen PH {global_variable} deposuna eklenecek miktarı giriniz! Max: 1000L: "))
            
            if doldur > 0 and doldur <= 1000:
                if doldur > eklenebilir_seviye:
                    ilgili_ph += eklenebilir_seviye
                    print(f"PH max {eklenebilir_seviye}L kadar doldurulabilir ve o kadar dolduruldu. Mevcut seviye: {ilgili_ph}L.\n")
                else:
                    ilgili_ph += doldur
                    print(f"PH {global_variable} {doldur}L kadar dolum yapıldı. Mevcut seviye: {ilgili_ph}L.\n")
                
                setattr(self, global_variable, ilgili_ph)
                
                # Veritabanına kaydet
                self.db.sistem_durumu_guncelle(
                    self.su_depo_seviyesi,
                    self.ph_arttirici,
                    self.ph_dusurucu,
                    self.yapay_isik,
                    self.yapay_isik_siddeti
                )
                return True
            else:
                print("Hatalı işlem yaptınız...\n")
                return False
        except ValueError:
            print("Hatalı değerler girildi.\n")
            return False

    def yapay_gunes_isigi(self):
        print("Yapay olarak güneşlendiriliyor...\n")
        try:
            secim = input("Yapay ışığı açmak istermisiniz?... (E/H) : ")
            if secim.isdigit():
                print("Lütfen sayısal değer girmeyiniz! Sadece 'E' veya 'H' kullanınız.\n")
                return False
            if secim.lower() == "e":
                self.yapay_isik = True
                print("Yapay ışıklandırma devrede...\n")
            elif secim.lower() == "h":
                self.yapay_isik = False
                print("Yapay ışık devre dışı...\n")
            else:
                print("Hatalı işlem yaptınız!\n")
                return False
                
            # Veritabanına kaydet
            self.db.sistem_durumu_guncelle(
                self.su_depo_seviyesi,
                self.ph_arttirici,
                self.ph_dusurucu,
                self.yapay_isik,
                self.yapay_isik_siddeti
            )
            return True
        except ValueError:
            print("Lütfen sayısal değer kullanmayınız!\n")
            return False
    
    def yapay_gunes_isigi_siddeti(self):
        print("Yapay güneş ışığı şiddeti ayarlama...\n")
        if self.yapay_isik:
            try:
                siddet = int(input("Işık şiddetini beliryiniz : "))
                if siddet > 0 and siddet <= 100:
                    self.yapay_isik_siddeti = siddet
                    print(f"Işık şiddeti {self.yapay_isik_siddeti} olarak belirlendi...\n")
                    
                    # Veritabanına kaydet
                    self.db.sistem_durumu_guncelle(
                        self.su_depo_seviyesi,
                        self.ph_arttirici,
                        self.ph_dusurucu,
                        self.yapay_isik,
                        self.yapay_isik_siddeti
                    )
                    return True
                else:
                    print("Lütfen geçerli değerler giriniz!\n")
                    return False
            except ValueError:
                print("Lütfen sayısal değer giriniz!\n")
                return False
        else:
            print("Lütfen öncelikle yapay ışıklandırmayı devreye alınız...\n")
            return False
    
    def ortam_sicakligi(self):
        print("Lütfen Ortam sıcaklığını uygun seviyeye getirin...\n")
        try:
            seviye = int(input("Lütfen ortam sıcaklığını belirleyin : "))
            if seviye >= -10 and seviye <= 55:
                self.ortam_sicaklik = seviye
                print(f"Ortam sıcaklığı {self.ortam_sicaklik}'C olarak belirlendi!\n")
                
                # Sensör verilerini güncelle
                sensor_verileri = self.sensor.tum_sensorleri_oku()
                if sensor_verileri:
                    sensor_verileri['sicaklik'] = seviye
                
                return True
            else:
                print("Hatalı işlemde bulunuldu!...\n")
                return False
        except ValueError:
            print("Lütfen sayısal değer giriniz!\n")
            return False
    
    def durum_raporu(self):
        print("--- Durum raporu ---\n")
        if self.secilmis_uretilecek_urun:
            print(f"Seçilmiş üretime hazır ürün : {self.secilmis_uretilecek_urun[0]}")
            urun = self.secilmis_uretilecek_urun[0]
            adet = self.uretilmeye_gecilen_urun_ve_adeti.get(urun, 0)
            print(f"Üretime geçilecek ürün ve adeti : {urun} ({adet} adet)")
        
        print(f"Su deposu seviyesi : {self.su_depo_seviyesi}L")
        print(f"PH yükseltici seviyesi : {self.ph_arttirici}L")
        print(f"PH düşürücü seviyesi : {self.ph_dusurucu}L")
        print(f"Yapay ışık Açık/Kapalı : {'Açık' if self.yapay_isik else 'Kapalı'}")
        
        # Sensör verilerini göster
        sensor_verileri = self.sensor.tum_sensorleri_oku()
        if sensor_verileri:
            print("\nSensör Verileri:")
            print(f"Sıcaklık: {sensor_verileri['sicaklik']}°C")
            print(f"Nem: {sensor_verileri['nem']}%")
            print(f"PH: {sensor_verileri['ph']}")
            print(f"Işık Seviyesi: {sensor_verileri['isik_seviyesi']}%")
        
        # Son üretim kayıtlarını göster
        print("\nSon Üretim Kayıtları:")
        son_kayitlar = self.db.son_uretim_kayitlarini_getir(limit=5)
        for kayit in son_kayitlar:
            print(f"Ürün: {kayit[1]}, Adet: {kayit[4]}, Durum: {kayit[5]}")
    
def main():
    kont = SeraKontrol()
    print("--- Sera Kontrol Ünitesi ---")
    print("""
          1 - Durum raporu
          2 - Üretilecek ürün seç
          3 - Su deposu doldur
          4 - PH sıvıları doldur
          5 - Üretim hazırlığı yap
          6 - Yapay güneş ışığı ayarla
          7 - Yapay güneş ışığı şiddeti ayarla
          8 - Ortam sıcaklığı ayarla
          9 - Çıkış
          """)
    while True:
        menu_secim = input("Lütfen bir işlem seçiniz (1-9) :")
        if menu_secim == "1":
            kont.durum_raporu()
        elif menu_secim == "2":
            kont.uretilecek_urun()
        elif menu_secim == "3":
            kont.depo_su_doldur()
        elif menu_secim == "4":
            kont.ph_sivilari()
        elif menu_secim == "5":
            kont.uretime_gec_hazirlik()
        elif menu_secim == "6":
            kont.yapay_gunes_isigi()
        elif menu_secim == "7":
            kont.yapay_gunes_isigi_siddeti()
        elif menu_secim == "8":
            kont.ortam_sicakligi()
        elif menu_secim == "9":
            print("Program kapatılıyor...\n")
            break
        else:
            print("Hatalı seçim...\n")         
if __name__ == "__main__":
    main() 
            
