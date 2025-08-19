import os
import shutil

def clear_temp_folders():
    # Sistem temp dizini (C:\Windows\Temp)
    system_temp = r"C:\Windows\Temp"
    
    # Kullanıcı temp dizini (C:\Users\KullanıcıAdı\AppData\Local\Temp)
    user_temp = os.getenv('TEMP')  # Bu, %temp% ortam değişkenini alır
    
    # Belirtilen dizindeki tüm dosya ve klasörleri silen fonksiyon
    def clean_folder(folder_path):
        for root, dirs, files in os.walk(folder_path):
            for file in files:
                file_path = os.path.join(root, file)
                try:
                    os.remove(file_path)
                    print(f"Dosya silindi: {file_path}")
                except Exception as e:
                    print(f"Dosya silinemedi: {file_path}, Hata: {e}")
            for dir in dirs:
                dir_path = os.path.join(root, dir)
                try:
                    shutil.rmtree(dir_path)
                    print(f"Klasör silindi: {dir_path}")
                except Exception as e:
                    print(f"Klasör silinemedi: {dir_path}, Hata: {e}")
    
    # Sistem ve kullanıcı temp dizinlerini temizle
    print("Sistem temp klasörü temizleniyor...")
    clean_folder(system_temp)
    
    print("Kullanıcı temp klasörü temizleniyor...")
    clean_folder(user_temp)

# Fonksiyonu çalıştır
clear_temp_folders()
