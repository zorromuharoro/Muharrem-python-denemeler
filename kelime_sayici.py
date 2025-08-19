def kelime_say(dosya_adi):
    kelime_sayisi = {}
    
    with open(dosya_adi, "r") as dosya:
        for satir in dosya:
            kelimeler = satir.strip().lower().split()
            for kelime in kelimeler:
                if kelime in kelime_sayisi:
                    kelime_sayisi[kelime] += 1
                
                else:
                    kelime_sayisi[kelime] = 1
    
    return kelime_sayisi

def en_cok_kullanilan(kelime_sayisi, n=5):
    return sorted(kelime_sayisi.items(), key = lambda x: x[1], reverse=True)[:n]

dosya_adi = 'metin.txt' 
sonuc = kelime_say(dosya_adi)
print("En çok kullanılan 5 kelime: ")
for kelime, sayi in en_cok_kullanilan(sonuc):
    print(f"{kelime}: {sayi}")