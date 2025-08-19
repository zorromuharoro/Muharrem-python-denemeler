import asyncio
import json
from datetime import datetime
from typing import Dict, List
from dataclasses import dataclass

@dataclass
class SensorReading:
    temp: float
    timestamp: str
    location: str = "living_room"

async def sensor_stream(duraction: int):
    import random
    for _ in range(duraction):
        yield (reading := SensorReading(
            temp=round(random.uniform(18.0, 28.0), 1),
            timestamp=datetime.now().strftime("%H:%M:%S")
        ))
        await asyncio.sleep(0.5)

class TemperatureMonitor:
    def __init__(self):
        self._readings: list[SensorReading] = []
    
    @property
    def average_temp(self) -> float:
        return sum(r.temp for r in self._readings) / len(self._readings)
    async def __aenter__(self):
        print("🌡️  Sıcaklık monitörü başlatıldı")
        return self
    async def __aexit__(self, *args):
        alert_temps = [r for r in self._readings if r.temp > 25.0]
        print(f"⚠️  {len(alert_temps)} yüksek sıcaklık uyarısı!")

async def main():
    async with TemperatureMonitor() as monitor:
        readings = [reading async for reading in sensor_stream(8)]
        monitor._readings = readings
        
        critical = list(filter(lambda r: r.temp > 26, readings))
        print(f"Ortalama: {monitor.average_temp:.1f}°C")
        print(f"Kritik: {len(critical)} okuma")
        
        latest = readings[-1].__dict__
        print(f"Son durum: {json.dumps(latest, indent=2)}")
        
if __name__ == "__main__":
    asyncio.run(main())