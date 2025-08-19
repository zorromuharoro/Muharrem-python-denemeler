-- Üretim kayıtları tablosu
CREATE TABLE IF NOT EXISTS uretim_kayitlari (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    bitki_adi TEXT NOT NULL,
    uretim_baslangic_tarihi DATETIME DEFAULT CURRENT_TIMESTAMP,
    uretim_bitis_tarihi DATETIME,
    uretilen_adet INTEGER NOT NULL,
    durum TEXT DEFAULT 'devam_ediyor',
    notlar TEXT
);

-- Sensör verileri tablosu
CREATE TABLE IF NOT EXISTS sensor_verileri (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tarih DATETIME DEFAULT CURRENT_TIMESTAMP,
    sicaklik REAL,
    nem REAL,
    ph REAL,
    isik_seviyesi INTEGER,
    uretim_id INTEGER,
    FOREIGN KEY (uretim_id) REFERENCES uretim_kayitlari(id)
);

-- Sistem durumu tablosu
CREATE TABLE IF NOT EXISTS sistem_durumu (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tarih DATETIME DEFAULT CURRENT_TIMESTAMP,
    su_depo_seviyesi REAL,
    ph_arttirici_seviyesi REAL,
    ph_dusurucu_seviyesi REAL,
    yapay_isik_durumu BOOLEAN,
    yapay_isik_siddeti INTEGER
);

-- Kullanıcı tablosu
CREATE TABLE IF NOT EXISTS kullanicilar (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kullanici_adi TEXT UNIQUE NOT NULL,
    sifre_hash TEXT NOT NULL,
    yetki_seviyesi TEXT DEFAULT 'kullanici',
    son_giris DATETIME
); 