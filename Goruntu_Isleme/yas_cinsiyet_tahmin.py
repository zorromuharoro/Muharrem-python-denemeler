import cv2
import tkinter as tk
from tkinter import filedialog, ttk, messagebox
from PIL import Image, ImageTk
from deepface import DeepFace
import warnings
import os

# TensorFlow uyarılarını kapatma
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
warnings.filterwarnings("ignore")

class YuzAnalizUygulamasi:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Yüz Analiz Uygulaması")
        self.root.geometry("500x750")
        self.root.configure(bg='#f0f0f0')
        
        # OpenCV kontrolü
        try:
            cv2.__version__
        except ImportError:
            messagebox.showerror("Hata", "OpenCV kurulu değil! Lütfen 'pip install opencv-python-headless' komutuyla kurun.")
            self.root.destroy()
            return

        # Ana çerçeve
        self.ana_cerceve = ttk.Frame(self.root, padding="10")
        self.ana_cerceve.pack(fill=tk.BOTH, expand=True)
        
        # Başlık
        self.baslik = ttk.Label(
            self.ana_cerceve,
            text="Yüz Analiz Uygulaması",
            font=("Helvetica", 16, "bold")
        )
        self.baslik.pack(pady=10)
        
        # Fotoğraf çerçevesi
        self.foto_cerceve = ttk.Frame(self.ana_cerceve)
        self.foto_cerceve.pack(pady=10)
        
        # Fotoğraf etiketi
        self.label_image = ttk.Label(self.foto_cerceve)
        self.label_image.pack()
        
        # Sonuç çerçevesi
        self.sonuc_cerceve = ttk.Frame(self.ana_cerceve)
        self.sonuc_cerceve.pack(pady=20)
        
        # Sonuç etiketleri
        self.yas_label = ttk.Label(
            self.sonuc_cerceve,
            text="Yaş: -",
            font=("Helvetica", 12)
        )
        self.yas_label.pack(pady=5)
        
        self.cinsiyet_label = ttk.Label(
            self.sonuc_cerceve,
            text="Cinsiyet: -",
            font=("Helvetica", 12)
        )
        self.cinsiyet_label.pack(pady=5)
        
        self.duygu_label = ttk.Label(
            self.sonuc_cerceve,
            text="Duygu Durumu: -",
            font=("Helvetica", 12)
        )
        self.duygu_label.pack(pady=5)
        
        # İlave bilgi etiketi
        self.ek_bilgi_label = ttk.Label(
            self.sonuc_cerceve,
            text="",
            font=("Helvetica", 10),
            wraplength=400
        )
        self.ek_bilgi_label.pack(pady=5)
        
        # Durum mesajı
        self.durum_mesaji = ttk.Label(
            self.ana_cerceve,
            text="Lütfen bir fotoğraf seçin",
            font=("Helvetica", 10, "italic")
        )
        self.durum_mesaji.pack(pady=10)
        
        # Fotoğraf seç butonu
        self.foto_sec_butonu = ttk.Button(
            self.ana_cerceve,
            text="Fotoğraf Seç",
            command=self.dosya_sec,
            style='Accent.TButton'
        )
        self.foto_sec_butonu.pack(pady=10)
        
        # Buton stili
        self.style = ttk.Style()
        self.style.configure('Accent.TButton', font=('Helvetica', 12))
        
    def dosya_sec(self):
        dosya_yolu = filedialog.askopenfilename(
            title="Bir Fotoğraf Seçin",
            filetypes=[("Fotoğraf Dosyaları", "*.png;*.jpg;*.jpeg")]
        )
        if dosya_yolu:
            self.durum_mesaji.config(text="Analiz yapılıyor...")
            self.root.update()
            self.yuzu_analiz_et(dosya_yolu)
    
    def yuzu_analiz_et(self, gorsel_yolu):
        try:
            # OpenCV ile yüz kontrolü
            img_cv = cv2.imread(gorsel_yolu)
            if img_cv is None:
                raise ValueError("Geçersiz görsel dosyası")
                
            gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)
            face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
            faces = face_cascade.detectMultiScale(gray, 1.1, 4)

            if len(faces) == 0:
                raise ValueError("Yüz tespit edilemedi")

            # Görseli yükle ve göster
            img = Image.open(gorsel_yolu)
            img.thumbnail((400, 400))
            img_tk = ImageTk.PhotoImage(img)
            self.label_image.config(image=img_tk)
            self.label_image.image = img_tk
            
            # DeepFace ile analiz
            sonuc = DeepFace.analyze(
                img_path=gorsel_yolu,
                actions=["age", "gender", "emotion"],
                detector_backend="opencv",
                enforce_detection=False
            )
            
            # Duygu durumlarını Türkçeleştir
            duygular = {
                "angry": "Kızgın",
                "disgust": "İğrenmiş",
                "fear": "Korkmuş",
                "happy": "Mutlu",
                "sad": "Üzgün",
                "surprise": "Şaşkın",
                "neutral": "Nötr"
            }
            
            # Cinsiyet analizini iyileştir
            cinsiyet = sonuc[0]['gender']
            gender_score = sonuc[0].get('gender_score', sonuc[0].get('gender_probability', 0))
            
            if gender_score < 0.65:
                cinsiyet_metni = f"Cinsiyet: Belirsiz (Tahmin: {cinsiyet}, Güven: %{gender_score*100:.1f})"
            else:
                cinsiyet_metni = f"Cinsiyet: {cinsiyet} (Güven: %{gender_score*100:.1f})"
            
            # Sonuçları güncelle
            self.yas_label.config(text=f"Yaş: {sonuc[0]['age']}")
            self.cinsiyet_label.config(text=cinsiyet_metni)
            self.duygu_label.config(text=f"Duygu Durumu: {duygular.get(sonuc[0]['dominant_emotion'], sonuc[0]['dominant_emotion'])}")
            
            # Ek bilgiler
            ek_bilgi = f"Yüz Kalitesi: {sonuc[0].get('face_quality', 'Bilinmiyor')}\n"
            
            # Pose bilgisi kontrolü
            if 'pose' in sonuc[0]:
                ek_bilgi += f"Poz: Yatay: {sonuc[0]['pose'].get('pitch', 'Bilinmiyor')}°, "
                ek_bilgi += f"Dikey: {sonuc[0]['pose'].get('yaw', 'Bilinmiyor')}°"
            else:
                ek_bilgi += "Poz Bilgisi: Mevcut değil"

            self.ek_bilgi_label.config(text=ek_bilgi)
            
            self.durum_mesaji.config(text="Analiz tamamlandı!")
            
        except Exception as e:
            self.durum_mesaji.config(text=f"Hata: {str(e)}")
            print(f"Hata detayı: {str(e)}")
    
    def baslat(self):
        self.root.mainloop()

if __name__ == "__main__":
    uygulama = YuzAnalizUygulamasi()
    uygulama.baslat()