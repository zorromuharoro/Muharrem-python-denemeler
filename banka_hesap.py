class BankaHesabi:
    def __init__(self, hesap_numarasi, hesap_sahibi, bakiye=0):
        self.hesap_numarasi = hesap_numarasi
        self.hesap_sahibi = hesap_sahibi
        self.bakiye = bakiye

    def para_yatir(self, miktar):
        if miktar > 0:
            self.bakiye += miktar
            print(f"{miktar} TL yatırıldı. Güncel bakiye: {self.bakiye} TL")
        else:
            print("Yatırılacak miktar pozitif olmalıdır.")

    def para_cek(self, miktar):
        if 0 < miktar <= self.bakiye:
            self.bakiye -= miktar
            print(f"{miktar} TL çekildi. Güncel bakiye: {self.bakiye} TL")
        else:
            print("Yetersiz bakiye veya geçersiz miktar.")

    def hesap_bilgileri(self):
        print(f"Hesap Numarası: {self.hesap_numarasi}")
        print(f"Hesap Sahibi: {self.hesap_sahibi}")
        print(f"Güncel Bakiye: {self.bakiye} TL")


class Banka:
    def __init__(self):
        self.hesaplar = []

    def hesap_olustur(self, hesap_numarasi, hesap_sahibi, baslangic_bakiyesi=0):
        yeni_hesap = BankaHesabi(hesap_numarasi, hesap_sahibi, baslangic_bakiyesi)
        self.hesaplar.append(yeni_hesap)
        print(f"{hesap_sahibi} için yeni hesap oluşturuldu. Hesap Numarası: {hesap_numarasi}")

    def hesap_bul(self, hesap_numarasi):
        for hesap in self.hesaplar:
            if hesap.hesap_numarasi == hesap_numarasi:
                return hesap
        return None

    def hesaba_para_yatir(self, hesap_numarasi, miktar):
        hesap = self.hesap_bul(hesap_numarasi)
        if hesap:
            hesap.para_yatir(miktar)
        else:
            print("Hesap bulunamadı.")

    def hesaptan_para_cek(self, hesap_numarasi, miktar):
        hesap = self.hesap_bul(hesap_numarasi)
        if hesap:
            hesap.para_cek(miktar)
        else:
            print("Hesap bulunamadı.")

    def tum_hesaplari_goster(self):
        for hesap in self.hesaplar:
            hesap.hesap_bilgileri()
            print("-" * 30)


# Banka sistemi örneği
banka = Banka()
banka.hesap_olustur("1234567890", "Ahmet Yılmaz", 500)
banka.hesap_olustur("0987654321", "Ayşe Demir", 1000)

banka.hesaba_para_yatir("1234567890", 200)
banka.hesaptan_para_cek("0987654321", 150)

banka.tum_hesaplari_goster()
