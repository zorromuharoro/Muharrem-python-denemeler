from enum import Enum
from functools import wraps
from collections import defaultdict
import time

# Enum: Sabit değerler (orta seviye)
class DeviceType(Enum):
    LIGHT = "light"
    FAN = "fan"
    CAMERA = "camera"

# Decorator: Komut geçmişini tutar (ileri seviye)
def log_command(func):
    @wraps(func)
    def wrapper(self, *args, **kwargs):
        result = func(self, *args, **kwargs)
        # Walrus operator ile log yazma (ileri seviye)
        if (log_entry := f"{func.__name__}: {args}"): 
            self.history.append(log_entry)
        return result
    return wrapper

class SmartHome:
    def __init__(self):
        # Defaultdict: Otomatik key oluşturma (orta seviye)
        self.devices = defaultdict(dict)
        self.history = []
    
    @log_command  # Decorator kullanımı
    def control_device(self, device_id: str, action: str):
        """IoT cihazları kontrol et"""
        # Dict get with default + unpacking (orta seviye)
        device = self.devices.get(device_id, {"status": "off", "type": None})
        device["status"] = action
        device["last_update"] = time.time()
        self.devices[device_id] = device
        return f"✅ {device_id} → {action}"

    def bulk_control(self, commands: list):
        """Çoklu cihaz kontrolü - list comprehension (orta seviye)"""
        return [self.control_device(cmd[0], cmd[1]) for cmd in commands]
    
    @property  # Computed property (orta seviye)
    def active_devices(self):
        # Dict comprehension + filtering (orta+ileri)
        return {k: v for k, v in self.devices.items() 
                if v.get("status") == "on"}

# Context manager: Otomatik sistem kapatma (ileri seviye)
class AutoShutdown:
    def __init__(self, home: SmartHome):
        self.home = home
    
    def __enter__(self):
        print("🏠 Smart home sistemi aktif")
        return self.home
    
    def __exit__(self, *args):
        # Generator expression: Memory efficient (ileri seviye)
        active_count = sum(1 for d in self.home.devices.values() 
                          if d.get("status") == "on")
        print(f"🔒 Sistem kapatıldı. {active_count} aktif cihaz kaldı")

# Ana kullanım
if __name__ == "__main__":
    home = SmartHome()
    
    # Context manager kullanımı
    with AutoShutdown(home) as system:
        # Tuple unpacking ile komutlar (orta seviye)
        commands = [("salon_led", "on"), ("klima", "on"), ("kamera", "off")]
        
        # Method chaining benzeri kullanım
        results = system.bulk_control(commands)
        
        # F-string + join (orta seviye)
        print(f"Sonuçlar: {' | '.join(results)}")
        
        # Property kullanımı + dict unpacking for print (orta seviye)  
        active = system.active_devices
        print(f"Aktif cihazlar: {len(active)}")
        
        # Slicing: Son 3 komut (orta seviye)
        print(f"Son komutlar: {system.history[-3:]}")
