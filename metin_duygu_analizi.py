from textblob import TextBlob
from colorama import Fore, init

init(autoreset=True)  # Renkleri sıfırla

def duygu_analizi(metin):
    analiz = TextBlob(metin)
    if analiz.sentiment.polarity > 0.2:
        return Fore.GREEN + "😊 Olumlu"
    elif analiz.sentiment.polarity < -0.2:
        return Fore.RED + "😠 Olumsuz"
    else:
        return Fore.YELLOW + "😐 Tarafsız"

try:
    while True:
        print(Fore.CYAN + "\n--- Duygu Analiz Aracı ---")
        girdi = input(Fore.WHITE + "Bir metin yazın (Çıkmak için 'q'): ")
        
        if girdi.lower() == 'q':
            print(Fore.MAGENTA + "Çıkılıyor...")
            break
            
        sonuc = duygu_analizi(girdi)
        print(f"{sonuc} | Güven: {TextBlob(girdi).sentiment.polarity:.2f}")

except KeyboardInterrupt:
    print(Fore.MAGENTA + "\nİşlem iptal edildi")
except Exception as e:
    print(Fore.RED + f"Hata: {str(e)}")