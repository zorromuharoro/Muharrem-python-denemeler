class AuthError(Exception):
    pass

class EnerjiSensoru:
    def __init__(self, ad, max_akim):
        self.ad = ad
        self.max_akim = max_akim
        self.akim = 0.0
    
    def __enter__(self):
        print(f"{self.ad} izlemeye başladı")
        return self
    
    def __exit__(self, *args):
        print("İzleme durduruldu\n")
    
def akim_risk_hesapla(sensor):
    return sensor.akim > sensor.max_akim * 0.8

users = {"muharrem": "123456", "zorro": "1234"}
try:
    kullanici_adi = input("Kullanıcı adınızı girin: ")
    sifre = input("Şifrenizi girin: ")
    
    if users.get(kullanici_adi) != sifre:
        raise AuthError("Hatalı giriş!")

except AuthError as e:
    print(f"Hata: {e}")
    exit()

sensorler = [
    EnerjiSensoru("Trafo-1", 150),
    EnerjiSensoru("OG Hattı", 250),
    EnerjiSensoru("Jeneratör", 500)
]

kritik_sensorler = list(filter(lambda s: s.max_akim > 100, sensorler))

try:
    with sensorler[1] as hat:
        hat.akim = 230
        print(f"Anlık akım: {hat.akim}A")
        
        print(hat.gerilim)
except AttributeError:
    print("Hatalı sensör parametresi!")

durum_raporu = [f"{s.ad}: {'⛔' if akim_risk_hesapla(s) else '✅'}" for s in sensorler]
print("\nGerçek Zamanlı Durum:", durum_raporu)
