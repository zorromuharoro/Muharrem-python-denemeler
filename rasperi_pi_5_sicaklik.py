import time
import random

class MockGPIO:
     OUT, HIGH, LOW, BCM = "OUT", 1, 0, "BCM_MODE"
     _pin_states = {}
     
     @staticmethod
     def setmode(mode): print(f"[GPIO] Mod: {mode}")
     @staticmethod
     def setup(pin, mode): MockGPIO._pin_states[pin] = MockGPIO.LOW; print(f"[GPIO] Pin {pin} {mode}")
     @staticmethod
     def output(pin, state): MockGPIO._pin_states[pin] = state; print(f"[GPIO] Pin {pin}: {'ON' if state else 'OFF'}")
     @staticmethod
     def cleanup(pin=None): print(f"[GPIO] Temizlendi: {'Tümü' if not pin else pin}")
GPIO = MockGPIO

class MockSensor:
    def read_temp(self):
        return random.uniform(18.0, 33.0)

def log_action(func):
    def wrapper(*args, **kwargs):
        print(f">>> Çalışan: {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

class GpioPinManager:
    def __init__(self, pin): self.pin = pin
    def __enter__(self): GPIO.setup(self.pin, GPIO.OUT); return self.pin
    def __exit__(self, exc_type, exc_val, exc_tb):
        GPIO.output(self.pin, GPIO.LOW)
        GPIO.cleanup(self.pin)
        if exc_type: print(f"[CM HATA] Pin {self.pin}: {exc_type}")

@log_action
def get_current_temperature(sensor):
    temp = sensor.read_temp()
    print(f"    Okunan Sıcaklık: {temp:.1f}°C")
    return temp

if __name__== "__main__":
    TEMP_THRESHOLD = 28.0
    LED_PIN = 17
    LOOP_DELAY_S = 1
    
    print("--- RPi Sıcaklık İzleme (Kısa Simülasyon) ---")
    GPIO.setmode(GPIO.BCM)
    sensor = MockSensor()
    
    is_over_threshold = lambda temp, threshold: temp > threshold
    try:
        with GpioPinManager(LED_PIN) as active_led_pin:
            for _ in range(3):
                current_temp = get_current_temperature(sensor)
                if is_over_threshold(current_temp,TEMP_THRESHOLD):
                    GPIO.output(active_led_pin,GPIO.HIGH)
                    print(f"    UYARI: Sıcaklık ({current_temp:.1f}°C) yüksek! LED YAKILDI.")
                else:
                    GPIO.output(active_led_pin, GPIO.LOW)
                    print(f"    Durum: Normal ({current_temp:.1f}°C). LED KAPALI.")
                time.sleep(LOOP_DELAY_S)
    
    except KeyboardInterrupt:
        print("\n[SİSTEM] Durduruldu.")
    finally:
        print("[SİSTEM] Simülasyon bitti.")
    
    sample_temps = [25, 29, 31, 27]
    hot_samples = [t for t in sample_temps if t > TEMP_THRESHOLD]
    print(f"Örnek Eşik Üstü Sıcaklıklar: {hot_samples}")
        
                
            


 
 
