import random, time

siren = lambda pin, on: print(f"🚨 SIREN (Pin {pin}) -> {'ÇALIYOR!' if on else 'SUSTU.'}")
motion_sensor = lambda: random.choice([True, False])

class AlarmState:
    armed = False

def armed_only(func):
    def wrapper(*args, **kwargs):
        if AlarmState.armed:
            return func(*args, **kwargs)
    return wrapper

class SoundAlarm:
    def __init__(self, pin=16): self.pin = pin
    def __enter__(self): siren(self.pin, True)
    def __exit__(self, t,v,b): siren(self.pin, False)

@armed_only

def check_motion(motion_detected):
    if motion_detected:
        print("  -> HAREKET ALGILANDI!")
        with SoundAlarm():
            time.sleep(1)
            

if __name__ == "__main__":
    print("--- Mini Güvenlik Simülasyonu ---")
    scenarios = [motion_sensor() for _ in range(3)]
    
    print("\n[Durum: Kurulu Değil]")
    
    for motion in scenarios: check_motion(motion)
    
    AlarmState.armed = True
    print(f"\n[Durum: KURULDU! (armed={AlarmState.armed})]"),
    
    for motion in scenarios: check_motion(motion)
    
    AlarmState.armed = False
    print("\n--- Simülasyon Bitti ---")