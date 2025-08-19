def kelime_zinciri():
    kelimeler = set()
    son_harf = ''

    while True:
        kelime = input("Bir kelime girin (çıkmak için 'q'): ").lower()
        if kelime == 'q':
            break
        if son_harf and kelime[0] != son_harf:
            print(f"Hata! Kelime '{son_harf}' harfi ile başlamalı.")
            continue
        if kelime in kelimeler:
            print("Bu kelime daha önce kullanıldı!")
            continue
        kelimeler.add(kelime)
        son_harf = kelime[-1]
        print(f"Kabul edildi. Sıradaki kelime '{son_harf}' ile başlamalı.")

kelime_zinciri()