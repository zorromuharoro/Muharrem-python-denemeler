import requests
from urllib.parse import urlparse

def link_kisalt(url):
    """TinyURL API ile link kısaltma"""
    return requests.get(f"https://tinyurl.com/api-create.php?url={url}").text

def link_gecerli_mi(url):
    """Link geçerli mi kontrolü"""
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except:
        return False

def sonuc_goster(orijinal, kisa):
    """Sonucu renkli göster"""
    print(f"\n🔗 Orijinal: {orijinal}\n🆒 Kısa Link: {kisa}")

def main():
    """Ana fonksiyon"""
    url = input("Link girin: ")
    if link_gecerli_mi(url):
        kisa_link = link_kisalt(url)
        sonuc_goster(url, kisa_link)
    else:
        print("❌ Geçersiz URL!")

if __name__ == "__main__":
    main()