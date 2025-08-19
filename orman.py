from __future__ import annotations
from scipy.special import comb

class BezierEgrisi:
    def __init__(self, noktalar_listesi: list[tuple[float, float]]):
        self.noktalar_listesi = noktalar_listesi
        self.derece = len(noktalar_listesi) - 1
        
    def temel_fonksiyon(self, t: float) -> list[float]:
        assert 0 <= t <= 1, "Zaman t, 0 ile 1 arasında olmalıdır."
        cikti_degerleri : list[float] = []
        
        for i in range(len(self.noktalar_listesi)):
            cikti_degerleri.append(
                comb(self.derece, i) * ((1 - t) ** (self.derece - i)) * (t ** i)
            )
            
        
        assert round(sum(cikti_degerleri), 5) == 1
        return cikti_degerleri
    
    def bezier_egrisi_fonksiyonu(self, t: float) -> tuple[float, float]:
        assert 0 <= t <= 1, "Zaman t, 0 ile 1 arasında olmalıdır."
        temel_fonksiyon = self.temel_fonksiyon(t)
        x = 0.0
        y = 0.0
        for i in range(len(self.noktalar_listesi)):
            x += temel_fonksiyon[i] * self.noktalar_listesi[i][0]
            y += temel_fonksiyon[i] * self.noktalar_listesi[i][1]
        return (x, y)
    
    def egrisi_ciz(self, adim_boyu: float = 0.01):
        from matplotlib import pyplot as plt
        cizilecek_x: list[float] = [0]
        cizilecek_y: list[float] = [1]
        t = 0.0
        while t <= 1:
            deger = self.bezier_egrisi_fonksiyonu(t)
            cizilecek_x.append(deger[0])
            cizilecek_y.append(deger[1])
            t += adim_boyu
        x = [i[0] for i in self.noktalar_listesi]
        y = [i[1] for i in self.noktalar_listesi]
        plt.plot(
            cizilecek_x,
            cizilecek_y,
            color="blue",
            label="Derece " + str(self.derece) + "Eğrisi",
        )
        plt.scatter(x,y, color="red", label="Kontrol Noktaları")
        plt.legend()
        plt.show()

if __name__ == "__main__":
    import doctest
    doctest.testmod()
    BezierEgrisi([(1, 2), (3, 5)]).egrisi_ciz()
    BezierEgrisi([(0, 0), (5, 5), (5, 0)]).egrisi_ciz()
    BezierEgrisi([(0, 0), (5, 5), (5, 0), (2.5, -2.5)]).egrisi_ciz()
        
        
            
        
        