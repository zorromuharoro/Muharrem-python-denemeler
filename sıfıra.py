def hesapla(a, b, islem):
    islemler = {
        "+": lambda x, y: x + y,
        "-": lambda x, y: x - y,
        "*": lambda x, y: x * y,
        '/': lambda x, y: x / y if y != 0 else "Sıfıra bölme hatası!"
    }
    return islemler.get(islem, lambda x, y: "Geçersiz işlem")(a,b)

while True:
    try:
        
        sayi1 = float(input("İlk sayı: "))
        sayi2 = float(input("İkinci sayı: "))
        islem = input("İşlem (+, -, *, /): ")
        
        sonuc = hesapla(sayi1, sayi2, islem)
        print(f"Sonuç: {sonuc}")
        
        if input("Devam etmek istiyor musunuz? (e/h): ").lower() != 'e':
                break
    except ValueError:
        print("Lütfen geçerli bir sayı girin.")
    