import sys
import os
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton, QFileDialog, QComboBox, QProgressBar, QLabel
from PyQt5.QtCore import QThread, pyqtSignal
from PyQt5.QtGui import QIcon
from pytube import YouTube
from moviepy.editor import *

class DownloadThread(QThread):
    progress_signal = pyqtSignal(int, str)
    finished_signal = pyqtSignal(str)
    error_signal = pyqtSignal(str)

    def __init__(self, url, output_path, audio_quality):
        super().__init__()
        self.url = url
        self.output_path = output_path
        self.audio_quality = audio_quality

    def run(self):
        try:
            yt = YouTube(self.url)
            yt.register_on_progress_callback(self.progress_callback)
            
            self.progress_signal.emit(0, "İndirme başlıyor...")
            video = yt.streams.filter(only_audio=True).first()
            output_file = video.download(output_path=self.output_path)
            
            self.progress_signal.emit(50, "İndirme tamamlandı. Dönüştürme başlıyor...")
            
            audio_clip = AudioFileClip(output_file)
            audio_clip.write_audiofile(os.path.join(self.output_path, f"{yt.title}.mp3"), 
                                       bitrate=self.audio_quality, 
                                       logger=None)  # logger=None to suppress moviepy output
            
            os.remove(output_file)
            
            self.progress_signal.emit(100, "Dönüştürme tamamlandı.")
            self.finished_signal.emit("İndirme ve dönüştürme işlemi tamamlandı.")
        except Exception as e:
            self.error_signal.emit(f"Bir hata oluştu: {str(e)}")

    def progress_callback(self, stream, chunk, bytes_remaining):
        total_size = stream.filesize
        bytes_downloaded = total_size - bytes_remaining
        percentage = int(bytes_downloaded / total_size * 50)  # 50% of total progress
        self.progress_signal.emit(percentage, f"İndiriliyor: %{percentage*2}")

class YouTubeDownloaderGUI(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        layout = QVBoxLayout()

        self.url_input = QLineEdit()
        self.url_input.setPlaceholderText("YouTube video URL'sini girin")
        layout.addWidget(self.url_input)

        output_layout = QHBoxLayout()
        self.output_input = QLineEdit()
        self.output_input.setPlaceholderText("Çıktı klasörü")
        output_layout.addWidget(self.output_input)

        browse_button = QPushButton("Gözat")
        browse_button.clicked.connect(self.browse_folder)
        output_layout.addWidget(browse_button)

        layout.addLayout(output_layout)

        self.quality_combo = QComboBox()
        self.quality_combo.addItems(["64k", "128k", "192k", "256k", "320k"])
        layout.addWidget(self.quality_combo)

        download_button = QPushButton("İndir ve Dönüştür")
        download_button.clicked.connect(self.start_download)
        layout.addWidget(download_button)

        self.progress_bar = QProgressBar()
        layout.addWidget(self.progress_bar)

        self.status_label = QLabel()
        layout.addWidget(self.status_label)

        self.setLayout(layout)
        self.setWindowTitle("YouTube Video İndirici")
        self.setGeometry(300, 300, 400, 200)

        self.setStyleSheet("""
            QWidget {
                background-color: #f0f0f0;
                font-family: Arial, sans-serif;
            }
            QLineEdit, QComboBox {
                padding: 5px;
                border: 1px solid #ccc;
                border-radius: 3px;
            }
            QPushButton {
                background-color: #4CAF50;
                color: white;
                padding: 8px 16px;
                border: none;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QProgressBar {
                border: 2px solid #ccc;
                border-radius: 5px;
                text-align: center;
            }
            QProgressBar::chunk {
                background-color: #4CAF50;
            }
        """)

    def browse_folder(self):
        folder = QFileDialog.getExistingDirectory(self, "Çıktı Klasörünü Seç")
        if folder:
            self.output_input.setText(folder)

    def start_download(self):
        url = self.url_input.text()
        output_path = self.output_input.text()
        audio_quality = self.quality_combo.currentText()

        if not url or not output_path:
            self.status_label.setText("Lütfen URL ve çıktı klasörünü girin.")
            return

        self.download_thread = DownloadThread(url, output_path, audio_quality)
        self.download_thread.progress_signal.connect(self.update_progress)
        self.download_thread.finished_signal.connect(self.download_finished)
        self.download_thread.error_signal.connect(self.download_error)
        self.download_thread.start()

        self.status_label.setText("İndirme başladı...")

    def update_progress(self, value, message):
        self.progress_bar.setValue(value)
        self.status_label.setText(message)

    def download_finished(self, message):
        self.status_label.setText(message)
        self.progress_bar.setValue(100)

    def download_error(self, error_message):
        self.status_label.setText(error_message)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = YouTubeDownloaderGUI()
    ex.show()
    sys.exit(app.exec_())