import cv2
import mediapipe as mp
import numpy as np
from math import sqrt
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

def calculate_distance(p1, p2):
    """İki nokta arasındaki mesafeyi hesaplar"""
    return sqrt((p2[0] - p1[0])**2 + (p2[1] - p1[1])**2)

def calculate_face_ratios(landmarks):
    """Farklı yüz oranlarını hesaplar (MediaPipe landmark'larına göre)"""
    ratios = {}
    
    # Temel landmarklar (MediaPipe Face Mesh indeksleri)
    hairline = landmarks[10]             # Yaklaşık saç çizgisi
    chin = landmarks[152]                # Çene
    face_width_left = landmarks[234]     # Sol yüz kenarı
    face_width_right = landmarks[454]    # Sağ yüz kenarı

    # İç kaşlar: Landmark 55 (sağ) ve 285 (sol)
    inner_brow_right = landmarks[55]
    inner_brow_left = landmarks[285]
    inner_brow_mid = ((inner_brow_right[0] + inner_brow_left[0]) / 2,
                      (inner_brow_right[1] + inner_brow_left[1]) / 2)
    
    nose_tip = landmarks[4]              # Burun ucu
    eye_inner_right = landmarks[133]     # Sağ göz iç köşesi
    eye_inner_left = landmarks[362]      # Sol göz iç köşesi
    nose_width_right = landmarks[94]     # Sağ burun kenarı
    nose_width_left = landmarks[324]     # Sol burun kenarı
    mouth_left = landmarks[61]           # Sol ağız köşesi
    mouth_right = landmarks[291]         # Sağ ağız köşesi

    # Hesaplamalar
    face_height = calculate_distance(hairline, chin)
    face_width = calculate_distance(face_width_left, face_width_right)
    eye_distance = calculate_distance(eye_inner_right, eye_inner_left)
    nose_width = calculate_distance(nose_width_right, nose_width_left)
    mouth_width = calculate_distance(mouth_left, mouth_right)
    forehead_height = calculate_distance(hairline, inner_brow_mid)
    middle_face_height = calculate_distance(inner_brow_mid, nose_tip)
    lower_face_height = calculate_distance(nose_tip, chin)

    # Oranlar:
    # 1. Yüz Oranı: Tüm yüz yüksekliği / yüz genişliği (ideal: 1.618)
    ratios['yuz_orani'] = face_height / face_width if face_width else 0

    # 2. Göz-Burun Oranı: Gözler arası mesafe / burun genişliği (ideal: 1.618)
    ratios['goz_burun_orani'] = eye_distance / nose_width if nose_width else 0

    # 3. Ağız-Burun Oranı: Ağız genişliği / burun genişliği (ideal: 1.618)
    ratios['agiz_burun_orani'] = mouth_width / nose_width if nose_width else 0

    # 4. Alın/Orta Yüz Oranı: Alın yüksekliği / orta yüz yüksekliği (ideal: 1)
    ratios['alin_orta_yuz_orani'] = forehead_height / middle_face_height if middle_face_height else 0

    # 5. Orta/Alt Yüz Oranı: Orta yüz yüksekliği / alt yüz yüksekliği (ideal: 1)
    ratios['orta_alt_yuz_orani'] = middle_face_height / lower_face_height if lower_face_height else 0

    return ratios

def calculate_face_score(comparison):
    """Yüz oranlarını 100 üzerinden puanlar"""
    scores = {}
    weights = {
        'Yüz Oranı': 0.25,
        'Göz-Burun Oranı': 0.2,
        'Ağız-Burun Oranı': 0.2,
        'Alın/Orta Yüz Oranı': 0.15,
        'Orta/Alt Yüz Oranı': 0.2
    }
    
    for measurement, values in comparison.items():
        measured = values['Ölçülen']
        ideal = values['İdeal']
        deviation_percentage = abs(measured - ideal) / ideal * 100 if ideal else 0
        score = max(0, 100 - deviation_percentage)
        scores[measurement] = {
            'puan': round(score, 2),
            'ağırlıklı_puan': round(score * weights[measurement], 2)
        }
    
    total_score = sum(score['ağırlıklı_puan'] for score in scores.values())
    return scores, round(total_score, 2)

def analyze_facial_ratios_detailed(image_path):
    # Resmi oku ve boyutlarını al
    image = cv2.imread(image_path)
    if image is None:
        return "Resim okunamadı!", None
    height, width, _ = image.shape
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # MediaPipe Face Mesh ayarları
    mp_face_mesh = mp.solutions.face_mesh
    with mp_face_mesh.FaceMesh(static_image_mode=True,
                               max_num_faces=1,
                               refine_landmarks=True,
                               min_detection_confidence=0.5) as face_mesh:
        results = face_mesh.process(image_rgb)

    if not results.multi_face_landmarks:
        return "Yüz tespit edilemedi!", None

    face_landmarks = results.multi_face_landmarks[0]
    # Landmark'ları pixel koordinatlarına çevir
    landmarks = {}
    for idx, lm in enumerate(face_landmarks.landmark):
        landmarks[idx] = (int(lm.x * width), int(lm.y * height))

    # Oranları hesapla
    ratios = calculate_face_ratios(landmarks)

    # Görselleştirme: Ana landmark noktalarını ve ölçüm çizgilerini çizelim.
    image_with_lines = image.copy()

    # Çizilecek önemli noktalar
    key_points = {
        "hairline": landmarks[10],
        "chin": landmarks[152],
        "face_left": landmarks[234],
        "face_right": landmarks[454],
        "inner_brow_right": landmarks[55],
        "inner_brow_left": landmarks[285],
        "nose_tip": landmarks[1],
        "eye_inner_right": landmarks[133],
        "eye_inner_left": landmarks[362],
        "nose_right": landmarks[94],
        "nose_left": landmarks[324],
        "mouth_left": landmarks[61],
        "mouth_right": landmarks[291]
    }
    for point in key_points.values():
        cv2.circle(image_with_lines, point, 2, (0, 255, 0), -1)

    # Ölçüm çizgileri için renkler ve çizgiler
    line_colors = {
        'face_height': (255, 0, 0),    # Mavi: saç çizgisi - çene
        'face_width': (0, 255, 0),     # Yeşil: yüz genişliği
        'eye_distance': (0, 0, 255),   # Kırmızı: göz iç köşeleri
        'nose_width': (255, 255, 0),   # Turkuaz: burun genişliği
        'mouth_width': (255, 0, 255),  # Mor: ağız genişliği
        'forehead': (0, 255, 255)      # Sarı: alın yüksekliği
    }

    # Yüz yüksekliği: saç çizgisi (10) - çene (152)
    cv2.line(image_with_lines, key_points["hairline"], key_points["chin"], line_colors['face_height'], 2)
    # Yüz genişliği: yüz sol (234) - yüz sağ (454)
    cv2.line(image_with_lines, key_points["face_left"], key_points["face_right"], line_colors['face_width'], 2)
    # Gözler arası mesafe: göz iç sağ (133) - göz iç sol (362)
    cv2.line(image_with_lines, key_points["eye_inner_right"], key_points["eye_inner_left"], line_colors['eye_distance'], 2)
    # Burun genişliği: burun sağ (94) - burun sol (324)
    cv2.line(image_with_lines, key_points["nose_right"], key_points["nose_left"], line_colors['nose_width'], 2)
    # Ağız genişliği: ağız sol (61) - ağız sağ (291)
    cv2.line(image_with_lines, key_points["mouth_left"], key_points["mouth_right"], line_colors['mouth_width'], 2)
    # Alın yüksekliği: saç çizgisi (10) - iç kaş ortası (ortalama 55 ve 285)
    inner_brow_mid = ((key_points["inner_brow_right"][0] + key_points["inner_brow_left"][0]) // 2,
                      (key_points["inner_brow_right"][1] + key_points["inner_brow_left"][1]) // 2)
    cv2.line(image_with_lines, key_points["hairline"], inner_brow_mid, line_colors['forehead'], 2)
    # Orta yüz yüksekliği: iç kaş ortası - burun ucu (1)
    cv2.line(image_with_lines, inner_brow_mid, key_points["nose_tip"], line_colors['forehead'], 2)

    # Sonuç görselini kaydet
    output_image_path = 'analiz_sonucu_gui.jpg'
    cv2.imwrite(output_image_path, image_with_lines)

    # İdeal oranlar ile karşılaştırma
    golden_ratio = 1.618
    one_ratio = 1.0
    
    comparison = {
        'Yüz Oranı': {'Ölçülen': ratios['yuz_orani'], 'İdeal': golden_ratio},
        'Göz-Burun Oranı': {'Ölçülen': ratios['goz_burun_orani'], 'İdeal': golden_ratio},
        'Ağız-Burun Oranı': {'Ölçülen': ratios['agiz_burun_orani'], 'İdeal': golden_ratio},
        'Alın/Orta Yüz Oranı': {'Ölçülen': ratios['alin_orta_yuz_orani'], 'İdeal': one_ratio},
        'Orta/Alt Yüz Oranı': {'Ölçülen': ratios['orta_alt_yuz_orani'], 'İdeal': one_ratio}
    }

    # Puanları hesapla
    scores, total_score = calculate_face_score(comparison)
    
    return {'comparison': comparison, 'scores': scores, 'total_score': total_score}, output_image_path

def browse_image():
    filename = filedialog.askopenfilename(
        initialdir=".",
        title="Resim Seç",
        filetypes=(("JPEG files", "*.jpg;*.jpeg;*.jpe"), ("PNG files", "*.png"), ("All files", "*.*"))
    )
    if filename:
        image_path_var.set(filename)
        result_text.delete(1.0, tk.END)
        image_label.config(image=None)

def analyze_and_display():
    image_path = image_path_var.get()
    if not image_path:
        messagebox.showinfo("Uyarı", "Lütfen önce bir resim seçin.")
        return

    results, output_image_path = analyze_facial_ratios_detailed(image_path)

    if isinstance(results, str):
        result_text.insert(tk.END, results)
        messagebox.showerror("Hata", results)
        image_label.config(image=None)
    else:
        result_text.delete(1.0, tk.END)
        result_text.insert(tk.END, "Yüz Altın Oran Detaylı Analiz Sonuçları:\n\n")
        
        for olcum, degerler in results['comparison'].items():
            result_text.insert(tk.END, f"{olcum}:\n")
            result_text.insert(tk.END, f"Ölçülen Değer: {degerler['Ölçülen']:.3f}\n")
            result_text.insert(tk.END, f"İdeal Değer: {degerler['İdeal']:.3f}\n")
            result_text.insert(tk.END, f"Puan: {results['scores'][olcum]['puan']:.2f}/100\n")
            result_text.insert(tk.END, f"Ağırlıklı Puan: {results['scores'][olcum]['ağırlıklı_puan']:.2f}\n\n")
        
        result_text.insert(tk.END, f"\nToplam Puan: {results['total_score']}/100")

        try:
            img = Image.open(output_image_path)
            # Resmi yeniden boyutlandır
            display_size = (600, 800)  # Maksimum boyut
            img.thumbnail(display_size, Image.Resampling.LANCZOS)
            img = ImageTk.PhotoImage(img)
            image_label.config(image=img)
            image_label.image = img
        except Exception as e:
            messagebox.showerror("Görsel Hatası", f"Görsel yüklenirken hata oluştu: {e}")
            image_label.config(image=None)

# GUI Arayüzü
root = tk.Tk()
root.title("Yüz Altın Oran Analizi")
root.geometry("800x1000")

image_path_var = tk.StringVar()

# Üst frame - Butonlar için
top_frame = tk.Frame(root)
top_frame.pack(pady=10)

browse_button = tk.Button(top_frame, text="Resim Seç", command=browse_image)
browse_button.pack(side=tk.LEFT, padx=5)

analyze_button = tk.Button(top_frame, text="Analiz Et", command=analyze_and_display)
analyze_button.pack(side=tk.LEFT, padx=5)

# Orta frame - Sonuç metni için
result_frame = tk.Frame(root)
result_frame.pack(fill=tk.BOTH, expand=True, pady=10)

result_text = tk.Text(result_frame, height=15, width=60)
result_text.pack(padx=10, fill=tk.BOTH, expand=True)

# Alt frame - Görsel için
image_frame = tk.Frame(root)
image_frame.pack(fill=tk.BOTH, expand=True, pady=10)

image_label = tk.Label(image_frame)
image_label.pack(pady=10)

# Scrollbar ekleme
scrollbar = tk.Scrollbar(root)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

result_text.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=result_text.yview)

root.mainloop()
