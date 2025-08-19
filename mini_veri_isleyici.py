from dataclasses import dataclass
from typing import Optional
import random

def fake_api_fetch() -> dict:
    if random.random() > 0.25:
        return {"sensor_id": f"TEMP-{random.randint(1,3)}", "value": round(random.uniform(18.0, 26.0), 2)}
    return {"sensor_id": "ERROR_NODE"}

@dataclass
class SensorData:
    sensor_id: str
    value: float
    

def log_outcome(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f">>> '{func.__name__}' sonucu: {'BAŞARILI' if result else 'BAŞARISIZ'}")
        return result
    return wrapper

@log_outcome
def parse_data(raw_data: dict) -> Optional[SensorData]:
    try:
        return SensorData(**raw_data)
    except TypeError:
        print("  ! Hata: Gelen veri formatı uyumsuz.")
        return None

if __name__== "__main__":
    print("--- Mini Veri İşleyici Simülasyonu ---")
    
    for i in range(4):
        print(f"\n--- Çağrı #{i+1} ---")
        data = fake_api_fetch()
        print(f"  Alınan Ham Veri: {data}")
        
        processed_data = parse_data(data)
        if processed_data:
            print(f"  İşlenmiş Nesne: {processed_data}")
            if processed_data.value > 24.0:
                print("  -> Uyarı: Yüksek değer tespit edildi!")