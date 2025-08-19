import random as r

from typing import Callable

gpio_op: Callable[[int, bool], None] = lambda pin, state: print(f"PIN {pin}: {"AKTİF" if state else "PASİF"}")

def log_call(func: Callable) -> Callable:
    """Logs the call of a function."""
    def wrapper(*args, **kwargs): print(f"> {func.__name__}..."); return func(*args, **kwargs)
    return wrapper

class ActivePin:
    """
    Context manager for activating and deactivating a GPIO pin.
    """
    def __init__(self, pin_num: int):
        """
        Initializes the ActivePin with the pin number.
        """
        self.pin = pin_num
    def __enter__(self) -> int:
        """
        Activates the GPIO pin.
        """
        gpio_op(self.pin, True); print(f" [CM] Pin {self.pin} devrede."); return self.pin
    def __exit__(self,t,v,b):
        """
        Deactivates the GPIO pin.
        """
        gpio_op(self.pin, False); print(f"  [CM] Pin {self.pin} devreden çıktı.")

@log_call
def check_presence(presence_reading: int, threshold: int = 70, notify_pin: int = 21) -> bool:
    """
    Checks for presence based on the sensor value and threshold.

    Args:
        presence_reading (int): The value read from the sensor.
        threshold (int): The threshold value for presence detection.
        notify_pin (int): The GPIO pin to activate when presence is detected.

    Returns:
        bool: True if presence is detected, False otherwise.
    """
    print(f"  Sensör: {presence_reading}, Eşik: {threshold}")
    if presence_reading > threshold:
        with ActivePin(notify_pin) as p_num:
            print(f"    ! VARLIK TESPİT EDİLDİ (Pin {p_num}) !")
        return True
    return False

if __name__=="__main__":
    print("--- Mini Varlık Dedektörü Sim ---")
    
    detections = [
        check_presence(r.randint(40, 100), threshold=75)
        for _ in range(3)
    ]
    print(f"Toplam Tespit Sayısı: {sum(detections)}")
    print("--- Simülasyon Bitti ---")
