# Sera Kontrol Sistemi

Bu proje, modern bir sera yönetim sistemi için geliştirilmiş bir Python uygulamasıdır. Sistem, bitki yetiştirme süreçlerini otomatize etmek ve optimize etmek için tasarlanmıştır.

## Özellikler

- Bitki profilleri yönetimi
- Su deposu kontrolü
- PH seviyesi yönetimi
- Yapay ışıklandırma sistemi
- Ortam sıcaklığı kontrolü
- Sensör entegrasyonu
- Veritabanı kayıt sistemi
- Gerçek zamanlı izleme

## Kurulum

1. Projeyi klonlayın:
```bash
git clone https://github.com/kullanici/sera-kontrol-sistemi.git
cd sera-kontrol-sistemi
```

2. Sanal ortam oluşturun ve aktifleştirin:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac için
venv\Scripts\activate     # Windows için
```

3. Gerekli paketleri yükleyin:
```bash
pip install -r requirements.txt
```

4. Veritabanını oluşturun:
```bash
python -c "from database.db_manager import DatabaseManager; DatabaseManager()"
```

## Kullanım

Programı başlatmak için:
```bash
python sera_uretim_kontrol.py
```

### Ana Menü Seçenekleri

1. Durum raporu
2. Üretilecek ürün seç
3. Su deposu doldur
4. PH sıvıları doldur
5. Üretim hazırlığı yap
6. Yapay güneş ışığı ayarla
7. Yapay güneş ışığı şiddeti ayarla
8. Ortam sıcaklığı ayarla
9. Çıkış

## Proje Yapısı

```
sera-kontrol-sistemi/
├── config/
│   └── bitki_profilleri.json
├── database/
│   ├── db_manager.py
│   └── schema.sql
├── sensors/
│   └── sensor_manager.py
├── sera_uretim_kontrol.py
├── requirements.txt
└── README.md
```

## Geliştirme

### Test Etme
```bash
pytest
```

### Kod Formatı
```bash
black .
```

### Kod Kontrolü
```bash
flake8
```

## Katkıda Bulunma

1. Bu depoyu fork edin
2. Yeni bir branch oluşturun (`git checkout -b feature/yeniOzellik`)
3. Değişikliklerinizi commit edin (`git commit -am 'Yeni özellik eklendi'`)
4. Branch'inizi push edin (`git push origin feature/yeniOzellik`)
5. Pull Request oluşturun

## Lisans

Bu proje MIT lisansı altında lisanslanmıştır. Detaylar için [LICENSE](LICENSE) dosyasına bakın.

## İletişim

- Website: [www.example.com](http://www.example.com)
- Email: info@example.com
- Twitter: [@example](https://twitter.com/example) 