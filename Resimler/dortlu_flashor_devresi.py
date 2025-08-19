import time
import sys

def durum_olustur():
    """Başlangıç LED durumlarını oluştur"""
    return [False, False, False, False]

def led_goster(ledler):
    """LED durumlarını ekrana yazdır"""
    symbols = ["[X]" if led else "[]" for led in ledler]
    print("\r" + " ".join(symbols), end="")
    sys.stdout.flush()

def sonraki_adim(ledler, index):
    """Flaşör için sonraki adımı hesapla"""
    ledler[index] = False
    yeni_index = (index + 1) % 4
    ledler[yeni_index] = True
    return yeni_index

def flasor_calistir():
    """Ana flaşör döngüsünü başlat"""
    ledler = durum_olustur()
    ledler[0] = True
    index = 0
    
    try:
        while True:
            led_goster(ledler)
            index = sonraki_adim(ledler, index)
            time.sleep(0.5)
    except KeyboardInterrupt:
        print("\nFlaşör durduruldu!")

if __name__ == "__main__":
    flasor_calistir()