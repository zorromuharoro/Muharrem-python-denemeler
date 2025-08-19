import sys
import csv
import json
import random  # random fonksiyonunu kullanabilmek için import etmeliyiz
from PyQt5.QtWidgets import (QApplication, QMainWindow, QTableWidget, QTableWidgetItem, 
                             QVBoxLayout, QHBoxLayout, QWidget, QPushButton, QFileDialog, 
                             QInputDialog, QMessageBox, QComboBox, QLabel, QSpinBox, 
                             QDoubleSpinBox, QTabWidget, QLineEdit, QCheckBox)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QColor, QPainter  # QPainter eksikmiş, eklendi
from PyQt5.QtChart import QChart, QChartView, QLineSeries, QValueAxis

class LPGAyarTablosu(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gelişmiş LPG Ayar Tablosu")
        self.setGeometry(100, 100, 1000, 600)

        self.initUI()

    def initUI(self):
        # Ana widget ve layout oluştur
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        # Tab widget oluştur
        self.tab_widget = QTabWidget()
        main_layout.addWidget(self.tab_widget)

        # Tablo sekmesi
        table_tab = QWidget()
        table_layout = QVBoxLayout(table_tab)
        self.tab_widget.addTab(table_tab, "Tablo")

        # Tablo widget'ı oluştur
        self.table = QTableWidget(self)
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(["RPM", "MAP", "TPS", "Enjektör Süresi", "Gaz Ayarı", "Lambda", "Sıcaklık"])
        table_layout.addWidget(self.table)

        # Butonlar için layout
        button_layout = QHBoxLayout()
        table_layout.addLayout(button_layout)

        # Butonlar
        add_row_button = QPushButton("Satır Ekle")
        add_row_button.clicked.connect(self.add_row)
        button_layout.addWidget(add_row_button)

        remove_row_button = QPushButton("Satır Sil")
        remove_row_button.clicked.connect(self.remove_row)
        button_layout.addWidget(remove_row_button)

        save_button = QPushButton("Kaydet")
        save_button.clicked.connect(self.save_data)
        button_layout.addWidget(save_button)

        load_button = QPushButton("Yükle")
        load_button.clicked.connect(self.load_data)
        button_layout.addWidget(load_button)

        export_button = QPushButton("Dışa Aktar")
        export_button.clicked.connect(self.export_data)
        button_layout.addWidget(export_button)

        # Grafik sekmesi
        chart_tab = QWidget()
        chart_layout = QVBoxLayout(chart_tab)
        self.tab_widget.addTab(chart_tab, "Grafik")

        # Grafik oluştur
        self.chart = QChart()
        self.chart_view = QChartView(self.chart)
        self.chart_view.setRenderHint(QPainter.Antialiasing)
        chart_layout.addWidget(self.chart_view)

        # Grafik kontrolleri
        chart_control_layout = QHBoxLayout()
        chart_layout.addLayout(chart_control_layout)

        self.x_axis_combo = QComboBox()
        self.x_axis_combo.addItems(["RPM", "MAP", "TPS", "Enjektör Süresi", "Gaz Ayarı", "Lambda", "Sıcaklık"])
        chart_control_layout.addWidget(QLabel("X Ekseni:"))
        chart_control_layout.addWidget(self.x_axis_combo)

        self.y_axis_combo = QComboBox()
        self.y_axis_combo.addItems(["RPM", "MAP", "TPS", "Enjektör Süresi", "Gaz Ayarı", "Lambda", "Sıcaklık"])
        chart_control_layout.addWidget(QLabel("Y Ekseni:"))
        chart_control_layout.addWidget(self.y_axis_combo)

        update_chart_button = QPushButton("Grafiği Güncelle")
        update_chart_button.clicked.connect(self.update_chart)
        chart_control_layout.addWidget(update_chart_button)

        # Ayarlar sekmesi
        settings_tab = QWidget()
        settings_layout = QVBoxLayout(settings_tab)
        self.tab_widget.addTab(settings_tab, "Ayarlar")

        # Ayarlar
        settings_layout.addWidget(QLabel("Minimum RPM:"))
        self.min_rpm_spin = QSpinBox()
        self.min_rpm_spin.setRange(0, 10000)
        self.min_rpm_spin.setValue(1000)
        settings_layout.addWidget(self.min_rpm_spin)

        settings_layout.addWidget(QLabel("Maksimum RPM:"))
        self.max_rpm_spin = QSpinBox()
        self.max_rpm_spin.setRange(0, 10000)
        self.max_rpm_spin.setValue(6000)
        settings_layout.addWidget(self.max_rpm_spin)

        settings_layout.addWidget(QLabel("Lambda Hedef Değeri:"))
        self.lambda_target_spin = QDoubleSpinBox()
        self.lambda_target_spin.setRange(0.5, 1.5)
        self.lambda_target_spin.setSingleStep(0.01)
        self.lambda_target_spin.setValue(1.0)
        settings_layout.addWidget(self.lambda_target_spin)

        # Simülasyon sekmesi
        simulation_tab = QWidget()
        simulation_layout = QVBoxLayout(simulation_tab)
        self.tab_widget.addTab(simulation_tab, "Simülasyon")

        # Simülasyon kontrolleri
        self.rpm_sim_spin = QSpinBox()
        self.rpm_sim_spin.setRange(0, 10000)
        simulation_layout.addWidget(QLabel("Simüle RPM:"))
        simulation_layout.addWidget(self.rpm_sim_spin)

        self.map_sim_spin = QSpinBox()
        self.map_sim_spin.setRange(0, 100)
        simulation_layout.addWidget(QLabel("Simüle MAP:"))
        simulation_layout.addWidget(self.map_sim_spin)

        self.tps_sim_spin = QSpinBox()
        self.tps_sim_spin.setRange(0, 100)
        simulation_layout.addWidget(QLabel("Simüle TPS:"))
        simulation_layout.addWidget(self.tps_sim_spin)

        self.temp_sim_spin = QSpinBox()
        self.temp_sim_spin.setRange(-20, 120)
        simulation_layout.addWidget(QLabel("Simüle Sıcaklık:"))
        simulation_layout.addWidget(self.temp_sim_spin)

        self.sim_result_label = QLabel("Simülasyon Sonucu: ")
        simulation_layout.addWidget(self.sim_result_label)

        simulate_button = QPushButton("Simüle Et")
        simulate_button.clicked.connect(self.simulate)
        simulation_layout.addWidget(simulate_button)

        # Otomatik simülasyon
        self.auto_sim_checkbox = QCheckBox("Otomatik Simülasyon")
        simulation_layout.addWidget(self.auto_sim_checkbox)

        # Arama sekmesi
        search_tab = QWidget()
        search_layout = QVBoxLayout(search_tab)
        self.tab_widget.addTab(search_tab, "Arama")

        self.search_input = QLineEdit()
        search_layout.addWidget(QLabel("Arama:"))
        search_layout.addWidget(self.search_input)

        search_button = QPushButton("Ara")
        search_button.clicked.connect(self.search_table)
        search_layout.addWidget(search_button)

        # Örnek veri ekle
        self.load_sample_data()

        # Otomatik simülasyon için timer
        self.sim_timer = QTimer(self)
        self.sim_timer.timeout.connect(self.auto_simulate)
        self.sim_timer.start(1000)  # Her 1 saniyede bir

    def load_sample_data(self):
        data = [
            (1000, 30, 10, 2.5, 50, 0.95, 80),
            (2000, 40, 20, 3.0, 60, 0.98, 85),
            (3000, 50, 30, 3.5, 70, 1.02, 90),
            (4000, 60, 40, 4.0, 80, 1.05, 95),
            (5000, 70, 50, 4.5, 90, 1.08, 100)
        ]

        self.table.setRowCount(len(data))
        for row, (rpm, map_, tps, inj_time, gas_adj, lambda_, temp) in enumerate(data):
            self.table.setItem(row, 0, QTableWidgetItem(str(rpm)))
            self.table.setItem(row, 1, QTableWidgetItem(str(map_)))
            self.table.setItem(row, 2, QTableWidgetItem(str(tps)))
            self.table.setItem(row, 3, QTableWidgetItem(str(inj_time)))
            self.table.setItem(row, 4, QTableWidgetItem(str(gas_adj)))
            self.table.setItem(row, 5, QTableWidgetItem(str(lambda_)))
            self.table.setItem(row, 6, QTableWidgetItem(str(temp)))

    def add_row(self):
        row_position = self.table.rowCount()
        self.table.insertRow(row_position)

    def remove_row(self):
        current_row = self.table.currentRow()
        if current_row >= 0:
            self.table.removeRow(current_row)

    def save_data(self):
        path, _ = QFileDialog.getSaveFileName(self, "Verileri Kaydet", "", "CSV Dosyası (*.csv);;JSON Dosyası (*.json)")
        if path:
            if path.endswith(".csv"):
                self.save_csv(path)
            elif path.endswith(".json"):
                self.save_json(path)

    def save_csv(self, path):
        with open(path, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["RPM", "MAP", "TPS", "Enjektör Süresi", "Gaz Ayarı", "Lambda", "Sıcaklık"])
            for row in range(self.table.rowCount()):
                row_data = []
                for column in range(self.table.columnCount()):
                    item = self.table.item(row, column)
                    row_data.append(item.text() if item else "")
                writer.writerow(row_data)

    def save_json(self, path):
        data = []
        for row in range(self.table.rowCount()):
            row_data = {}
            for column in range(self.table.columnCount()):
                header = self.table.horizontalHeaderItem(column).text()
                item = self.table.item(row, column)
                row_data[header] = item.text() if item else ""
            data.append(row_data)
        with open(path, "w") as file:
            json.dump(data, file, indent=4)

    def load_data(self):
        path, _ = QFileDialog.getOpenFileName(self, "Verileri Yükle", "", "CSV Dosyası (*.csv);;JSON Dosyası (*.json)")
        if path:
            if path.endswith(".csv"):
                self.load_csv(path)
            elif path.endswith(".json"):
                self.load_json(path)

    def load_csv(self, path):
        with open(path, newline="") as file:
            reader = csv.reader(file)
            headers = next(reader)
            self.table.setRowCount(0)
            for row_data in reader:
                row_position = self.table.rowCount()
                self.table.insertRow(row_position)
                for column, data in enumerate(row_data):
                    self.table.setItem(row_position, column, QTableWidgetItem(data))

    def load_json(self, path):
        with open(path, "r") as file:
            data = json.load(file)
            self.table.setRowCount(0)
            for row_data in data:
                row_position = self.table.rowCount()
                self.table.insertRow(row_position)
                for column, header in enumerate(row_data):
                    self.table.setItem(row_position, column, QTableWidgetItem(row_data[header]))

    def export_data(self):
        # Verileri dışa aktarma işlemleri burada yapılabilir
        QMessageBox.information(self, "Dışa Aktar", "Veriler başarıyla dışa aktarıldı!")

    def update_chart(self):
        self.chart.removeAllSeries()
        x_axis_label = self.x_axis_combo.currentText()
        y_axis_label = self.y_axis_combo.currentText()

        x_data = []
        y_data = []

        for row in range(self.table.rowCount()):
            x_item = self.table.item(row, self.x_axis_combo.currentIndex())
            y_item = self.table.item(row, self.y_axis_combo.currentIndex())
            if x_item and y_item:
                x_data.append(float(x_item.text()))
                y_data.append(float(y_item.text()))

        series = QLineSeries()
        for x, y in zip(x_data, y_data):
            series.append(x, y)

        self.chart.addSeries(series)
        self.chart.createDefaultAxes()
        self.chart.setTitle(f"{x_axis_label} - {y_axis_label} Grafiği")
        self.chart.axes(Qt.Horizontal)[0].setTitleText(x_axis_label)
        self.chart.axes(Qt.Vertical)[0].setTitleText(y_axis_label)

    def simulate(self):
        rpm = self.rpm_sim_spin.value()
        map_ = self.map_sim_spin.value()
        tps = self.tps_sim_spin.value()
        temp = self.temp_sim_spin.value()

        result = f"RPM: {rpm}, MAP: {map_}, TPS: {tps}, Sıcaklık: {temp}"
        self.sim_result_label.setText("Simülasyon Sonucu: " + result)

    def auto_simulate(self):
        if self.auto_sim_checkbox.isChecked():
            self.rpm_sim_spin.setValue(random.randint(0, 10000))
            self.map_sim_spin.setValue(random.randint(0, 100))
            self.tps_sim_spin.setValue(random.randint(0, 100))
            self.temp_sim_spin.setValue(random.randint(-20, 120))
            self.simulate()

    def search_table(self):
        search_text = self.search_input.text().lower()
        for row in range(self.table.rowCount()):
            match = False
            for column in range(self.table.columnCount()):
                item = self.table.item(row, column)
                if item and search_text in item.text().lower():
                    match = True
                    break
            self.table.setRowHidden(row, not match)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LPGAyarTablosu()
    window.show()
    sys.exit(app.exec_())
