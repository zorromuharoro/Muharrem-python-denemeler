kare_ciftler = [x**2 for x in range(6) if x % 2 == 0]

sayilar = [1, 2, 3, 4]
artisli_liste = list(map(lambda x: x + 10, sayilar))

def basit_deco(func):
    def wrapper(*args, **kwargs):
        print(f">>> {func.__name__} çalışıyor...")
        return func(*args, **kwargs)
    return wrapper

@basit_deco
def hello(isim): return  f"Merhaba, {isim}!"

def sayi_uretici(limit=3):
    for i in range(limit): yield i * 5
    

class BasitYonetici:
    def __enter__(self): print("[CM] Kaynak açıldı."); return "Veri"
    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"[CM] Kaynak kapandı.{' Hata oluştu!' if exc_type else ''}")
        

if __name__ == "__main__":
    print(f"Kare Çiftler: {kare_ciftler}")
    print(f"Artışlı Liste: {artisli_liste}")
    
    print(hello("Python"))

    print("Generator'den değerler:", end=" ")
    
    for val in sayi_uretici(4): print(val, end=" ")
    with BasitYonetici() as veri:
        print(f"   Context içinde: {veri} kullanılıyor...")
    
    print("Context Manager sonrası.")
    
    

