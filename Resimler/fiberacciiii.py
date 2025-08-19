import functools
import time
from typing import Iterator

@functools.lru_cache(maxsize=None)

def fibonacci(n: int) -> int:
    if n <0:
        raise ValueError("Girdi negatif olamaz.")
    elif n < 2:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

def fibonacci_dizisi_uret(limit: int) -> Iterator[int]:
    print(f"\n{limit} değerine kadar olan çift Fibonacci sayıları üretiliyor:")
    
    cift_fib_generator = (
        fib_num
        for i in range(limit + 1)
        if (fib_num := fibonacci(i)) % 2 == 0
            and fib_num <= limit
    )
    
    return cift_fib_generator

if __name__ == "__main__":
    ust_limit = 50
    print("İlk hesaplama (önbellek doluyor):")
    start_time = time.perf_counter()
    f30 = fibonacci(30)
    end_time = time.perf_counter()
    print(f"fibonacci(30) = {f30} ({end_time - start_time:.6f} saniye)")
    
    print("\nİkinci hesaplama (önbellekten okunuyor):")
    start_time = time.perf_counter()
    f30_cached = fibonacci(30)
    end_time = time.perf_counter()
    print(f"fibonacci(30) = {f30_cached} ({end_time - start_time:.6f} saniye)")
    
    cift_fib_sayilari = fibonacci_dizisi_uret(ust_limit)
    
    for sayi in cift_fib_sayilari:
        print(f"  -> {sayi}")
    print("\nİşlem tamamlandı.")