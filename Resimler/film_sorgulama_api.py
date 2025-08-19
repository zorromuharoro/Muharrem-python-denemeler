import requests
import os
from datetime import datetime
from colorama import init, Fore, Style

# Colorama'yı başlat
init()

def ceviri_yap(metin, kaynak_dil="en", hedef_dil="tr"):
    """MyMemory API kullanarak metin çevirisi yapar"""
    try:
        # Boş metin kontrolü
        if metin == "N/A" or not metin:
            return "Bilgi yok"
            
        url = f"https://api.mymemory.translated.net/get?q={metin}&langpair={kaynak_dil}|{hedef_dil}"
        response = requests.get(url)
        veri = response.json()
        
        if veri["responseStatus"] == 200:
            return veri["responseData"]["translatedText"]
        else:
            return metin  # Çeviri başarısız olursa orijinal metni döndür
    except Exception as e:
        print(f"Çeviri hatası: {str(e)}")
        return metin  # Hata durumunda orijinal metni döndür

def film_kaydet(film_bilgisi, dosya_adi="film_gecmisi.txt"):
    """Film bilgilerini bir dosyaya kaydeder"""
    try:
        with open(dosya_adi, "a", encoding="utf-8") as dosya:
            dosya.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {film_bilgisi}\n")
            dosya.write("-" * 50 + "\n")
        return True
    except Exception as e:
        print(f"Kayıt hatası: {str(e)}")
        return False

def film_ara(film_adi):
    try:
        api_key = "8eeb275c"
        url = f"http://www.omdbapi.com/?t={film_adi}&apikey={api_key}"
        
        print(f"{Fore.CYAN}Film aranıyor: {film_adi}{Style.RESET_ALL}")
        response = requests.get(url)
        veri = response.json()
        
        if veri.get('Response') == 'True':
            # Film bilgilerini çevir
            plot = veri.get('Plot', 'N/A')
            genre = veri.get('Genre', 'N/A')
            actors = veri.get('Actors', 'N/A')
            awards = veri.get('Awards', 'N/A')
            country = veri.get('Country', 'N/A')
            
            plot_tr = ceviri_yap(plot)
            genre_tr = ceviri_yap(genre)
            actors_tr = ceviri_yap(actors)
            awards_tr = ceviri_yap(awards)
            country_tr = ceviri_yap(country)
            
            # Bilgileri ekrana yazdır
            print(f"\n{Fore.YELLOW}🎬 {veri['Title']} ({veri.get('Year', 'N/A')}){Style.RESET_ALL}")
            print(f"{Fore.GREEN}⭐ IMDB: {veri.get('imdbRating', 'N/A')}{Style.RESET_ALL}")
            print(f"📖 Konu: {plot_tr}")
            print(f"🎭 Tür: {genre_tr}")
            print(f"👥 Oyuncular: {actors_tr}")
            print(f"🏆 Ödüller: {awards_tr}")
            print(f"🌍 Ülke: {country_tr}")
            print(f"🎥 Yönetmen: {veri.get('Director', 'N/A')}")
            
            # Film bilgilerini bir metin olarak oluştur
            film_bilgisi = f"{veri['Title']} ({veri.get('Year', 'N/A')}) - IMDB: {veri.get('imdbRating', 'N/A')}\n"
            film_bilgisi += f"Konu: {plot_tr}\n"
            film_bilgisi += f"Tür: {genre_tr}\n"
            film_bilgisi += f"Oyuncular: {actors_tr}\n"
            film_bilgisi += f"Yönetmen: {veri.get('Director', 'N/A')}"
            
            # Filmi kaydetmek isteyip istemediğini sor
            kaydet = input(f"\n{Fore.MAGENTA}Bu film bilgilerini kaydetmek ister misiniz? (E/H): {Style.RESET_ALL}").strip().lower()
            if kaydet == 'e':
                if film_kaydet(film_bilgisi):
                    print(f"{Fore.GREEN}Film bilgileri başarıyla kaydedildi.{Style.RESET_ALL}")
                else:
                    print(f"{Fore.RED}Film bilgilerini kaydetme sırasında bir hata oluştu.{Style.RESET_ALL}")
            
            # IMDb sayfasını açmak isteyip istemediğini sor
            imdb_id = veri.get('imdbID')
            if imdb_id:
                imdb_ac = input(f"{Fore.MAGENTA}IMDb sayfasını açmak ister misiniz? (E/H): {Style.RESET_ALL}").strip().lower()
                if imdb_ac == 'e':
                    imdb_url = f"https://www.imdb.com/title/{imdb_id}/"
                    print(f"{Fore.CYAN}IMDb URL: {imdb_url}{Style.RESET_ALL}")
                    try:
                        import webbrowser
                        webbrowser.open(imdb_url)
                        print(f"{Fore.GREEN}IMDb sayfası tarayıcınızda açılıyor...{Style.RESET_ALL}")
                    except Exception as e:
                        print(f"{Fore.RED}Tarayıcı açılırken hata oluştu: {str(e)}{Style.RESET_ALL}")
        else:
            print(f"{Fore.RED}❌ Film bulunamadı.{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Hata oluştu: {str(e)}{Style.RESET_ALL}")

def film_gecmisi_goster():
    """Daha önce aranan filmlerin geçmişini gösterir"""
    try:
        if os.path.exists("film_gecmisi.txt"):
            with open("film_gecmisi.txt", "r", encoding="utf-8") as dosya:
                icerik = dosya.read()
                if icerik:
                    print(f"\n{Fore.CYAN}--- FİLM GEÇMİŞİ ---{Style.RESET_ALL}")
                    print(icerik)
                else:
                    print(f"{Fore.YELLOW}Henüz kaydedilmiş film geçmişi bulunmuyor.{Style.RESET_ALL}")
        else:
            print(f"{Fore.YELLOW}Henüz kaydedilmiş film geçmişi bulunmuyor.{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}Geçmiş gösterilirken hata oluştu: {str(e)}{Style.RESET_ALL}")

def main():
    print(f"\n{Fore.CYAN}===== FİLM SORGULAMA UYGULAMASI ====={Style.RESET_ALL}")
    
    while True:
        print(f"\n{Fore.YELLOW}1. Film Ara{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}2. Geçmiş Aramaları Göster{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}3. Çıkış{Style.RESET_ALL}")
        
        secim = input(f"\n{Fore.GREEN}Seçiminiz (1-3): {Style.RESET_ALL}")
        
        if secim == "1":
            film_adi = input(f"{Fore.GREEN}Film adı giriniz: {Style.RESET_ALL}")
            film_ara(film_adi)
        elif secim == "2":
            film_gecmisi_goster()
        elif secim == "3":
            print(f"{Fore.CYAN}Programdan çıkılıyor...{Style.RESET_ALL}")
            break
        else:
            print(f"{Fore.RED}Geçersiz seçim! Lütfen 1-3 arasında bir sayı giriniz.{Style.RESET_ALL}")

if __name__ == "__main__":
    main()