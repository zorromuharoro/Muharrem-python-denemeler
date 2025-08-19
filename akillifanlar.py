import random, time

read_temp= lambda: random.uniform(20.0, 35.0)
fan_op = lambda pin, is_on: print(f"[FAN (Pin {pin}) -> {'DÖNÜYOR' if is_on else 'DURDU'}]")

class RunFor:
    def __init__(self, pin, duraction_s):
        self.pin, self.duraction = pin, duraction_s
    def __enter__(self): fan_op(self.pin, True); return self
    def __exit__(self, t,v,b): fan_op(self.pin, False)

def log_result(func):
    def wrapper(*args):
        result = func(*args)
        print(f">>> {func.__name__} çalıştı, sonuç: {result}")
        return result
    return wrapper

@log_result
def check_temp_and_act(temp, threshold=28.0, fan_pin=25):
    is_hot = temp > threshold
    if is_hot:
        print(f"  Sıcaklık ({temp:.1f}°C) yüksek! Fan çalıştırılıyor.")   
        with RunFor(fan_pin, 1):
            time.sleep(1)
    return "Soğutma Aktif" if is_hot else "Normal"

if __name__ == "__main__":
    print("--- Mini Fan Kontrol Simülasyonu ---")      
    temperatures = map(lambda _: read_temp(), range(3))
    for temp in temperatures:
        check_temp_and_act(temp)
    print("--- Simülasyon Bitti ---")       