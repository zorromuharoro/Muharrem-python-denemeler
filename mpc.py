import os
import re
import tkinter as tk
from tkinter import filedialog, messagebox

def clean_filename(filename):
    name, ext = os.path.splitext(filename)
    
    # y2mate.com ifadesini kaldır
    name = re.sub(r'^y2mate\.com\s*-\s*', '', name)
    
    # Diğer temizleme işlemleri
    clean_name = re.sub(r'[^\w\-_\. ]', '', name)
    clean_name = clean_name.strip()
    
    # _320kbps gibi ifadeleri kaldır
    clean_name = re.sub(r'_\d+kbps$', '', clean_name)
    
    return clean_name + ext

def rename_music_files(folder_path):
    renamed_count = 0
    skipped_count = 0
    errors = []
    
    for filename in os.listdir(folder_path):
        if filename.endswith(('.mp3', '.wav', '.flac', '.m4a', '.ogg', '.aac')):
            old_path = os.path.join(folder_path, filename)
            new_filename = clean_filename(filename)
            new_path = os.path.join(folder_path, new_filename)
            
            if old_path != new_path:
                try:
                    os.rename(old_path, new_path)
                    renamed_count += 1
                    print(f"Renamed: {filename} -> {new_filename}")
                except Exception as e:
                    errors.append(f"Error renaming {filename}: {str(e)}")
            else:
                skipped_count += 1
                print(f"Skipped: {filename} (already clean)")
    
    return renamed_count, skipped_count, errors

def select_folder():
    folder_path = filedialog.askdirectory()
    if folder_path:
        try:
            renamed_count, skipped_count, errors = rename_music_files(folder_path)
            
            result_message = f"İşlem tamamlandı:\n"
            result_message += f"- {renamed_count} dosya yeniden adlandırıldı.\n"
            result_message += f"- {skipped_count} dosya zaten temiz olduğu için atlandı.\n"
            
            if errors:
                result_message += f"- {len(errors)} hata oluştu:\n"
                for error in errors[:5]:  # İlk 5 hatayı göster
                    result_message += f"  {error}\n"
                if len(errors) > 5:
                    result_message += f"  (ve {len(errors) - 5} hata daha...)"
            
            messagebox.showinfo("İşlem Sonucu", result_message)
            
        except Exception as e:
            messagebox.showerror("Hata", f"İşlem sırasında beklenmeyen bir hata oluştu: {str(e)}")

# Ana pencere oluştur
root = tk.Tk()
root.title("Müzik Dosyaları İsim Düzenleyici")
root.geometry("300x100")

# Buton oluştur
select_button = tk.Button(root, text="Klasör Seç ve Düzenle", command=select_folder)
select_button.pack(expand=True)

# GUI'yi başlat
root.mainloop()