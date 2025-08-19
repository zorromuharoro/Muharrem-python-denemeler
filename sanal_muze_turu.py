import sys
from rich import print
from faker import Faker
from contextlib import contextmanager

fake = Faker()

class MüzeHatasi(Exception):
    pass

@contextmanager
def sanal_tur(kullanıcı: str):
    try:
        print(f"[bold green]🏛️ {kullanıcı}, müzeye hoş geldin![/]")
        yield
    except Exception as e:
        print(f"[red]🚨 Hata: {e}[/]")
    finally:
        print("[yellow]🔚 Tur sona erdi[/]")

def eser_üret(adet: int) -> list[dict]:
    return [{
        "ad": fake.color_name() + " " + fake.bs(),
        "yıl": fake.year(),
        "açıklama": fake.sentence()
    } for _ in range(adet)]

def main():
    with sanal_tur(input("Adınız: ")):
        print("[cyan]\n🌟 Sanat Eserleri:[/]")
        [print(f"- {e['ad']} ({e['yıl']})") for e in eser_üret(3)]
        
        if "Van Gogh" not in sys.argv:
            raise MüzeHatasi("Sanatçı bulunamadı!")

if __name__ == "__main__":
    main()