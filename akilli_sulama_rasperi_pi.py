import time
import random

class MockGPIO:
    OUT, HIGH, LOW, BCM = 0, 1, 0, "BCM"
    _pins = {}
    @staticmethod
    def setmode(m): pass
    @staticmethod
    def setup(p, _): MockGPIO._pins[p] = MockGPIO.LOW
    @staticmethod
    def output(p, s): MockGPIO._pins[p] = s; print(f"[GPIO Pin{p}:{'AÇIK' if s else 'KAPALI'}]")
    @staticmethod
    def cleanup(p=None): pass
GPIO = MockGPIO

class MockSoilSensor:
    def get_moisture(self): return random.randint(20,80)

def log_this(func):
    def wrapper(*args, **kwargs):
        print(f"> Çalışan: {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

class PinControl:
    def __init__(self, pin, active_state= GPIO.HIGH):
        self.pin, self.active_state = pin, active_state
    def __enter__(self):
        GPIO.setup(self.pin, GPIO.OUT)
        GPIO.output(self.pin, GPIO.OUT)
        return self.pin
    def __exit__(self, _, __, ___):
        GPIO.output(self.pin, GPIO.LOW)

@log_this
def check_soil(sensor):
    moisture = sensor.get_moisture()
    print(f"  Nem okundu: {moisture}%")
    return moisture

if __name__ == "__main__":
    NEM_ESIK, SULAMA_SURE, VANA_PINI = 35, 1.5, 18
    
    print("--- Akıllı Sulama (Kompakt Sim) ---")
    GPIO.setmode(GPIO.BCM)
    sensor = MockSoilSensor()
    nem_degeri = check_soil(sensor)
    
    sulama_yap = nem_degeri < NEM_ESIK
    print(f"Nem ({nem_degeri}%): {'Sulama Gerekli!' if sulama_yap else 'Yeterli.'}")
    
    if sulama_yap:
        with PinControl(VANA_PINI, active_state=GPIO.HIGH) as _:
            time.sleep(SULAMA_SURE)
        
        print("Sulama tamamlandı.")
    
    GPIO.cleanup()
    gecmis_nemler = [60, 25, 30, 75, 20]
    print(f"Örnek Düşük Nemler: {[n for n in gecmis_nemler if n < NEM_ESIK] or 'Yok'} ")
    print("--- Sim Bitti ---")
