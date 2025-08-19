import random

def kelime_karistir(kelime):
    harfler = list(kelime)
    random.shuffle(harfler)
    return "".join(harfler)

def kelime_oyunu():
    while True:
        kelime = input("Bir kelime girin: ")
        if kelime.isalpha():
            karisik_kelime = kelime_karistir(kelime)
            print(f"Karışık kelime: {karisik_kelime}")
            cevap = input("Kelimeyi çözün: ")
            if cevap.lower() == kelime.lower():
                print("Tebrikler, doğru bildiniz!")
                break
            else:
                print("Yanlış, tekrar deneyin.")
        else:
            print("Lütfen sadece harflerden oluşan bir kelime girin.")

if __name__ == "__main__":
    kelime_oyunu()