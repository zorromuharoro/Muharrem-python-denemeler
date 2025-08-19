import random

gpio_write = lambda pin, state: print(f"[PIN {pin} -> {"AÇIK" if state else "KAPALI"}]")
read_light = lambda: random.randint(0,100)

class LightOn:
    def __init__(self, pin): self.pin = pin
    def __enter__(self): gpio_write(self.pin, True)
    def __exit__(self, t, v, b): gpio_write(self.pin, False)
    
def log_action(func):
    def wrapper(*args): print(f"\n--- Eylem: {func.__name__} ---"); return func(*args)
    return wrapper

@log_action
def manage_light(light_level, threshold=40, light_pin=22):
    print(f"  Işık Seviyesi: {light_level} (Eşik: {threshold})")
    
    if light_level < threshold:
        print("  -> Karanlık tespit edildi. Işık yakılıyor.")
        with LightOn(light_pin):
            pass
    else:
        print("  -> Yeterince aydınlık.")
        
if __name__=="__main__":
    print("--- Mini Akıllı Işık Simülasyonu ---")
    
    for level in [read_light() for _ in range(3)]:
        manage_light(level)
    print("\n--- Simülasyon Bitti ---")
        