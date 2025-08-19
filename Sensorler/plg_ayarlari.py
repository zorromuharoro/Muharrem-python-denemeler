# Kullanıcıdan girdileri al
kalibrasyon_bar = float(input("Kalibrasyon basıncını (bar) girin: "))
kalibrasyon_sicaklik = float(input("Kalibrasyon sıcaklığını (°C) girin: "))
duzeltme_bar = float(input("Düzeltme basıncını (bar) girin: "))
duzeltme_sicaklik = float(input("Düzeltme sıcaklığını (°C) girin: "))

# Sabitler ve dönüşümler
kalibrasyon_sicaklik_kelvin = kalibrasyon_sicaklik + 273.15
duzeltme_sicaklik_kelvin = duzeltme_sicaklik + 273.15

# Gaz düzeltmesi (basınç ve sıcaklık oranına göre)
gaz_duzeltmesi_yuzde = (((duzeltme_bar / duzeltme_sicaklik_kelvin) / (kalibrasyon_bar / kalibrasyon_sicaklik_kelvin)) - 1) * 100


# Sonuçları yazdır
print(f"\nGaz düzeltmesi: %{gaz_duzeltmesi_yuzde:.2f}")

# Yuvarlatılmış gaz düzeltmesi
yuvarlatilmis_gaz_duzeltmesi_yuzde = round(gaz_duzeltmesi_yuzde, 1)
print(f"Yuvarlatılmış gaz düzeltmesi: %{yuvarlatilmis_gaz_duzeltmesi_yuzde:.1f}")