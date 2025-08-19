import random
import time

class MPX4250Sensor:
    def __init__(self):
        self.min_voltage = 0.2
        self.max_voltage = 4.9
        self.min_pressure = 20 
        self.max_pressure = 250
        
    def oku_analog_voltaj(self):
        return random.uniform(self.min_voltage, self.max_voltage)
    
    def voltaj_to_basinc(self, voltaj):
        basinc = ((voltaj - self.min_voltage) / (self.max_voltage - self.min_voltage)) * (self.max_pressure - self.min_pressure) + self.min_pressure
        return round(basinc, 2)
    
    def hesapla_boost_basinci(self, basinc):
        boost_basinc = basinc - 101.325
        return round(boost_basinc, 2)
    

def main():
    sensor = MPX4250Sensor()
    
    print("MPX4250 MAP Sensörü Simülasyonu")
    print("--------------------------------")

    while True:
        voltaj = sensor.oku_analog_voltaj()
        basinc = sensor.voltaj_to_basinc(voltaj)
        boost = sensor.hesapla_boost_basinci(basinc)
        
        print(f"\nOkunan voltaj: {voltaj:.2f}V")
        print(f"Hesaplanan basınç: {basinc} kPa")
        print(f"Boost basıncı: {boost} kPa")

        if boost > 0:
            print("Motor turbo basıncı altında çalışıyor.")
        elif boost < 0:
            print("Motor vakum altında çalışıyor.")
        else:
            print("Motor atmosfer basıncında çalışıyor.")

        devam = input("\nDevam etmek için Enter'a basın (çıkmak için 'q'): ")
        if devam.lower() == 'q':
            break

        time.sleep(1)

if __name__ == "__main__":
    main()