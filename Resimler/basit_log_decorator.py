karesi_ciftler = [x**2 for x in range(5) if x % 2 ==0]

sayilar = [1, 2, 3]
iki_kati = list(map(lambda x: x* 2, sayilar))

def basit_log_decorator(func):
    def wrapper(*args, **kwargs):
        print(f"{func.__name__} çalışıyor...")
        return func(*args, **kwargs)
    return wrapper

@basit_log_decorator
def topla(a, b):
    return a + b

def basit_sayac(limit):
    n = 0
    while n < limit:
        yield n
        n +=1

class DosyaIsleyici:
    def __init__(self, dosya_adi, mod):
        self.dosya_adi, self.mod = dosya_adi, mod
    def __enter__(self):
        self.dosya = open(self.dosya_adi, self.mod)
        return self.dosya
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.dosya: self.dosya.close()

if __name__ == "__main__":
    print("List comprehension:", karesi_ciftler)
    print("Lambda & map:", iki_kati)
    
    print("Decorator ile toplama:", topla(5, 3)) 
    
    print("Generator ile sayılar:", end=" ")
    for sayi in basit_sayac(3):
        print(sayi, end=" ")
    print()
    
    with DosyaIsleyici("gecici.txt", "w") as file:
        file.write("Selamün Aleyküm!")
    
    with DosyaIsleyici("gecici.txt", "r") as f:
        print(f"Dosyadan okunan: {f.read()}")
    import os
    if os.path.exists("gecici.txt"): os.remove("gecici.txt")
    