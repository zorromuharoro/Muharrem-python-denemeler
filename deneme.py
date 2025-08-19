import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QGridLayout, QStackedLayout
from PyQt5.QtGui import QFont, QPalette, QColor
from PyQt5.QtCore import Qt

class GirisEkrani(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Giriş Ekranı")
        self.setGeometry(200, 200, 400, 300)

        self.layout = QGridLayout()
        self.setLayout(self.layout)

        self.label_kullanici_adi = QLabel("Kullanıcı Adı")
        self.label_kullanici_adi.setFont(QFont("Arial", 12))
        self.layout.addWidget(self.label_kullanici_adi, 0, 0)

        self.line_edit_kullanici_adi = QLineEdit()
        self.line_edit_kullanici_adi.setPlaceholderText("Kullanıcı Adı")
        self.line_edit_kullanici_adi.setStyleSheet("background-color: #f2f2f2; border: 1px solid #ccc; padding: 10px; border-radius: 5px;")
        self.layout.addWidget(self.line_edit_kullanici_adi, 0, 1)

        self.label_parola = QLabel("Parola")
        self.label_parola.setFont(QFont("Arial", 12))
        self.layout.addWidget(self.label_parola, 1, 0)

        self.line_edit_parola = QLineEdit()
        self.line_edit_parola.setEchoMode(QLineEdit.Password)
        self.line_edit_parola.setPlaceholderText("Parola")
        self.line_edit_parola.setStyleSheet("background-color: #f2f2f2; border: 1px solid #ccc; padding: 10px; border-radius: 5px;")
        self.layout.addWidget(self.line_edit_parola, 1, 1)

        self.button_giris = QPushButton("Giriş")
        self.button_giris.setFont(QFont("Arial", 12))
        self.button_giris.setStyleSheet("background-color: #4CAF50; color: #fff; padding: 10px 20px; border: none; border-radius: 5px;")
        self.button_giris.clicked.connect(self.giris_yap)
        self.layout.addWidget(self.button_giris, 2, 1)

        self.setStyleSheet("background-color: #f9f9f9;")

    def giris_yap(self):
        # Buraya giriş kontrolü için kod yazılabilir
        print("Giriş yapıldı")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    giris_ekrani = GirisEkrani()
    giris_ekrani.show()
    sys.exit(app.exec_())