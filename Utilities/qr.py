import qrcode
from PyPDF2 import PdfReader

# PDF dosyasını metne çevirme
def pdf_to_text(pdf_path):
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

# QR kodu oluşturma ve kaydetme
def text_to_qr(text, output_path):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(text)
    qr.make(fit=True)
    
    img = qr.make_image(fill='black', back_color='white')
    img.save(output_path)

# PDF dosyasının yolunu ve QR kodunun kaydedileceği dosya adını belirleyin
pdf_file = "ornek.pdf"  # Değiştirin: PDF dosyanızın yolu
output_image = "qr_code.png"  # QR kodunun kaydedileceği dosya adı

# PDF'yi metne dönüştür ve QR koduna çevir
pdf_text = pdf_to_text(pdf_file)
text_to_qr(pdf_text, output_image)

print(f"QR kodu '{output_image}' dosyasına kaydedildi.")
