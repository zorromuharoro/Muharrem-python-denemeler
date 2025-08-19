id = 1
class LaundryService:
    def __init__(self, musteri_adi, musteri_iletisim, e_posta, kumas_turu, markali, mevsim, id):
        self.musteri_adi = musteri_adi
        self.musteri_iletisim = musteri_iletisim
        self.e_posta = e_posta
        self.kumas_turu = kumas_turu
        self.markali = markali
        self.mevsim = mevsim
        self.id = id
    
    def musteri_detaylari(self):
        print("Müşterinin Özel Detayları:")
        print("Müşteri ID: ", self.id)
        print("Müşteri adı:", self.musteri_adi)
        print("Müşteri iletişim no. :", self.musteri_iletisim)
        print("Müşteri e-posta:", self.e_posta)
        print("Kumaş türü:", self.kumas_turu)
        
        if self.markali == 1:
            a = True
        else:
            a = False
        print("Markalı:", a)
    
    def ucret_hesapla(self):
        a = 0.0

        if self.kumas_turu == "Pamuklu":
            a = 50.0
        elif self.kumas_turu == "İpek":
            a = 30.0
        elif self.kumas_turu == "Yünlü":
            a = 90.0
        elif self.kumas_turu == "Polyester":
            a = 20.0
        
        if self.markali == 1:
            a = 1.5 * a
        else:
            pass
        
        if self.mevsim == "Kış":
            a = 0.5 * a
        else:
            a = 2 * a
        
        print(a)
        return a
    
    def son_detaylar(self):
        self.musteri_detaylari()
        print("Son ücret:", end="")
        
        hesaplanan_ucret = self.ucret_hesapla()
        if hesaplanan_ucret > 200:
            print(" 4 gün içinde iade edilecek")
        else:
            print(" 7 gün içinde iade edilecek")

while True:
    name = input("Adı girin: ")
    contact = int(input("İletişim numarasını girin: "))
    email = input("E-posta adresini girin: ")
    cloth = input("Kumaş türünü girin (Pamuklu, İpek, Yünlü, Polyester): ")
    brand_input = input("Markalı mı ? (Evet ise '1' girin, değilse herhangi bir şey girin): ")
    brand_value = 1 if brand_input == '1' else 0
    season = input("Mevsimi girin (Kış, Yaz vb.): ")
    
    obj = LaundryService(name, contact, email, cloth, brand_value, season, id)
    obj.son_detaylar()
    
    id = id + 1
    z = input("Devam etmek istiyor musunuz (E/H):")
    
    if z.upper() == "E":
        continue
    elif z.upper() == "H":
        print("Ziyaret ettiğiniz için teşekkürler!")
        break
    else:
        print("Geçerli bir seçenek seçin (E veya H)")