from enum import Enum
from functools import wraps
from collections import defaultdict
import time

class DeviceType(Enum):
    LIGHT = "light"
    FAN = "fan"
    CAMERA = "camera"

def log_command(func):
    @wraps(func)
    def wrapper(self, *args, **kwargs):
        result = func(self, *args, **kwargs)
        if (log_entry := f"{func.__name__}: {args}"):
            self.history.append(log_entry)
        return result
    return wrapper

class SmartHome:
    def __init__(self):
        self.devices = defaultdict(dict)
        self.history = []
    
    @log_command
    def control_device(self, device_id: str, action: str):
        device = self.devices.get(device_id, {"status": "off", "type": None})
        device["status"] = action
        device["last_update"] = time.time()
        self.devices[device_id] = device
        return f"✅ {device_id} → {action}"
    def bulk_control(self, commands: list):
        return [self.control_device(cmd[0], cmd[1]) for cmd in commands]
    
    @property
    def active_devices(self):
        return {k: v for k, v in self.devices.items()
                if v.get("status") == "on"}

class AutoShutdown:
    def __init__(self, home:SmartHome):
        self.home = home
    
    def __enter__(self):
        return self.home
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        active_count = sum(1 for d in self.home.devices.values()
                           if d.get("status") == "on")
        print(f"🔒 Sistem kapatıldı. {active_count} aktif cihaz kaldı")

if __name__ == "__main__":
    home = SmartHome()
    
    with AutoShutdown(home) as system:
        commands = [("salon_led", "on"), ("klima", "on"), ("kamera", "off")]
        
        results = system.bulk_control(commands)
        
        print(f"Sonuçlar: {' | '.join(results)}")
        
        active = system.active_devices
        
        print(f"Aktif cihazlar: {len(active)}")
        
        print(f"Son komutlar: {system.history[-3:]}")
        
     