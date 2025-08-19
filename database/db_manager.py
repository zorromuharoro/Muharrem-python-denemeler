import sqlite3
import json
from datetime import datetime
import os

class DatabaseManager:
    def __init__(self, db_path='sera.db'):
        self.db_path = db_path
        self.initialize_database()

    def initialize_database(self):
        """Veritabanını ve tabloları oluşturur"""
        with open('database/schema.sql', 'r', encoding='utf-8') as f:
            schema = f.read()
        
        with sqlite3.connect(self.db_path) as conn:
            conn.executescript(schema)

    def uretim_kaydi_ekle(self, bitki_adi, uretilen_adet):
        """Yeni bir üretim kaydı ekler"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO uretim_kayitlari (bitki_adi, uretilen_adet)
                VALUES (?, ?)
            """, (bitki_adi, uretilen_adet))
            return cursor.lastrowid

    def sensor_verisi_ekle(self, uretim_id, sicaklik, nem, ph, isik_seviyesi):
        """Sensör verilerini kaydeder"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO sensor_verileri 
                (uretim_id, sicaklik, nem, ph, isik_seviyesi)
                VALUES (?, ?, ?, ?, ?)
            """, (uretim_id, sicaklik, nem, ph, isik_seviyesi))

    def sistem_durumu_guncelle(self, su_depo_seviyesi, ph_arttirici, 
                              ph_dusurucu, yapay_isik_durumu, yapay_isik_siddeti):
        """Sistem durumunu günceller"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO sistem_durumu 
                (su_depo_seviyesi, ph_arttirici_seviyesi, ph_dusurucu_seviyesi,
                 yapay_isik_durumu, yapay_isik_siddeti)
                VALUES (?, ?, ?, ?, ?)
            """, (su_depo_seviyesi, ph_arttirici, ph_dusurucu, 
                  yapay_isik_durumu, yapay_isik_siddeti))

    def son_uretim_kayitlarini_getir(self, limit=10):
        """Son üretim kayıtlarını getirir"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM uretim_kayitlari 
                ORDER BY uretim_baslangic_tarihi DESC 
                LIMIT ?
            """, (limit,))
            return cursor.fetchall()

    def son_sensor_verilerini_getir(self, uretim_id, limit=10):
        """Belirli bir üretim için son sensör verilerini getirir"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM sensor_verileri 
                WHERE uretim_id = ? 
                ORDER BY tarih DESC 
                LIMIT ?
            """, (uretim_id, limit))
            return cursor.fetchall()

    def son_sistem_durumunu_getir(self):
        """En son sistem durumunu getirir"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM sistem_durumu 
                ORDER BY tarih DESC 
                LIMIT 1
            """)
            return cursor.fetchone() 