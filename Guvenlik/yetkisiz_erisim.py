class YetkisizErisim(Exception):
    pass

class IoTDevice:
    def __init__(self, cihaz_id, firmware, guc_cekimi):
        self.cihaz_id = cihaz_id
        self.firmware = firmware
        self.guc_cekimi = guc_cekimi
        self.online = False
        
    def __str__(self):
        return f"{self.cihaz_id} | v{self.firmware} | {'🟢' if self.online else '🔴'}"
    
def cihaz_scan():
    return [
        IoTDevice("Akıllı Termostat", 2.3, 45),
        IoTDevice("Haraket Sensörü", 1.1, 12),
        IoTDevice("Kamera", 3.2, 90),
        IoTDevice("Akıllı Priz", 1.0, 220)
    ]
try:
    kullanicilar = {"admin": "1234mahoni", "user": "arafat_dagi"}
    kullanici = input("Kullanıcı adı: ")
    sifre = input("Şifre: ")
    
    if not kullanicilar.get(kullanici) == sifre:
        raise YetkisizErisim("Kullanıcı adı veya şifre hatalı!")
except YetkisizErisim as ye:
    print("Güvenlik uyarısı:", ye)
    exit()

cihazlar = cihaz_scan()
riksli_cihazlar = list(filter(lambda x: x.guc_cekimi > 50, cihazlar))

class FirmwareGuncelle:
    def __init__(self, cihaz):
        self.cihaz = cihaz
    
    def __enter__(self):
        print(f"{self.cihaz.cihaz_id} güncelleniyor...")
        return self
    
    def __exit__(self, exc_type, *args):
        if exc_type: print("Güncelleme başarısız oldu! 🔴")
        else: print("Güncelleme başarılı! 🟢")

try:
    with FirmwareGuncelle(cihazlar[0]) as fw:
        if not isinstance(cihazlar[0].firmware, float):
            raise ValueError("Geçersiz firmware sürümü!")
        
        cihazlar[0].online = True
except ValueError as ve:
    print("Sistem hatası:", ve)

print("\nAğdaki Cihazlar:")
[print(c) for c in cihazlar]
print("\nRiskli Cihazlar:", [c.cihaz_id for c in riksli_cihazlar])
        
