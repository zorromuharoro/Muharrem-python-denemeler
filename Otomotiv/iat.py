import random
import time

class IATSensor:
    def __init__(self):
        self.temperature = 20.0
        self.is_active = True
        
    def read_temperature(self):
        self.temperature += random.uniform(-0.5, 0.5)
        return round(self.temperature, 1)
    
    def get_status(self):
        return "Active" if self.is_active else "Inactive"
    
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def monitor_temperature(sensor, duration, interval):
    start_time = time.time()
    temperatures = []
    
    while time.time() - start_time < duration:
        temp = sensor.read_temperature()
        temperatures.append(temp)
        print(f"Current temperature: {temp}°C ({celsius_to_fahrenheit(temp):.1f}°F)")
        time.sleep(interval)
        
    return temperatures

def analyze_temperatures(temperatures):
    avg_temp = sum(temperatures) / len(temperatures)
    max_temp = max(temperatures)
    min_temp = min(temperatures)
    
    print(f"\nAnalysis Results:")
    print(f"Average Temperature: {avg_temp:.1f}°C")
    print(f"Maximum Temperature: {max_temp:.1f}°C")
    print(f"Minimum Temperature: {min_temp:.1f}°C")
    
    temp_changes = list(map(lambda i: temperatures[i + 1] - temperatures[i], range(len(temperatures)-1)))
    avg_change = sum(temp_changes) / len(temp_changes)
    print(f"Average Temperature Change: {avg_change:.2f}°C")
    
if __name__ == "__main__":
    iat_sensor = IATSensor()
    print(f"IAT Sensor Status: {iat_sensor.get_status()}")
    
    duration = 30
    interval = 2
    
    print(f"\nMonitoring temperature for {duration} seconds...")
    temps = monitor_temperature(iat_sensor, duration, interval)

    analyze_temperatures(temps)
    
    def temperature_alarm(temperatures, threshold):
        for temp in temperatures:
            if temp > threshold:
                print(f"\nWARNING: Temperature exceeded {threshold}°C!")
                break
        else:
            print(f"\nTemperature remained below {threshold}°C throughout the monitoring period.")

    alarm_threshold = 25.0
    temperature_alarm(temps, alarm_threshold)
        