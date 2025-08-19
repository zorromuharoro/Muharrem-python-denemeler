from flask import Flask, render_template, jsonify, request, redirect, url_for
from database.db_manager import DatabaseManager
from sensors.sensor_manager import SensorManager
import json
import os

app = Flask(__name__)
db = DatabaseManager()
sensor = SensorManager()

def load_bitki_profilleri():
    try:
        with open('config/bitki_profilleri.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

@app.route('/')
def dashboard():
    bitki_profilleri = load_bitki_profilleri()
    sensor_verileri = sensor.tum_sensorleri_oku() or {
        'sicaklik': 0,
        'nem': 0,
        'ph': 0,
        'isik_seviyesi': 0
    }
    
    sistem_durumu = db.son_sistem_durumunu_getir()
    if sistem_durumu:
        sistem_durumu = {
            'su_depo_seviyesi': sistem_durumu[2],
            'ph_arttirici': sistem_durumu[3],
            'ph_dusurucu': sistem_durumu[4],
            'yapay_isik': bool(sistem_durumu[5]),
            'yapay_isik_siddeti': sistem_durumu[6]
        }
    else:
        sistem_durumu = {
            'su_depo_seviyesi': 0,
            'ph_arttirici': 0,
            'ph_dusurucu': 0,
            'yapay_isik': False,
            'yapay_isik_siddeti': 0
        }
    
    son_kayitlar = db.son_uretim_kayitlarini_getir(limit=5)
    aktif_uretim = next((kayit for kayit in son_kayitlar if kayit[5] == 'devam_ediyor'), None)
    
    # Hedef değerleri al
    hedef_sicaklik = 0
    hedef_nem = 0
    hedef_ph = 0
    hedef_isik = 0
    
    if aktif_uretim:
        bitki_profili = bitki_profilleri.get(aktif_uretim[1], {})
        hedef_sicaklik = bitki_profili.get('sicaklik', 0)
        hedef_nem = sum(bitki_profili.get('nem_araligi', [0, 0])) / 2
        hedef_ph = sum(bitki_profili.get('ph_araligi', [0, 0])) / 2
        hedef_isik = 100 if bitki_profili.get('isik_saati', 0) > 0 else 0
    
    return render_template('dashboard.html',
                         active_page='dashboard',
                         sensor_verileri=sensor_verileri,
                         sistem_durumu=sistem_durumu,
                         son_kayitlar=son_kayitlar,
                         aktif_uretim=aktif_uretim,
                         hedef_sicaklik=hedef_sicaklik,
                         hedef_nem=hedef_nem,
                         hedef_ph=hedef_ph,
                         hedef_isik=hedef_isik)

@app.route('/api/sensor_verileri')
def get_sensor_verileri():
    return jsonify(sensor.tum_sensorleri_oku() or {
        'sicaklik': 0,
        'nem': 0,
        'ph': 0,
        'isik_seviyesi': 0
    })

@app.route('/uretim')
def uretim():
    bitki_profilleri = load_bitki_profilleri()
    return render_template('uretim.html',
                         active_page='uretim',
                         bitki_profilleri=bitki_profilleri)

@app.route('/sensorler')
def sensorler():
    return render_template('sensorler.html',
                         active_page='sensorler')

@app.route('/ayarlar')
def ayarlar():
    return render_template('ayarlar.html',
                         active_page='ayarlar')

@app.route('/raporlar')
def raporlar():
    return render_template('raporlar.html',
                         active_page='raporlar')

if __name__ == '__main__':
    app.run(debug=True) 