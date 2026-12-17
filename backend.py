import DB
from PyQt5 import QtWidgets
from matplotlib.ticker import FixedLocator
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

def update_plot(name):
        try:
            data = DB.load_data()
            if not data:
                print("Нет данных в таблице test")
                return

            timestamps = [row[0] for row in data]
            values = [row[1] for row in data]
            name.figure.clear()
            ax = name.figure.add_subplot(111)
            ax.plot(range(len(values)), values, 'red', label='Значения')
            ax.xaxis.set_major_locator(FixedLocator([0, len(values) - 1]))
            ax.set_xticklabels([str(timestamps[0]), str(timestamps[-1])])
            ax.set_title(f'Тренд значений из таблицы test (обновлено: {timestamps[-1]})')
            ax.set_xlabel('Время')
            ax.set_ylabel('Значение')
            ax.grid(True)
            ax.legend()
            name.canvas.draw()
        except Exception as e:
            print(f"Ошибка при загрузке данных: {e}")
            QtWidgets.QMessageBox.critical(name, "Ошибка", f"Не удалось загрузить данные: {e}")


def start_auto_update(name):
    """Запуск автоматического обновления"""
    name.update_timer.start(name.update_interval)
    name.statusBar().showMessage(f"Автообновление запущено (интервал: {name.update_interval / 1000} сек)")

def stop_auto_update(name):
    """Остановка автоматического обновления"""
    name.update_timer.stop()
    name.statusBar().showMessage("Автообновление остановлено")

def manual_update(name):
    """Ручное обновление данных"""
    name.plot_widget.update_plot()
    name.statusBar().showMessage("Данные обновлены вручную")