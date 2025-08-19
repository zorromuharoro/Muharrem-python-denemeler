import time
import random
from dataclasses import dataclass

@dataclass
class SimulatedSensor:
    min_val: float = 15.0
    max_val: float = 35.0
    pin: int = 4

    def read_value(self) -> float:
        value = random.uniform(self.min_val, self.max_val)
        print(f"DEBUG: Pin {self.pin} (Sensor) okunan değer: {value:.2f}")
        return value

@dataclass
class SimulatedActuator:
    pin: int = 17
    is_on: bool = False

    def turn_on(self):
        if not self.is_on:
            print(f"ACTION: Pin {self.pin} (LED) -> ON")
            self.is_on = True

    def turn_off(self):
        if self.is_on:
            print(f"ACTION: Pin {self.pin} (LED) -> OFF")
            self.is_on = False

def main_loop(sensor: SimulatedSensor, actuator: SimulatedActuator, threshold: float, check_interval: float = 2.0):
    print(f"\nKontrol Döngüsü Başladı. Eşik Değer: {threshold:.2f}, Kontrol Aralığı: {check_interval}sn")
    print("CTRL+C ile çıkabilirsiniz.")
    try:
        while True:
            current_value = sensor.read_value()

            if current_value > threshold:
                actuator.turn_on()
            else:
                actuator.turn_off()

            time.sleep(check_interval)

    except KeyboardInterrupt:
        print("\nCTRL+C algılandı. Program sonlandırılıyor.")
    finally:
        print("Temizlik yapılıyor...")
        actuator.turn_off()

if __name__ == "__main__":
    temp_sensor = SimulatedSensor(pin=4, min_val=18.0, max_val=30.0)
    led_actuator = SimulatedActuator(pin=17)

    sicaklik_esigi = 25.0

    main_loop(sensor=temp_sensor, actuator=led_actuator, threshold=sicaklik_esigi, check_interval=1.5)

    print("Program bitti.")
