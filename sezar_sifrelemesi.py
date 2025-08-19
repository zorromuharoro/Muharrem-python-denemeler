def sezar_sifreleme(metin, anahtar):
    sifreli_metin = ""
    for harf in metin:
        if harf.isalpha():
            ascii_offset = 65 if harf.isupper() else 97
            sifreli_ascii = (ord(harf) - ascii_offset + anahtar) % 26 + ascii_offset
            sifreli_metin += chr(sifreli_ascii)
        
        else:
            sifreli_metin += harf
    return sifreli_metin

def sezar_coz(sifreli_metin, anahtar):
    return sezar_sifreleme(sifreli_metin, -anahtar)

# Kullanıcı Örneği

metin = input("şifrelenecek metni girin: ")
anahtar = int(input("Anahtar (kaydırma miktarı) girin: "))

sifreli = sezar_sifreleme(metin, anahtar)

print("Şifrelenmiş metin: ", sifreli)

cozulmus = sezar_coz(sifreli, anahtar)
print("Çözülmüş metin: ", cozulmus) 