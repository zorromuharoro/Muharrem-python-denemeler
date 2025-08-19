# Öğrenci bilgilerini tutan sınıf
class Ogrenci:
    def __init__(self, ad):
        self.ad = ad
        self.notlar = []  # Öğrencinin notlarını saklar

    def not_ekle(self, not_degeri):
        self.notlar.append(not_degeri)

    def ortalama_hesapla(self):
        if len(self.notlar) == 0:
            return 0
        toplam = 0
        for not_degeri in self.notlar:
            toplam += not_degeri
        return toplam / len(self.notlar)

# Ortalama puana göre harf notu belirleme fonksiyonu
def harf_notu(ortalama):
    if ortalama >= 90:
        return 'A'
    elif ortalama >= 80:
        return 'B'
    elif ortalama >= 70:
        return 'C'
    elif ortalama >= 60:
        return 'D'
    else:
        return 'F'

# Lambda fonksiyonu ile ortalamayı yuvarlama
yuvarla = lambda x: round(x, 2)

def ana():
    ogrenci_listesi = []  # Girilen tüm öğrencileri saklar

    while True:
        ad = input("Öğrencinin adını giriniz (çıkmak için 'q'): ")
        if ad.lower() == 'q':
            break

        ogrenci = Ogrenci(ad)
        try:
            not_adedi = int(input("Kaç tane not gireceksiniz? "))
        except ValueError:
            print("Lütfen geçerli bir sayı giriniz!")
            continue

        # Öğrencinin notlarını girme (for döngüsü kullanıldı)
        for i in range(not_adedi):
            try:
                not_degeri = float(input(f"{i+1}. notu giriniz: "))
            except ValueError:
                print("Lütfen geçerli bir sayı giriniz!")
                continue
            ogrenci.not_ekle(not_degeri)

        ogrenci_listesi.append(ogrenci)
        print()  # Satır arası boşluk

    # Girilen tüm öğrenciler için ortalama ve harf notlarını hesaplayıp yazdırma
    print("\nÖğrenci Sonuçları:")
    for o in ogrenci_listesi:
        ortalama = o.ortalama_hesapla()
        ortalama = yuvarla(ortalama)
        harf = harf_notu(ortalama)
        print(f"{o.ad}: Ortalama = {ortalama}, Harf Notu = {harf}")

if __name__ == '__main__':
    ana()
