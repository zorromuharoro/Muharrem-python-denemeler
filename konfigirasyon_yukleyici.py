#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
C20NE Motoru için Yakıt Enjektör Milisaniye (MS) Hesaplayıcısı
Opel C20NE 2.0L 8V motor spesifikasyonlarına göre
"""

import math

class C20NEFuelCalculator:
    def __init__(self):
        # C20NE Motor Özellikleri
        self.engine_displacement = 1998  # cc
        self.cylinders = 4
        self.stroke_type = "four-stroke"
        self.injector_flow_rate = 200  # cc/min (varsayılan, değiştirilebilir)
        self.air_fuel_ratio = 14.7  # Stoichiometric AFR
        
        # Motor sabitleri
        self.engine_efficiency = 0.85  # Volumetric efficiency
        
    def calculate_required_fuel_ms(self, rpm, map_value, air_temp=20, fuel_temp=20, 
                                 injector_flow=None, target_afr=None):
        """
        Gerekli yakıt enjeksiyon süresini milisaniye cinsinden hesaplar
        
        Args:
            rpm: Motor devri (RPM)
            map_value: MAP sensör değeri (kPa veya bar)
            air_temp: Hava sıcaklığı (°C)
            fuel_temp: Yakıt sıcaklığı (°C)
            injector_flow: Enjektör debisi (cc/min)
            target_afr: Hedef hava/yakıt oranı
        
        Returns:
            float: Gerekli enjeksiyon süresi (ms)
        """
        
        if injector_flow is None:
            injector_flow = self.injector_flow_rate
        if target_afr is None:
            target_afr = self.air_fuel_ratio
            
        # MAP değerini kPa'ya çevir (eğer bar ise)
        if map_value < 10:  # Bar olarak girilmişse
            map_kpa = map_value * 100
        else:
            map_kpa = map_value
            
        # Hava yoğunluğu düzeltmesi (sıcaklık kompanzasyonu)
        air_density_correction = (273.15 + 20) / (273.15 + air_temp)
        
        # Silindir başına hava miktarı hesaplama
        cylinder_volume = self.engine_displacement / self.cylinders  # cc
        
        # MAP ve sıcaklık düzeltmeli hava miktarı
        air_mass_per_cycle = (cylinder_volume * map_kpa * air_density_correction * 
                             self.engine_efficiency) / (101.325 * 100)
        
        # Gerekli yakıt miktarı (gram/cycle)
        fuel_mass_per_cycle = air_mass_per_cycle / target_afr
        
        # Yakıt hacmi (cc/cycle) - yakıt yoğunluğu ~0.75 g/cc
        fuel_volume_per_cycle = fuel_mass_per_cycle / 0.75
        
        # Enjektör debisini cc/ms'ye çevir
        injector_flow_per_ms = injector_flow / (60 * 1000)
        
        # Gerekli enjeksiyon süresi
        injection_time_ms = fuel_volume_per_cycle / injector_flow_per_ms
        
        # Düşük RPM'de düzeltme faktörü
        if rpm < 1000:
            rpm_correction = 1.1
        else:
            rpm_correction = 1.0
            
        return injection_time_ms * rpm_correction
    
    def calculate_fuel_consumption(self, rpm, load_percent, duration_minutes):
        """
        Yakıt tüketimini hesaplar
        
        Args:
            rpm: Motor devri
            load_percent: Motor yükü (%)
            duration_minutes: Süre (dakika)
        
        Returns:
            float: Tahmini yakıt tüketimi (litre)
        """
        # Temel tüketim hesaplama (yaklaşık)
        base_consumption = (self.engine_displacement * rpm * load_percent) / (100000 * 60)
        total_consumption = base_consumption * duration_minutes / 1000  # Litre
        
        return total_consumption
    
    def get_c20ne_recommended_settings(self):
        """
        C20NE için önerilen ayarları döndürür
        """
        settings = {
            "injector_flow": 200,  # cc/min
            "base_afr": 14.7,
            "idle_afr": 15.0,
            "wot_afr": 12.5,  # Wide Open Throttle
            "cold_start_multiplier": 1.5,
            "warm_up_multiplier": 1.2,
            "acceleration_enrichment": 1.3,
            "deceleration_enleanment": 0.8,
        }
        return settings

# Örnek kullanım ve test
def main():
    calc = C20NEFuelCalculator()
    
    print("=== C20NE Yakıt Enjektör MS Hesaplayıcısı ===\n")
    
    # Örnek hesaplamalar
    test_scenarios = [
        {"name": "Rölanti", "rpm": 850, "map": 0.3, "temp": 20},
        {"name": "Orta Yük", "rpm": 2500, "map": 0.6, "temp": 20},
        {"name": "Yüksek Yük", "rpm": 4000, "map": 0.9, "temp": 20},
        {"name": "Soğuk Start", "rpm": 1000, "map": 0.4, "temp": -10},
    ]
    
    for scenario in test_scenarios:
        ms_value = calc.calculate_required_fuel_ms(
            scenario["rpm"], 
            scenario["map"], 
            scenario["temp"]
        )
        
        print(f"{scenario['name']}:")
        print(f"  RPM: {scenario['rpm']}")
        print(f"  MAP: {scenario['map']} bar")
        print(f"  Sıcaklık: {scenario['temp']}°C")
        print(f"  Gerekli MS: {ms_value:.2f} ms\n")
    
    # Önerilen ayarları göster
    print("=== C20NE Önerilen Ayarlar ===")
    settings = calc.get_c20ne_recommended_settings()
    for key, value in settings.items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    main()