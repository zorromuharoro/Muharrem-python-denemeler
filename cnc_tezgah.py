import time

class CNCKontrolcu:
    def __init__(self):
        self.x_konum = 0
        self.y_konum = 0
        self.calisiyor = False

    def hareket_et(self, x, y):
        print(f"Hareket: X ekseninde {x} birim, Y ekseninde {y} birim")
        self.x_konum += x
        self.y_konum += y
        print(f"Yeni konum: X={self.x_konum}, Y={self.y_konum}")

    def sifir_noktasi(self):
        print("Sıfır noktasına dönülüyor...")
        self.x_konum = 0
        self.y_konum = 0
        print("Sıfır noktasına ulaşıldı.")

    def baslat(self):
        self.calisiyor = True
        print("CNC makinesi başlatıldı.")

    def durdur(self):
        self.calisiyor = False
        print("CNC makinesi durduruldu.")

def ana_program():
    kontrolcu = CNCKontrolcu()
    kontrolcu.baslat()

    # Örnek hareketler
    kontrolcu.hareket_et(10, 5)
    time.sleep(1)  # Hareketin simülasyonu için bekleme
    kontrolcu.hareket_et(-3, 2)
    time.sleep(1)
    kontrolcu.sifir_noktasi()

    kontrolcu.durdur()

if __name__ == "__main__":
    ana_program()