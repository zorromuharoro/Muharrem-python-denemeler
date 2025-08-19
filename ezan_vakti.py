import time
from datetime import datetime, timedelta

class Cami:
    def __init__(self, isim):
        self.isim = isim
        self.vakit_listesi = []

    def vakit_ekle(self, vakit, saat):
        self.vakit_listesi.append((vakit, saat))

    def ezanlari_oku(self):
        for vakit, saat in self.vakit_listesi:
            print(f"{vakit} ezanı {saat}'de okunacak.")

def vakit_kontrol(cami):
    while True:
        simdi = datetime.now()
        for vakit, saat in cami.vakit_listesi:
            ezan_vakti = datetime.strptime(saat, "%H:%M").replace(year=simdi.year, month=simdi.month, day=simdi.day)
            if simdi >= ezan_vakti and simdi < ezan_vakti + timedelta(minutes=1):
                print(f"{cami.isim} camisinde {vakit} ezanı okunuyor!")
        time.sleep(60)

# Lambda fonksiyonu ile vakit formatını düzenleme
vakit_formatla = lambda s: s.zfill(5)

# Ana program
if __name__ == "__main__":
    yeni_cami = Cami("Merkez")
    
    vakitler = [
        ("Sabah", "05:30"),
        ("Öğle", "13:00"),
        ("İkindi", "16:30"),
        ("Akşam", "19:45"),
        ("Yatsı", "21:15")
    ]

    for vakit, saat in vakitler:
        yeni_cami.vakit_ekle(vakit, vakit_formatla(saat))

    yeni_cami.ezanlari_oku()
    vakit_kontrol(yeni_cami)