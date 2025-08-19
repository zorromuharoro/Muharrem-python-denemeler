class Not:
    def __init__(self, baslik, icerik):
        self.baslik = baslik
        self.icerik = icerik

class NotDefteri:
    def __init__(self):
        self.notlar = []
        
    def not_ekle(self, baslik, icerik):
        yeni_not = Not(baslik, icerik)
        self.notlar.append(yeni_not)
        print("Not başarıyla eklendi")
    
    def notlari_listele(self):
        if not self.notlar:
            print("Not defterinizde hiç not bulunmamaktadır.")
        
        else:
            print("Notlar: ")
            for i , notum in enumerate(self.notlar):
                print(f"{i + 1}. {notum.baslik} - {notum.icerik}")
    
    def not_guncelleme(self, index, yeni_baslik, yeni_icerik):
        if 0 <= index < len(self.notlar):
            self.notlar[index].baslik = yeni_baslik
            self.notlar[index].icerik = yeni_icerik
            print("Not başarıya güncellendi.")
            
        else:
            print("Geçersiz indeks.")
    
    def not_sil(self, index):
        if 0 <= index < len(self.notlar):
            silinen_not = self.notlar.pop(index)
            print(f"'{silinen_not.baslik}' başlıklı not silindi.")
        else:
            print("Geçersiz index.")
    

not_defteri = NotDefteri()

while True:
    print("\nNot Defteri Uygulaması")
    print("1. Not Ekle")
    print("2. Notları Listele")
    print("3. Not Güncelle")
    print("4. Not Sil")
    print("5. Çıkış")
    secim = input("Bir seçenek seçiniz (1-5): ")

    if secim == "1":
        baslik = input("Not başlığını giriniz: ")
        icerik = input("Not içeriğini giriniz: ")
        not_defteri.not_ekle(baslik, icerik)
    elif secim == "2":
        not_defteri.notlari_listele()
    elif secim == "3":
        not_defteri.notlari_listele()
        indeks = int(input("Güncellemek istediğiniz notun numarasını giriniz: ")) - 1
        yeni_baslik = input("Yeni başlık: ")
        yeni_icerik = input("Yeni içerik: ")
        not_defteri.not_guncelle(indeks, yeni_baslik, yeni_icerik)
    elif secim == "4":
        not_defteri.notlari_listele()
        indeks = int(input("Silmek istediğiniz notun numarasını giriniz: ")) - 1
        not_defteri.not_sil(indeks)
    elif secim == "5":
        print("Uygulamadan çıkılıyor...")
        break
    else:
        print("Geçersiz seçim, lütfen tekrar deneyin.")
    