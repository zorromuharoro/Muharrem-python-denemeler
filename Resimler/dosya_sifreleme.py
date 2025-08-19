import os
import base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.backends import default_backend

# Anahtar oluşturma fonksiyonu (paroladan)
def anahtar_olustur(parola):
    """
    Verilen paroladan güvenli bir anahtar oluşturur.
    """
    parola = parola.encode()
    salt = os.urandom(16)  # Tuz oluştur
    
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
        backend=default_backend()
    )
    anahtar = base64.urlsafe_b64encode(kdf.derive(parola))
    return salt, anahtar

# Dosya şifreleme fonksiyonu
def dosya_sifreleme(dosya_yolu, anahtar):
    """
    Belirtilen dosyayı verilen anahtarla şifreler.
    
    Args:
        dosya_yolu (str): Şifrelenecek dosyanın yolu.
        anahtar (bytes): Şifreleme için kullanılacak anahtar.
    """
    fernet = Fernet(anahtar)
    
    try:
        with open(dosya_yolu, "rb") as file:
            veri = file.read()
    except FileNotFoundError:
        print(f"❌ Hata: {dosya_yolu} dosyası bulunamadı!")
        return
    except Exception as e:
        print(f"❌ Hata: Dosya okuma sırasında bir hata oluştu: {e}")
        return
    
    sifreli_veri = fernet.encrypt(veri)
    
    try:
        with open(dosya_yolu + ".enc", "wb") as file:
            file.write(sifreli_veri)
    except Exception as e:
        print(f"❌ Hata: Şifreli veri yazılırken bir hata oluştu: {e}")
        return
    
    try:
        os.remove(dosya_yolu)
    except Exception as e:
        print(f"❌ Hata: Orijinal dosya silinirken bir hata oluştu: {e}")
        return
    
    print(f"✅ {dosya_yolu} başarıyla şifrelendi!")    

# Dosya açma fonksiyonu
def dosya_ac(dosya_yolu, anahtar):
    """
    Belirtilen şifreli dosyayı verilen anahtarla açar.
    
    Args:
        dosya_yolu (str): Açılacak şifreli dosyanın yolu (.enc uzantılı).
        anahtar (bytes): Şifre çözme için kullanılacak anahtar.
    """
    fernet = Fernet(anahtar)
    
    try:
        with open(dosya_yolu, "rb") as file:
            sifreli_veri = file.read()
    except FileNotFoundError:
        print(f"❌ Hata: {dosya_yolu} dosyası bulunamadı!")
        return
    except Exception as e:
        print(f"❌ Hata: Şifreli dosya okunurken bir hata oluştu: {e}")
        return
    
    try:
        orjinal_veri = fernet.decrypt(sifreli_veri)
    except Exception as e:
        print(f"❌ Hata: Şifre çözme sırasında bir hata oluştu (Yanlış anahtar olabilir): {e}")
        return
    
    yeni_dosya_adi = dosya_yolu.replace(".enc", "")
    
    try:
        with open(yeni_dosya_adi, "wb") as file:
            file.write(orjinal_veri)
    except Exception as e:
        print(f"❌ Hata: Orijinal veri yazılırken bir hata oluştu: {e}")
        return
    
    try:
        os.remove(dosya_yolu)
    except Exception as e:
        print(f"❌ Hata: Şifreli dosya silinirken bir hata oluştu: {e}")
        return
    
    print(f"🔓 {dosya_yolu} başarıyla açıldı!")

def main():
    """
    Dosya Şifreleme/Açma aracının ana fonksiyonu.
    Kullanıcıdan seçim alarak şifreleme veya açma işlemlerini gerçekleştirir.
    """
    print("🔐 Dosya Şifreleme/Açma Aracı")
    print("1. Dosya Şifrele")
    print("2. Dosya Aç")
    print("3. Çıkış")
    
    secim = input("Seçiminiz (1/2/3): ")
    if secim == "1":
        dosya = input("Şifrelenecek dosya yolunu girin: ")
        parola = input("Şifreleme için bir parola girin: ")
        salt, anahtar = anahtar_olustur(parola)
        dosya_sifreleme(dosya, anahtar)
        
        # Anahtar ve tuzu dosyaya kaydet
        anahtar_dosyasi = "anahtar.key"
        with open(anahtar_dosyasi, "wb") as f:
            f.write(salt)
            f.write(anahtar)
        print(f"🔑 Anahtarınız ve tuz {anahtar_dosyasi} dosyasına kaydedildi. Lütfen bu dosyayı güvenli bir yerde saklayın!")
        
    elif secim == "2":
        dosya = input("Açılacak dosya yolunu girin (.enc uzantılı): ")
        anahtar_dosyasi = "anahtar.key"
        try:
            with open(anahtar_dosyasi, "rb") as f:
                salt = f.read(16)
                anahtar = f.read()
        except FileNotFoundError:
            print("❌ Hata: Anahtar dosyası bulunamadı! Şifreleme yaparken oluşturulan anahtar.key dosyasını aynı dizine kopyalayın ve tekrar deneyin.")
            return
        
        dosya_ac(dosya, anahtar)
    elif secim == "3":
        print("👋 Güle güle!")
        return
    else:
        print("❌ Geçersiz seçim! Lütfen 1, 2 veya 3 girin.")

if __name__ == "__main__":
    main()
