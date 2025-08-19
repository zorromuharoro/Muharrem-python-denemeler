class Ogrenci:
    def __init__(self, ogrenci_numarasi, ad, soyad):
        self.ogrenci_numarasi = ogrenci_numarasi
        self.ad = ad
        self.soyad = soyad
        self.notlar = {}
        
    def not_ekle(self, ders, notu):
        if 0 <= notu <= 100:
            self.notlar[ders] = notu
            print(f"{ders} dersine {notu} notu eklendi.")
        else:
            print("Not 0 ile 100 arasında olmalıdır.")
    
    def ogrenci_bilgileri(self):
        print(f"Öğrenci Numarası: {self.ogrenci_numarasi}")
        print(f"Ad: {self.ad}")
        print(f"Soyad: {self.soyad}")
        for ders, notu in self.notlar.items():
            print(f"{ders}: {notu}")
        print("_" * 30)

class Okul:
    def __init__(self):
        self.ogrenciler = []
        
    def ogrenci_bul(self, ogrenci_numarasi):
        for ogrenci in self.ogrenciler:
            if ogrenci.ogrenci_numarasi == ogrenci_numarasi:
                return ogrenci
        return None
    
    def ogrenci_ekle(self, ogrenci_numarasi, ad, soyad):
        yeni_ogrenci = Ogrenci(ogrenci_numarasi, ad, soyad)
        self.ogrenciler.append(yeni_ogrenci)
        print(f"{ad} {soyad} öğrenci olarak eklendi.")
    
    def ogrenciye_not_ekle(self, ogrenci_numarasi, ders, notu):
        ogrenci = self.ogrenci_bul(ogrenci_numarasi)
        
        if ogrenci:
            ogrenci.not_ekle(ders, notu)
        else:
            print("Öğrenci bulunamadı.")
    
    def tum_ogrencileri_goster(self):
        for ogrenci in self.ogrenciler:
            ogrenci.ogrenci_bilgileri()
            
def menu():
    okul = Okul()
    
    while True:
        print("\n1. Öğrenci Ekle")
        print("2. Öğrenciye Not Ekle")
        print("3. Tüm Öğrencileri Göster")
        print("4. Çıkış Yap")
        
        secim = input("\nBir seçenek seçiniz: ")
        
        if secim == "1":
            ogrenci_numarasi = input("Öğrenci Numarası: ")
            ad = input("Ad: ")
            soyad = input("Soyad: ")
            okul.ogrenci_ekle(ogrenci_numarasi, ad, soyad)

        elif secim == "2":
            ogrenci_numarasi = input("Öğrenci Numarası: ")
            ders = input("Ders: ")
            notu = float(input("Not: "))
            okul.ogrenciye_not_ekle(ogrenci_numarasi, ders, notu)
        elif secim == '3':
            okul.tum_ogrencileri_goster()

        elif secim == '4':
            print("Çıkış yapılıyor...")
            break

        else:
            print("Geçersiz seçim, tekrar deneyin.")

menu()