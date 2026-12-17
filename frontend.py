from matplotlib.figure import Figure
from PyQt5 import QtWidgets, QtCore
from PyQt5.QtWidgets import QMainWindow, QVBoxLayout, QWidget, QHBoxLayout, QPushButton
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.ticker import FixedLocator
import DB
import backend
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("График термопары")
        self.setGeometry(100, 100, 800, 600)
        # Создаем главный виджет и layout(последовательность и расположение кнопок)
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        # Создаем панель управления
        control_panel = QWidget()
        control_layout = QHBoxLayout(control_panel)
        # Кнопки управления
        self.start_button = QPushButton("Старт автообновления")
        self.stop_button = QPushButton("Стоп автообновления")
        self.update_button = QPushButton("Обновить вручную")

        self.start_button.clicked.connect(lambda: backend.start_auto_update(self))
        self.stop_button.clicked.connect(lambda: backend.stop_auto_update(self))
        self.update_button.clicked.connect(lambda: backend.manual_update(self))

        control_layout.addWidget(self.start_button)
        control_layout.addWidget(self.stop_button)
        control_layout.addWidget(self.update_button)

        # Добавляем панель управления в основной layout
        main_layout.addWidget(control_panel)

        # Создаем виджет для отображения графика
        self.plot_widget = PlotWidget(self)
        main_layout.addWidget(self.plot_widget)

        # Настройка таймера для автообновления
        self.update_timer = QtCore.QTimer()
        self.update_timer.timeout.connect(self.plot_widget.update_plot)

        # Интервал обновления в миллисекундах
        self.update_interval = 1000

        # Загружаем данные при старте
        backend.update_plot(self.plot_widget)


class PlotWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.figure = Figure()
        self.canvas = FigureCanvas(self.figure)
        layout = QVBoxLayout()
        layout.addWidget(self.canvas)
        self.setLayout(layout)
    
    def update_plot(self):
        backend.update_plot(self)
