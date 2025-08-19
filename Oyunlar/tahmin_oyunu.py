import random

hedef = random.randint(1, 100)
tahmin_sayisi = 0

print("1 ile 100 arasında bir sayı tahmin edin.")

while True:
    tahmin = int(input("Tahmininiz: "))
    tahmin_sayisi += 1
    
    if tahmin < hedef:
        print("Daha yüksek bir sayı söyleyin.")
    elif tahmin > hedef:
        print("Daha düşük bir sayı söyleyin.")
    else:
        print(f"Tebrikler! {tahmin_sayisi} tahminde bildiniz.")
        break