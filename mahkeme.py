from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
import datetime

# Türkçe karakterleri destekleyen font dosyasının kaydedilmesi
pdfmetrics.registerFont(TTFont('DejaVuSans', 'DejaVuSans.ttf'))

# Kullanıcıdan bilgi alınması
kardes_ad_soyad = input("Kardeşinizin Adı Soyadı: ")
kardes_tc_no = input("Kardeşinizin T.C. Kimlik No: ")
kardes_adres = input("Kardeşinizin Adresi: ")
sizin_ad_soyad = input("Sizin Adınız Soyadınız: ")
sizin_tc_no = input("Sizin T.C. Kimlik No: ")
sizin_adres = input("Sizin Adresiniz: ")
mahkeme_adi = input("Mahkemenin Adı: ")
sehir_ilce = input("Şehir, İlçe: ")
dosya_no = input("Dosya No (varsa): ")

# Tarih alınması
tarih = datetime.datetime.now().strftime("%d/%m/%Y")

# Dilekçe metni
dilekce_metni = f"""
{mahkeme_adi}
{sehir_ilce}
Dosya No: {dosya_no}

DAVACI:
Adı Soyadı: {kardes_ad_soyad}
T.C. Kimlik No: {kardes_tc_no}
Adres: {kardes_adres}

DAVALI:
Adı Soyadı: {sizin_ad_soyad}
T.C. Kimlik No: {sizin_tc_no}
Adres: {sizin_adres}

KONU:
Taşınmaz mallarımın üzerindeki hakların vekâlet yoluyla devredilmesi talebi.

AÇIKLAMALAR:
1. {kardes_ad_soyad}, T.C. Kimlik No: {kardes_tc_no}, adına kayıtlı olan taşınmaz malların idaresi ve yönetimi hususunda, vekâlet yoluyla haklarımı {sizin_ad_soyad} T.C. Kimlik No: {sizin_tc_no}'ya devretmek istemekteyim.

2. {sizin_ad_soyad}, taşınmaz mallarımın tüm hukuki işlemlerini, idaresini, kiralama veya satış gibi yetkileri kullanmak üzere vekil olarak atanmasını talep ediyorum.

3. Bu talebim, tamamen özgür irademle ve herhangi bir baskı olmaksızın yapılmıştır.

4. Gereğinin yapılmasını arz ve talep ederim.

SONUÇ VE İSTEM:
Yukarıda arz ve izah edilen nedenlerle, taşınmaz mallarımın üzerindeki hakların {sizin_ad_soyad} T.C. Kimlik No: {sizin_tc_no}'ya vekâlet yoluyla devredilmesi hususunda gerekli işlemlerin yapılmasını saygılarımla arz ederim.

Ekler:
1. Tapu kayıtları (taşınmazlara ait tapu belgeleri)
2. Kimlik fotokopileri

Tarih: {tarih}

Adı Soyadı: {kardes_ad_soyad}
İmza: ___________
"""

# Terminalde çıktı
print(dilekce_metni)

# PDF olarak kaydetme
pdf_dosya_adi = "dilekce.pdf"
c = canvas.Canvas(pdf_dosya_adi, pagesize=A4)
width, height = A4

# Dilekçeyi PDF'ye yazma
text_object = c.beginText(40, height - 40)
text_object.setFont("DejaVuSans", 12)

for line in dilekce_metni.split("\n"):
    text_object.textLine(line)

c.drawText(text_object)
c.save()

print(f"Dilekçe '{pdf_dosya_adi}' adıyla kaydedildi.")
