import os
import shutil
from datetime import datetime
import time
import sys

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    print("="*60)
    print("                 MP4 DOSYA TRANSFER PROGRAMI")
    print("="*60)
    print()

def validate_paths(source_dir, target_dir):
    """Yol kontrollerini yapan fonksiyon"""
    if not os.path.exists(source_dir):
        raise Exception(f"HATA: Kaynak klasör bulunamadı: {source_dir}")
    
    if source_dir == target_dir:
        raise Exception("HATA: Kaynak ve hedef klasörler aynı olamaz!")
    
    if not os.path.exists(target_dir):
        try:
            os.makedirs(target_dir)
            print(f"\nHedef klasör oluşturuldu: {target_dir}")
        except Exception as e:
            raise Exception(f"HATA: Hedef klasör oluşturulamadı: {str(e)}")

def get_total_files(source_dir):
    """Toplam MP4 dosya sayısını hesaplayan fonksiyon"""
    total = 0
    for root, _, files in os.walk(source_dir):
        total += len([f for f in files if f.lower().endswith('.mp4')])
    return total

def process_files(source_dir, target_dir, operation_type):
    """Dosya kopyalama veya taşıma işlemini yapan ana fonksiyon"""
    clear_screen()
    print_header()
    
    try:
        # Yol kontrolü
        validate_paths(source_dir, target_dir)
        
        # Toplam dosya sayısını al
        total_files = get_total_files(source_dir)
        if total_files == 0:
            print("UYARI: Belirtilen klasörde MP4 dosyası bulunamadı!")
            return
        
        # İşlem onayı
        print(f"\nToplam {total_files} adet MP4 dosyası bulundu.")
        print(f"İşlem: {'Taşıma' if operation_type == 'move' else 'Kopyalama'}")
        print(f"Kaynak: {source_dir}")
        print(f"Hedef: {target_dir}")
        
        onay = input("\nİşlemi onaylıyor musunuz? (E/H): ").strip().lower()
        if onay != 'e':
            print("\nİşlem iptal edildi.")
            return
        
        # Dosya işlemleri
        processed_files = 0
        total_size = 0
        failed_files = []
        
        print("\nİşlem başlatılıyor...\n")
        
        for root, _, files in os.walk(source_dir):
            for file in files:
                if file.lower().endswith('.mp4'):
                    try:
                        source_path = os.path.join(root, file)
                        target_path = os.path.join(target_dir, file)
                        
                        # Dosya zaten varsa yeni isim oluştur
                        if os.path.exists(target_path):
                            filename, ext = os.path.splitext(file)
                            new_filename = f"{filename}_{datetime.now().strftime('%Y%m%d_%H%M%S')}{ext}"
                            target_path = os.path.join(target_dir, new_filename)
                        
                        # Dosya boyutunu al
                        file_size = os.path.getsize(source_path) / (1024 * 1024)  # MB
                        
                        # İşlemi gerçekleştir
                        if operation_type == 'move':
                            # Önce kopyala, sonra kontrol et ve sil
                            shutil.copy2(source_path, target_path)
                            if os.path.exists(target_path) and os.path.getsize(target_path) == os.path.getsize(source_path):
                                os.remove(source_path)
                                operation_text = "Taşındı"
                            else:
                                raise Exception("Dosya doğrulama hatası!")
                        else:
                            shutil.copy2(source_path, target_path)
                            operation_text = "Kopyalandı"
                        
                        total_size += file_size
                        processed_files += 1
                        
                        print(f"[{processed_files}/{total_files}] {file} - {operation_text} ({file_size:.2f} MB)")
                        
                    except Exception as e:
                        failed_files.append((file, str(e)))
                        print(f"\nHATA - {file}: {str(e)}")
        
        # Sonuç raporu
        print("\n" + "="*60)
        print("İŞLEM RAPORU:")
        print(f"Toplam işlenen dosya: {processed_files}/{total_files}")
        print(f"Toplam boyut: {total_size:.2f} MB")
        
        if failed_files:
            print("\nBAŞARISIZ OLAN DOSYALAR:")
            for fail_file, error in failed_files:
                print(f"- {fail_file}: {error}")
        
        print("="*60)
        
    except Exception as e:
        print("\nKRİTİK HATA:", str(e))
    
    input("\nAna menüye dönmek için Enter'a basın...")

def get_valid_path(prompt):
    """Geçerli dosya yolu alan fonksiyon"""
    while True:
        path = input(prompt).strip()
        if path.lower() == 'iptal':
            return None
        if path:
            return path
        print("Geçerli bir yol girmelisiniz!")

def main_menu():
    while True:
        clear_screen()
        print_header()
        print("1. MP4 Dosyalarını Kopyala")
        print("2. MP4 Dosyalarını Taşı")
        print("3. Programdan Çık")
        print("\nNot: İşlemleri iptal etmek için 'iptal' yazabilirsiniz.")
        print()
        
        choice = input("Seçiminiz (1-3): ").strip()
        
        if choice in ['1', '2']:
            # Kaynak ve hedef yollarını al
            source_dir = get_valid_path("\nKaynak klasör yolunu girin: ")
            if source_dir is None:
                continue
                
            target_dir = get_valid_path("\nHedef klasör yolunu girin: ")
            if target_dir is None:
                continue
            
            # İşlem tipini belirle
            operation_type = 'move' if choice == '2' else 'copy'
            
            # İşlemi başlat
            process_files(source_dir, target_dir, operation_type)
            
        elif choice == '3':
            clear_screen()
            print("Program kapatılıyor...")
            time.sleep(1)
            break
        else:
            print("\nGeçersiz seçim! Lütfen tekrar deneyin.")
            time.sleep(2)

if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\n\nProgram kullanıcı tarafından sonlandırıldı.")
    except Exception as e:
        print(f"\n\nBeklenmeyen bir hata oluştu: {str(e)}")
    finally:
        print("\nProgram kapatılıyor...")
        time.sleep(1)
        sys.exit(0)