import qrcode
import argparse
from colorama import Fore, init

init(autoreset=True)

def qr_olustur(url, cikti="qrcode.png"):
    # Dosya uzantısı kontrolü ve ekleme
    if not cikti.lower().endswith('.png'):
        cikti += '.png'
        
    try:
        qr = qrcode.make(url)
        qr.save(cikti)
        print(f"{Fore.GREEN} ✅ QR kodu oluşturuldu: {Fore.CYAN}{cikti}")
    except Exception as e:
        print(f"{Fore.RED}❌ Hata: {str(e)}")

if __name__ == "__main__":
    # Argüman parser ve input seçeneği
    parser = argparse.ArgumentParser(description=f"{Fore.YELLOW}QR Kod Oluşturucu")
    parser.add_argument("url", nargs='?', help="QR koda dönüştürülecek URL")
    parser.add_argument("-o", "--cikti", help="Çıktı dosya adı", default="qrcode.png")
    args = parser.parse_args()

    # Eğer URL argüman olarak verilmediyse input ile iste
    if args.url is None:
        url = input(f"{Fore.CYAN}QR koda dönüştürülecek URL'yi girin: ")
        cikti = input(f"{Fore.CYAN}Çıktı dosya adını girin (varsayılan: qrcode.png): ") or "qrcode.png"
        qr_olustur(url, cikti)
    else:
        qr_olustur(args.url, args.cikti)