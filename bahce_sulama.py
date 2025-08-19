import random
from datetime import datetime, timedelta
import logging
import json
import os
from typing import Dict, List, Tuple, Optional
import asyncio

class Bitki:
    def __init__(self, ad: str, gunluk_su_ihtiyaci: float, buyume_hizi: float, hasat_suresi: int):
        self.ad = ad
        self.gunluk_su_ihtiyaci = gunluk_su_ihtiyaci
        self.buyume_hizi = buyume_hizi
        self.hasat_suresi = hasat_suresi
        self.son_sulama_tarihi = None
        self.ekim_tarihi = None
        self.olgunluk = 0.0

    def sula(self, miktar: float) -> float:
        self.son_sulama_tarihi = datetime.now()
        return min(self.gunluk_su_ihtiyaci, miktar)

    def buyut(self) -> None:
        if self.ekim_tarihi:
            gecen_gun = (datetime.now() - self.ekim_tarihi).days
            self.olgunluk = min(100.0, gecen_gun * self.buyume_hizi)

    def hasat_edilebilir_mi(self) -> bool:
        return self.olgunluk >= 100.0

class AkilliSulamaSistemi:
    def __init__(self):
        self.su_tanki = 1000.0
        self.bitkiler: Dict[str, List[Bitki]] = {}
        self.hava_durumu: Dict[str, float] = {"sicaklik": 25.0, "nem": 60.0, "yagis_olasiligi": 10.0}
        self.tarih = datetime.now()
        self.toplam_su_tuketimi = 0.0
        self.logger = self._logger_olustur()
        self.ayarlar = self._ayarlari_yukle()

    def _logger_olustur(self) -> logging.Logger:
        logger = logging.getLogger("AkilliSulamaSistemi")
        logger.setLevel(logging.DEBUG)
        dosya_handler = logging.FileHandler("sulama_sistemi.log")
        dosya_handler.setLevel(logging.DEBUG)
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        dosya_handler.setFormatter(formatter)
        logger.addHandler(dosya_handler)
        return logger

    def _ayarlari_yukle(self) -> Dict:
        try:
            with open("ayarlar.json", "r") as f:
                return json.load(f)
        except FileNotFoundError:
            varsayilan_ayarlar = {
                "otomatik_sulama": True,
                "su_tasarrufu_modu": False,
                "uyari_esigi": 200.0
            }
            with open("ayarlar.json", "w") as f:
                json.dump(varsayilan_ayarlar, f)
            return varsayilan_ayarlar

    def bitki_ekle(self, ad: str, adet: int) -> None:
        if ad not in self.bitkiler:
            self.bitkiler[ad] = []
        
        for _ in range(adet):
            if ad == "Marul":
                yeni_bitki = Bitki("Marul", 0.5, 5.0, 30)
            elif ad == "Biber":
                yeni_bitki = Bitki("Biber", 0.7, 3.0, 60)
            else:
                raise ValueError(f"Bilinmeyen bitki türü: {ad}")
            
            yeni_bitki.ekim_tarihi = self.tarih
            self.bitkiler[ad].append(yeni_bitki)
        
        self.logger.info(f"{adet} adet {ad} eklendi.")

    async def sulama_yap(self, bitki_adi: str) -> None:
        if bitki_adi not in self.bitkiler:
            print(f"{bitki_adi} bahçenizde bulunmuyor.")
            return

        toplam_sulama = 0.0
        for bitki in self.bitkiler[bitki_adi]:
            ihtiyac = bitki.gunluk_su_ihtiyaci * self.hava_durumu_etkisi()
            if self.su_tanki >= ihtiyac:
                sulanan = bitki.sula(ihtiyac)
                self.su_tanki -= sulanan
                toplam_sulama += sulanan
                self.toplam_su_tuketimi += sulanan
                await asyncio.sleep(0.1)  # Sulama işlemi simülasyonu
            else:
                print(f"Uyarı: Su tankında yeterli su yok! {bitki_adi} sulanamadı.")
                self.logger.warning(f"Su yetersizliği nedeniyle {bitki_adi} sulanamadı.")
                break

        print(f"{bitki_adi} sulandı. Toplam kullanılan su: {toplam_sulama:.2f} litre.")
        print(f"Tankta kalan su miktarı: {self.su_tanki:.2f} litre.")
        self.logger.info(f"{bitki_adi} sulandı. Kullanılan su: {toplam_sulama:.2f} litre. Kalan su: {self.su_tanki:.2f} litre.")

    def hava_durumu_etkisi(self) -> float:
        sicaklik_etkisi = 1 + (self.hava_durumu["sicaklik"] - 25) / 100
        nem_etkisi = 1 - (self.hava_durumu["nem"] - 60) / 200
        yagis_etkisi = 1 - self.hava_durumu["yagis_olasiligi"] / 100
        return sicaklik_etkisi * nem_etkisi * yagis_etkisi

    def hava_durumu_guncelle(self) -> None:
        self.hava_durumu["sicaklik"] = random.uniform(15, 35)
        self.hava_durumu["nem"] = random.uniform(30, 90)
        self.hava_durumu["yagis_olasiligi"] = random.uniform(0, 100)
        self.logger.info(f"Hava durumu güncellendi: {self.hava_durumu}")

    def gun_ilerlet(self) -> None:
        self.tarih += timedelta(days=1)
        self.hava_durumu_guncelle()
        for bitki_listesi in self.bitkiler.values():
            for bitki in bitki_listesi:
                bitki.buyut()
        
        if self.ayarlar["otomatik_sulama"]:
            self.otomatik_sulama()

        if self.su_tanki <= self.ayarlar["uyari_esigi"]:
            print(f"Uyarı: Su seviyesi düşük! Kalan su: {self.su_tanki:.2f} litre")
            self.logger.warning(f"Su seviyesi düşük. Kalan su: {self.su_tanki:.2f} litre")

    def otomatik_sulama(self) -> None:
        for bitki_adi, bitki_listesi in self.bitkiler.items():
            toplam_ihtiyac = sum(bitki.gunluk_su_ihtiyaci for bitki in bitki_listesi) * self.hava_durumu_etkisi()
            if self.su_tanki >= toplam_ihtiyac:
                asyncio.run(self.sulama_yap(bitki_adi))
            else:
                print(f"Otomatik sulama için yeterli su yok. {bitki_adi} sulanamadı.")
                self.logger.warning(f"Otomatik sulama başarısız. Su yetersiz. {bitki_adi} sulanamadı.")

    def su_tanki_doldur(self, miktar: float) -> None:
        self.su_tanki = min(1000.0, self.su_tanki + miktar)
        print(f"Su tankı dolduruldu. Yeni su miktarı: {self.su_tanki:.2f} litre")
        self.logger.info(f"Su tankı dolduruldu. Yeni miktar: {self.su_tanki:.2f} litre")

    def rapor_olustur(self) -> str:
        rapor = f"Tarih: {self.tarih.strftime('%Y-%m-%d')}\n"
        rapor += f"Toplam su tüketimi: {self.toplam_su_tuketimi:.2f} litre\n"
        rapor += f"Kalan su miktarı: {self.su_tanki:.2f} litre\n"
        rapor += "Bitki durumu:\n"
        for bitki_adi, bitki_listesi in self.bitkiler.items():
            ortalama_olgunluk = sum(bitki.olgunluk for bitki in bitki_listesi) / len(bitki_listesi)
            rapor += f"  {bitki_adi}: {len(bitki_listesi)} adet, Ortalama olgunluk: {ortalama_olgunluk:.2f}%\n"
        return rapor

    def ayarlari_guncelle(self, yeni_ayarlar: Dict) -> None:
        self.ayarlar.update(yeni_ayarlar)
        with open("ayarlar.json", "w") as f:
            json.dump(self.ayarlar, f)
        self.logger.info(f"Ayarlar güncellendi: {self.ayarlar}")

async def ana_menu(sistem: AkilliSulamaSistemi) -> None:
    while True:
        print("\n=== Akıllı Sulama Sistemi ===")
        print("1- Bitki ekle")
        print("2- Manuel sulama yap")
        print("3- Sistem durumunu göster")
        print("4- Gün ilerlet")
        print("5- Su tankını doldur")
        print("6- Rapor oluştur")
        print("7- Ayarları güncelle")
        print("8- Çıkış")

        secim = input("Lütfen bir işlem seçin (1-8): ")

        if secim == "1":
            bitki_adi = input("Eklemek istediğiniz bitki adı: ")
            adet = int(input("Kaç adet eklemek istiyorsunuz? "))
            sistem.bitki_ekle(bitki_adi, adet)

        elif secim == "2":
            bitki_adi = input("Sulamak istediğiniz bitki adı: ")
            await sistem.sulama_yap(bitki_adi)

        elif secim == "3":
            print(sistem.rapor_olustur())

        elif secim == "4":
            sistem.gun_ilerlet()
            print("Bir gün ilerledi.")

        elif secim == "5":
            miktar = float(input("Eklemek istediğiniz su miktarı (litre): "))
            sistem.su_tanki_doldur(miktar)

        elif secim == "6":
            rapor = sistem.rapor_olustur()
            print(rapor)
            with open("rapor.txt", "w") as f:
                f.write(rapor)
            print("Rapor 'rapor.txt' dosyasına kaydedildi.")

        elif secim == "7":
            print("Mevcut ayarlar:", sistem.ayarlar)
            yeni_ayarlar = {}
            for anahtar in sistem.ayarlar:
                deger = input(f"{anahtar} için yeni değer (boş bırakırsanız değişmez): ")
                if deger:
                    yeni_ayarlar[anahtar] = type(sistem.ayarlar[anahtar])(deger)
            sistem.ayarlari_guncelle(yeni_ayarlar)

        elif secim == "8":
            print("Sistem kapatılıyor...")
            break

        else:
            print("Geçersiz seçim. Lütfen tekrar deneyin.")

if __name__ == "__main__":
    sistem = AkilliSulamaSistemi()
    asyncio.run(ana_menu(sistem))