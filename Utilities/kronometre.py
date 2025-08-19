import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout, QHBoxLayout, QLabel, QListWidget
from PyQt5.QtCore import QTimer, QTime, Qt
from PyQt5.QtGui import QFont, QColor

class Kronometre(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Kronometre')
        self.setGeometry(300, 300, 400, 500)
        self.setStyleSheet("""
            QWidget {
                background-color: #2c3e50;
                color: #ecf0f1;
            }
        """)

        self.time = QTime(0, 0)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.showTime)

        self.timeLabel = QLabel('00:00:00')
        self.timeLabel.setFont(QFont('Arial', 48, QFont.Bold))
        self.timeLabel.setStyleSheet("""
            background-color: #34495e;
            color: #e74c3c;
            border-radius: 20px;
            padding: 20px;
            margin: 10px;
        """)
        self.timeLabel.setAlignment(Qt.AlignCenter)

        self.startButton = QPushButton('Başlat')
        self.stopButton = QPushButton('Durdur')
        self.resetButton = QPushButton('Sıfırla')
        self.recordButton = QPushButton('Kaydet')
        self.clearRecordsButton = QPushButton('Kayıtları Temizle')

        button_style = """
            QPushButton {
                background-color: #3498db;
                color: white;
                border: none;
                padding: 10px;
                border-radius: 10px;
                font-size: 16px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
            QPushButton:pressed {
                background-color: #21618c;
            }
        """

        for button in [self.startButton, self.stopButton, self.resetButton, self.recordButton, self.clearRecordsButton]:
            button.setStyleSheet(button_style)

        self.recordList = QListWidget()
        self.recordList.setStyleSheet("""
            QListWidget {
                background-color: #34495e;
                border-radius: 10px;
                padding: 10px;
                font-size: 14px;
            }
            QListWidget::item {
                background-color: #2c3e50;
                color: #ecf0f1;
                border-radius: 5px;
                padding: 5px;
                margin: 2px;
            }
            QListWidget::item:selected {
                background-color: #3498db;
            }
        """)

        buttonLayout1 = QHBoxLayout()
        buttonLayout1.addWidget(self.startButton)
        buttonLayout1.addWidget(self.stopButton)
        buttonLayout1.addWidget(self.resetButton)

        buttonLayout2 = QHBoxLayout()
        buttonLayout2.addWidget(self.recordButton)
        buttonLayout2.addWidget(self.clearRecordsButton)

        mainLayout = QVBoxLayout()
        mainLayout.addWidget(self.timeLabel)
        mainLayout.addLayout(buttonLayout1)
        mainLayout.addLayout(buttonLayout2)
        mainLayout.addWidget(self.recordList)

        self.setLayout(mainLayout)

        self.startButton.clicked.connect(self.startTimer)
        self.stopButton.clicked.connect(self.stopTimer)
        self.resetButton.clicked.connect(self.resetTimer)
        self.recordButton.clicked.connect(self.recordTime)
        self.clearRecordsButton.clicked.connect(self.clearRecords)

    def showTime(self):
        self.time = self.time.addMSecs(10)
        self.timeLabel.setText(self.time.toString('hh:mm:ss.zzz'))

    def startTimer(self):
        self.timer.start(10)
        self.startButton.setStyleSheet(self.startButton.styleSheet() + "background-color: #27ae60;")
        self.stopButton.setStyleSheet(self.stopButton.styleSheet().replace("background-color: #27ae60;", ""))

    def stopTimer(self):
        self.timer.stop()
        self.stopButton.setStyleSheet(self.stopButton.styleSheet() + "background-color: #c0392b;")
        self.startButton.setStyleSheet(self.startButton.styleSheet().replace("background-color: #27ae60;", ""))

    def resetTimer(self):
        self.timer.stop()
        self.time = QTime(0, 0)
        self.timeLabel.setText('00:00:00.000')
        self.startButton.setStyleSheet(self.startButton.styleSheet().replace("background-color: #27ae60;", ""))
        self.stopButton.setStyleSheet(self.stopButton.styleSheet().replace("background-color: #c0392b;", ""))

    def recordTime(self):
        currentTime = self.time.toString('hh:mm:ss.zzz')
        self.recordList.addItem(currentTime)

    def clearRecords(self):
        self.recordList.clear()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    kronometre = Kronometre()
    kronometre.show()
    sys.exit(app.exec_())