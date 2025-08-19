urunler = [
    {"isim": "Laptop", "fiyat": 1500, "kategori": "Elektronik"},
    {"isim": "Klavye", "fiyat": 75, "kategori": "Elektronik"},
    {"isim": "Kitap", "fiyat": 20, "kategori": "Kitap"},
    {"isim": "Mouse", "fiyat": 25, "kategori": "Elektronik"},
    {"isim": "Defter", "fiyat": 5, "kategori": "Kırtasiye"},
]

print("Başlangıç Ürünleri:", urunler)

pahali_elektronikler_isimleri = [
    urun["isim"].upper()
    for urun in urunler
    if urun["kategori"] == "Elektronik" and urun["fiyat"] > 50
]

print("\n--- List Comprehension Sonucu ---")
print("Fiyatı 50 üzeri elektronik ürünler (Büyük Harf):", pahali_elektronikler_isimleri)

kitap_kirtasiye_iterator = filter(
    lambda u: u["kategori"] in ["Kitap", "Kırtasiye"],
    urunler
)

kitap_kirtasiye_listesi  = list(kitap_kirtasiye_iterator)
print("\n--- filter ve lambda Sonucu ---")
print("Kitap veya Kırtasiye ürünleri:", kitap_kirtasiye_listesi)

zamli_fiyatlar_iterator = map(
    lambda urun: urun["fiyat"] * 1.10,
    urunler
)

zamli_fiyatlar_listesi = list(zamli_fiyatlar_iterator)
print("\n--- map ve lambda Sonucu ---")
print("Ürünlerin %10 zamlı fiyatları:", zamli_fiyatlar_listesi)

def indirim_uygulayici_olustur(indirim_orani):
    if not 0 <= indirim_orani <= 1:
        raise ValueError("İndirim oranı 0 ile 1 arasında olmalıdır.")
    
    def indirim_yap(fiyat):
        return fiyat * (1 - indirim_orani)
    return indirim_yap

yuzde10_indirim = indirim_uygulayici_olustur(0.10) 
yuzde25_indirim = indirim_uygulayici_olustur(0.25)

ornek_fiyat = 100
print("\n--- Closure Örneği Sonucu ---")
print(f"{ornek_fiyat} TL ürüne %10 indirim: {yuzde10_indirim(ornek_fiyat)} TL") 
print(f"{ornek_fiyat} TL ürüne %25 indirim: {yuzde25_indirim(ornek_fiyat)} TL")

    


