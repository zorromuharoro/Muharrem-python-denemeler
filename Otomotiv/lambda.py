import tkinter as tk
from tkinter import ttk, messagebox
import random
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class LambdaSensorSimulator:
    def __init__(self, master):
        self.master = master
        master.title("Gelişmiş Lambda Sensörü Simülatörü")
        master.geometry("600x500")

        self.motor_calisiyor = False
        self.lambda_degeri = 1.0
        self.lambda_gecmisi = []
        self.zaman = 0

        self.motor_durum = tk.StringVar(value="Motor Kapalı")
        self.lambda_gosterge = tk.StringVar(value="Lambda: 1.00")
        self.yakit_tuketimi = tk.DoubleVar(value=0.0)
        self.performans = tk.IntVar(value=100)

        self.create_widgets()
        self.create_graph()

    def create_widgets(self):
        frame = ttk.Frame(self.master, padding="10")
        frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        ttk.Label(frame, textvariable=self.motor_durum, font=("Arial", 12, "bold")).grid(column=0, row=0, columnspan=2, pady=10)
        ttk.Label(frame, textvariable=self.lambda_gosterge, font=("Arial", 12)).grid(column=0, row=1, columnspan=2, pady=5)

        ttk.Label(frame, text="Yakıt Tüketimi (L/100km):").grid(column=0, row=2, sticky=tk.E, pady=5)
        ttk.Label(frame, textvariable=self.yakit_tuketimi).grid(column=1, row=2, sticky=tk.W, pady=5)

        ttk.Label(frame, text="Motor Performansı (%):").grid(column=0, row=3, sticky=tk.E, pady=5)
        ttk.Label(frame, textvariable=self.performans).grid(column=1, row=3, sticky=tk.W, pady=5)

        ttk.Button(frame, text="Motoru Çalıştır/Durdur", command=self.toggle_motor).grid(column=0, row=4, columnspan=2, pady=5)
        ttk.Button(frame, text="Lambda Ölç", command=self.olc_lambda).grid(column=0, row=5, columnspan=2, pady=5)
        ttk.Button(frame, text="Yakıt Enjeksiyonu Ayarla", command=self.ayarla_yakit).grid(column=0, row=6, columnspan=2, pady=5)

    def create_graph(self):
        self.figure, self.ax = plt.subplots(figsize=(5, 3), dpi=100)
        self.canvas = FigureCanvasTkAgg(self.figure, master=self.master)
        self.canvas.get_tk_widget().grid(row=1, column=0, padx=10, pady=10)

        self.ax.set_ylim(0.5, 1.5)
        self.ax.set_xlim(0, 60)
        self.ax.set_title("Lambda Değeri Geçmişi")
        self.ax.set_xlabel("Zaman (s)")
        self.ax.set_ylabel("Lambda Değeri")
        self.line, = self.ax.plot([], [], 'r-')

    def update_graph(self):
        self.line.set_data(range(len(self.lambda_gecmisi)), self.lambda_gecmisi)
        self.ax.relim()
        self.ax.autoscale_view()
        self.canvas.draw()

    def toggle_motor(self):
        self.motor_calisiyor = not self.motor_calisiyor
        self.motor_durum.set("Motor Çalışıyor" if self.motor_calisiyor else "Motor Kapalı")
        if self.motor_calisiyor:
            self.master.after(1000, self.simulate)

    def simulate(self):
        if self.motor_calisiyor:
            self.olc_lambda()
            self.zaman += 1
            self.yakit_tuketimi.set(round(random.uniform(6.0, 12.0), 2))
            self.performans.set(int(100 * (1 - abs(self.lambda_degeri - 1))))
            self.master.after(1000, self.simulate)

    def olc_lambda(self):
        if self.motor_calisiyor:
            self.lambda_degeri = max(0.5, min(1.0 + random.uniform(-0.1, 0.1), 1.5))
            self.lambda_gosterge.set(f"Lambda: {self.lambda_degeri:.2f}")
            self.lambda_gecmisi.append(self.lambda_degeri)
            if len(self.lambda_gecmisi) > 60:
                self.lambda_gecmisi.pop(0)
            self.update_graph()
        else:
            self.lambda_gosterge.set("Motor kapalı, ölçüm yapılamıyor")

    def ayarla_yakit(self):
        if self.motor_calisiyor:
            if self.lambda_degeri < 0.97:
                self.lambda_degeri *= 1.02
                sonuc = "Yakıt azaltıldı (Zengin karışım)"
            elif self.lambda_degeri > 1.03:
                self.lambda_degeri *= 0.98
                sonuc = "Yakıt arttırıldı (Fakir karışım)"
            else:
                sonuc = "İdeal karışım, ayar gerekmedi"
            self.lambda_gosterge.set(f"Lambda: {self.lambda_degeri:.2f}\n{sonuc}")
        else:
            self.lambda_gosterge.set("Motor kapalı, ayar yapılamıyor")

def show_about():
    messagebox.showinfo("Hakkında", "Gelişmiş Lambda Sensörü Simülatörü v2.0\n\nBu uygulama, bir araçtaki lambda sensörünün çalışmasını simüle eder ve gerçek zamanlı veri görselleştirmesi sunar.")

if __name__ == "__main__":
    root = tk.Tk()
    root.configure(bg="#f0f0f0")
    
    style = ttk.Style()
    style.theme_use("clam")
    
    app = LambdaSensorSimulator(root)
    
    root.resizable(False, False)
    
    menubar = tk.Menu(root)
    root.config(menu=menubar)
    
    help_menu = tk.Menu(menubar, tearoff=0)
    menubar.add_cascade(label="Yardım", menu=help_menu)
    help_menu.add_command(label="Hakkında", command=show_about)
    
    root.mainloop()