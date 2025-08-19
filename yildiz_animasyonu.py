import curses
import random
from time import sleep

def yildiz_yagmuru(pencere):
    curses.curs_set(0)
    h, w = pencere.getmaxyx()
    
    while True:
        h, w = pencere.getmaxyx()  # Pencere boyutunu sürekli güncelle
        pencere.clear()
        
        # Sınır kontrollü rastgele pozisyon
        try:
            for _ in range(random.randint(1, 5)):
                y = random.randint(0, h-2)  # Son satırdan kaçın
                x = random.randint(0, w-2)  # Son sütundan kaçın
                char = '*' if random.random() > 0.1 else '°'
                pencere.addch(y, x, char, curses.A_BOLD if char == '*' else curses.A_DIM)
        
            pencere.refresh()
            sleep(0.1)
        
        except curses.error:
            pass  # Geçersiz pozisyon hatalarını görmezden gel

if __name__ == "__main__":
    curses.wrapper(yildiz_yagmuru)