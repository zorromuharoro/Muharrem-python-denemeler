import pandas as pd
from tkinter import Tk
from tkinter.filedialog import askopenfilename

# Tkinter dosya seçme penceresi oluşturma
def select_file():
    Tk().withdraw()  # Tkinter penceresini gizle
    file_path = askopenfilename(filetypes=[("Excel Files", "*.xlsx;*.xls")])
    if not file_path:
        print("Hiçbir dosya seçilmedi.")
        return None
    return file_path

# Dosya seçimi
excel_path = select_file()
if excel_path:
    # Excel dosyasını yükleme ve CSV'ye dönüştürme
    excel_file = pd.ExcelFile(excel_path)
    for sheet_name in excel_file.sheet_names:
        df = excel_file.parse(sheet_name)
        csv_path = f"{sheet_name}.csv"
        df.to_csv(csv_path, index=False, encoding="utf-8")
        print(f"{sheet_name} sayfası {csv_path} olarak kaydedildi.")
