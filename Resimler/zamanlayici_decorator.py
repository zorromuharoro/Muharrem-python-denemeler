def zamanlayici_decorator(func):
    import time
    def sarmalayici_fonksiyon(*args, **kwargs):
        baslangic = time.perf_counter()
        sonuc = func(*args, **kwargs)
        bitis = time.perf_counter()
        print(f"{func.__name__!r} fonksiyonu {bitis - baslangic:.4f} saniyede çalıştı.")
        return sonuc
    return sarmalayici_fonksiyon

@zamanlayici_decorator
def buyuk_liste_olustur(n):
    return [i * i for i in range(n)]

sayilar = (x for x in range(1, 1_000_001) if x % 1000 == 0)

kelimeler = ["python", "java", "c++", "rust", "go"]
kisa_kelimeler = list(filter(lambda k: len(k) < 5, kelimeler))

if __name__ == "__main__":
    print("--- Decorator ve List Comprehension Testi ---")
    liste_sonucu = buyuk_liste_olustur(10**6)
    
    print("\n--- Generator Expression Testi ---")
    print("Generator'dan ilk 3 değer:")
    
    for _ in range(3):
        print(next(sayilar))
        
    print("\n--- Lambda ve Filter Testi ---")
    print("Kısa kelimeler:", kisa_kelimeler)

cumle = "bu bir test cümlesidir ve bu bir testtir"
benzersiz_kelimeler = {kelime.strip(",.") for kelime in cumle.split()}
print("\nCümledeki benzersiz kelimeler:", sorted(list(benzersiz_kelimeler)))

        