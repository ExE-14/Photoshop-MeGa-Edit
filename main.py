"""
MeGa/Edit Editor
Функции:
- Выбор папки с изображениями
- Просмотр и применение фильтров
- Сохранение по требованию
- Откат к оригиналу
"""
# =============================================
# ИМПОРТ И ИНИЦИАЛИЗАЦИЯ
# =============================================
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QListWidget, QHBoxLayout, QVBoxLayout, QMessageBox, QFileDialog
from PyQt5.QtGui import QIcon, QPalette, QColor, QPixmap, QImage
from PyQt5.QtCore import Qt, QThread, pyqtSignal
from PIL import Image, ImageFilter
import os



# =============================================
# НАСТРОЙКА ГРАФИЧЕСКОГО ИНТЕРФЕЙСА
# =============================================

app = QApplication([])
win = QWidget()
win.resize(1200, 810)
win.setWindowIcon(QIcon('avatar.ico'))
win.setWindowTitle('MeGa/Edit')
win.setFixedSize(1200, 810)
# масштабирование окна
win.setStyleSheet("""
        QMainWindow {
            background-color: #4e4d4d;
        }
        QPushButton {
            background-color: #777777;
            color: yellow;
            border: 1px solid gray;
            border-radius: 5px;
            padding: 5px;
            font-size: 14px;
        }
        QPushButton:hover {
            background-color: #777777;  /* Цвет фона кнопки */
            color: yellow;  /* Цвет текста кнопки */
            border: 3px solid #4EE590;  /* Граница кнопки */
            border-radius: 5px;  /* Закругленные углы */
            padding: 5px;  /* Отступ внутри кнопки */
            font-size: 13px;  /* Размер шрифта */
        }
        QPushButton:pressed {
            background-color: BLACK;  /* Цвет фона кнопки при нажатии */
            border: 1px solid gray;  /* Граница кнопки */
            border-radius: 5px;  /* Закругленные углы */
            padding: 5px;  /* Отступ внутри кнопки */
            font-size: 13px;  /* Размер шрифта */
        }
        QLabel {
            color: yellow;
            background-color: #777777;
            border: 1px solid gray;
            border-radius: 5px;
            padding: 5px;
            font-size: 14px;
        }
        QListWidget {
            background-color: #777777;
            color: yellow;
            border: 1px solid gray;
            border-radius: 4px;
            padding: 5px;
            font-size: 13px;
        }
        QListWidget
    """)


palette = app.palette()
palette.setColor(QPalette.Window, QColor("#777777"))  # Тёмный фон
app.setPalette(palette)
app.setStyleSheet("QWidget { background-color: #4e4d4d; }")

# Основные элементы интерфейса
label_text = QLabel('Изображение')
label_text2 = QLabel('MeGa/Edit\nby \vEXE14')

label_text.setAlignment(Qt.AlignCenter)
label_text2.setAlignment(Qt.AlignCenter)

label_text2.setStyleSheet("""
    QLabel {
        color: yellow;
        font-size: 22px;
        font-weight: bold;
        font-family: Arial, sans-serif;
        background-color: #777777;
    }
""")

label_image = QLabel()
label_image.setAlignment(Qt.AlignCenter)
# Объединяем стили в один вызов:
label_image.setStyleSheet("color: yellow; background-color: #777777; border: 2px solid gray;")

# Кнопки
btn_info = QPushButton('Информация')
btn_dir = QPushButton('Выбрать папку')
btn_dir.setStyleSheet("color: yellow; background-color: #777777;")
btn_info.setStyleSheet("color: yellow; background-color: #777777;")
list_widget = QListWidget()
list_widget.setFixedSize(200, 600)
list_widget.setStyleSheet("""
    QListWidget {
        color: yellow;  /* Цвет текста */
    }
""")

# Кнопки управления
btn_controls = {
    'left': QPushButton('Влево'),
    'flip': QPushButton('Зеркально'),
    'sharp': QPushButton('Резкость'),
    'bw': QPushButton('Ч/Б'),
    'blur': QPushButton('Размыть'),
    'contour': QPushButton('Контур'),
    'smooth': QPushButton('Сгладить'),
    'detail': QPushButton('подчеркнуть детали'),
    'emboss': QPushButton('Выделялка'),
    'apply': QPushButton('Применить изменения'),
    'revert': QPushButton('Вернуть оригинал'),
    'undo': QPushButton('Отменить'),
    'redo': QPushButton('Повторить'),
    'right': QPushButton('Вправо'),
}
# Настройка стилей для кнопок
btn_controls['left'].setStyleSheet("color: yellow; background-color: #777777;")
btn_controls['right'].setStyleSheet("color: yellow; background-color: #777777;")
btn_controls['flip'].setStyleSheet("color: yellow; background-color: #777777;")
btn_controls['sharp'].setStyleSheet("color: yellow; background-color: #777777;")
btn_controls['bw'].setStyleSheet("color: yellow; background-color: #777777;")
btn_controls['blur'].setStyleSheet("color: yellow; background-color: #777777;")
btn_controls['contour'].setStyleSheet("color: yellow; background-color: #777777;")
btn_controls['smooth'].setStyleSheet("color: yellow; background-color: #777777;")
btn_controls['detail'].setStyleSheet("color: yellow; background-color: #777777;")
btn_controls['emboss'].setStyleSheet("color: yellow; background-color: #777777;")
btn_controls['apply'].setStyleSheet("color: yellow; background-color: #777777;")
btn_controls['revert'].setStyleSheet("color: yellow; background-color: #777777;")
btn_controls['undo'].setStyleSheet("color: yellow; background-color: #777777;")
btn_controls['redo'].setStyleSheet("color: yellow; background-color: #777777;")

# Расположение элементов
main_layout = QHBoxLayout()
left_panel = QVBoxLayout()
right_panel = QVBoxLayout()

# Сборка интерфейса
left_panel.addWidget(btn_dir)
left_panel.addWidget(list_widget)
left_panel.addWidget(btn_info)

# Группировка кнопок фильтров
filter_buttons_row1 = QHBoxLayout()
filter_buttons_row1.addWidget(btn_controls['left'])
filter_buttons_row1.addWidget(btn_controls['right'])
filter_buttons_row1.addWidget(btn_controls['flip'])
filter_buttons_row1.addWidget(btn_controls['sharp'])
filter_buttons_row1.addWidget(btn_controls['emboss'])

filter_buttons_row2 = QHBoxLayout()
filter_buttons_row2.addWidget(btn_controls['bw'])
filter_buttons_row2.addWidget(btn_controls['blur'])
filter_buttons_row2.addWidget(btn_controls['contour'])
filter_buttons_row2.addWidget(btn_controls['smooth'])
filter_buttons_row2.addWidget(btn_controls['detail'])

control_buttons_row = QHBoxLayout()
control_buttons_row.addWidget(btn_controls['apply'])
control_buttons_row.addWidget(btn_controls['revert'])
control_buttons_row.addWidget(btn_controls['undo'])
control_buttons_row.addWidget(btn_controls['redo'])

text_row = QHBoxLayout()
text_row.addWidget(label_text2)

right_panel.addWidget(label_text)
left_panel.addWidget(label_text2)
right_panel.addWidget(label_image, 95)
right_panel.addLayout(filter_buttons_row1)
right_panel.addLayout(filter_buttons_row2)
right_panel.addLayout(control_buttons_row)

main_layout.addLayout(left_panel, 20)
main_layout.addLayout(right_panel, 80)

win.setLayout(main_layout)

# =============================================
# ОБРАБОТЧИК ИЗОБРАЖЕНИЙ
# =============================================
class ImageProcessor:
    def __init__(self):
        self.current_image = None  # Текущее рабочее изображение
        self.original_path = None  # Путь к оригинальному файлу
        self.work_dir = ''  # Рабочая директория
        self.save_dir = 'Modified'  # Директория для сохранения
        self.history = []  # История изменений
        self.undo_stack = []  # Стек для отмененных изменений
        self.img_thread = None  # Ссылка на поток загрузки изображения
        self.folder_thread = None  # Ссылка на поток получения списка файлов

    def load_image(self, directory, filename):
        """Асинхронная загрузка оригинального изображения из файла с использованием QThread"""
        self.work_dir = directory
        self.original_path = os.path.join(directory, filename)
        # Запускаем QThread для загрузки изображения
        self.img_thread = ImageProcessingThread(self.original_path)
        self.img_thread.processed.connect(self.on_image_loaded)
        self.img_thread.start()

    def on_image_loaded(self, image):
        """Слот, вызываемый после загрузки изображения в потоке"""
        self.current_image = image
        self.history = []  # Очищаем историю при загрузке нового изображения
        self.undo_stack = []  # Очищаем стек отмененных изменений
        self._update_display()

    def save_modified(self):
        """Сохранение модифицированной версии в папку Modified"""
        if not self.current_image:
            return

        save_path = os.path.join(self.work_dir, self.save_dir)
        if not os.path.exists(save_path):
            os.makedirs(save_path)

        output_path = os.path.join(save_path, os.path.basename(self.original_path))
        self.current_image.save(output_path)
        self._update_display(output_path)

    def revert(self):
        """Восстановление оригинального изображения"""
        if self.original_path and os.path.exists(self.original_path):
            # Синхронная загрузка оригинального изображения (можно заменить на асинхронную, если требуется)
            self.current_image = Image.open(self.original_path)
            self._update_display()

    def apply_filter(self, filter_func):
        """Общая функция для применения фильтров"""
        if self.current_image:
            # Сохраняем текущее состояние в историю
            self.history.append(self.current_image.copy())
            # Очищаем стек redo при новом изменении
            self.undo_stack.clear()
            # Применяем фильтр
            self.current_image = filter_func(self.current_image)
            self._update_display()

    def undo(self):
        """Отмена последнего изменения"""
        if self.history:
            # Перемещаем текущее состояние в стек redo
            self.undo_stack.append(self.current_image)
            # Восстанавливаем предыдущее состояние из истории
            self.current_image = self.history.pop()
            self._update_display()

    def redo(self):
        """Повтор последнего действия"""
        if self.undo_stack:
            # Перемещаем текущее состояние в историю
            self.history.append(self.current_image)
            # Восстанавливаем отмененное состояние из стека redo
            self.current_image = self.undo_stack.pop()
            self._update_display()

    def _update_display(self, image_path=None):
        """Обновление отображения изображения"""
        if image_path:
            pixmap = QPixmap(image_path)
            label_image.setPixmap(pixmap)
        else:
            # Конвертация PIL.Image в QPixmap
            img = self.current_image.convert("RGBA")
            data = img.tobytes("raw", "RGBA")
            q_img = QImage(data, img.size[0], img.size[1], QImage.Format_RGBA8888)
            pixmap = QPixmap.fromImage(q_img)

        # Масштабирование с сохранением пропорций
        pixmap = pixmap.scaled(
            label_image.width(),
            label_image.height(),
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )
        label_image.setPixmap(pixmap)

#============================================
# КЛАССЫ ДЛЯ МНОГОПОТОЧНОСТИ С ИСПОЛЬЗОВАНИЕМ QTHREAD
#============================================
class ImageProcessingThread(QThread):
    # Сигнал для передачи обработанного изображения
    processed = pyqtSignal(object)

    def __init__(self, image_path):
        super().__init__()
        self.image_path = image_path

    def run(self):
        print(f"Запущен QThread: {self.currentThread().objectName()}")
        # Загружаем изображение без преобразования в чёрно-белое
        image = Image.open(self.image_path)
        self.processed.emit(image)


class FolderContentsThread(QThread):
    # Сигнал для передачи списка файлов
    processed = pyqtSignal(object)

    def __init__(self, directory):
        super().__init__()
        self.directory = directory

    def run(self):
        print(f"Запущен QThread: {self.currentThread().objectName()}")
        self.processed.emit(os.listdir(self.directory))

#============================================
# ОБРАБОТЧИКИ СОБЫТИЙ И ФУНКЦИОНАЛ
#============================================
processor = ImageProcessor()

def show_info():
    """Отображение информации о приложении"""
    info_window = QMessageBox()
    info_window.setWindowTitle("info")
    info_window.setText("MeGa/Edit v1.2\n\nCreated by \vEXE14\n\n©2025\n\nAll rights reserved.\n\nhttps://github.com/ExE-14\n\nDescription:\nMeGa/Edit is an image editor that allows you to apply filters, save modifications, and revert to the original image.\n\nFeatures:\nSelect a folder with images\nView images\nApply filters and effects\nSave modified images\nRevert to the original file\nUndo and redo changes\n\nHow to Use the Application:\n1. Opening an Image\nClick the (Select Folder) button.\nChoose a folder containing images.\nSelect an image from the list for editing.\n\n2. Applying Effects\nUse the following buttons to process the image:\n\n(Left) / (Right) – Rotate the image.\n(Flip) – Mirror the image horizontally.\n(Sharpen) – Enhance sharpness.\n(B/W) – Convert to black and white.\n(Blur) – Apply a blur effect.\n(Contour) – Highlight contours.\n(Smooth) – Soften rough edges.\n(Enhance Details) – Sharpen fine details.\n(Emboss) – Apply an emboss effect.\n\n3. Managing Changes\n(Apply Changes) – Save the edited image in the Modified folder.\n(Revert to Original) – Reset all changes.\n(Undo) – Revert the last action.\n(Redo) - restores the undone action\n\n4. Additional Information\nThe (information) button opens a window with details about the application.\nSupported image formats: JPG, JPEG, PNG, GIF, BMP, TIFF, TIF, WEB")
    info_window.setStyleSheet("""
        QMessageBox {
            background-color: #4e4d4d;  /* Цвет фона */
            border: 1px solid #FFFFFF;  /* Граница окна */
            text-position: 11px;  /* Отступ текста */
        }
        QMessageBox QLabel {
            color: yellow;  /* Цвет текста */
            font-size: 14px;  /* Размер шрифта */
            font-weight: bold;  /* Жирный шрифт */
            font-family: Arial, sans-serif;  /* Шрифт */
            text-align: center;  /* Выравнивание текста */
            padding: 5px;  /* Отступ внутри окна */
        }
        QMessageBox QPushButton {
            background-color: #777777;  /* Цвет фона кнопки */
            color: yellow;  /* Цвет текста кнопки */
            border: 3px solid #FFFFFF;  /* Граница кнопки */
            border-radius: 5px;  /* Закругленные углы */
            padding: 5px;  /* Отступ внутри кнопки */
            font-size: 13px;  /* Размер шрифта */
        }
        QMessageBox QPushButton:hover {
            background-color: yellow;  /* Цвет фона кнопки при наведении */
            color: #000000;  /* Цвет текста кнопки при наведении */            
        }
        QMessageBox QPushButton:pressed {
            background-color: red;  /* Цвет фона кнопки при нажатии */
            color: #FFFFFF;  /* Цвет текста кнопки при нажатии */
        }
    """)
    info_window.setStandardButtons(QMessageBox.Ok)
    info_window.exec_()

def show_folder_contents():
    """Отображение содержимого выбранной папки"""
    directory = QFileDialog.getExistingDirectory()
    if directory:
        processor.work_dir = directory
        # Используем QThread для получения списка файлов
        processor.folder_thread = FolderContentsThread(directory)
        processor.folder_thread.processed.connect(lambda files: update_file_list(files, directory))
        processor.folder_thread.start()

def update_file_list(files, directory):
    list_widget.clear()
    extensions = ('.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.tif', '.webp')
    valid_files = [f for f in files if f.lower().endswith(extensions)]
    list_widget.addItems(valid_files)
    list_widget.setFixedSize(200, 600)
    list_widget.setStyleSheet("""
        QListWidget {
            background-color: #404040;  /* Цвет фона */
            border: 1px solid #FFFFFF;  /* Граница окна */
            text-position: 11px;  /* Отступ текста */
            font-size: 14px;  /* Размер шрифта */
            font-weight: bold;  /* Жирный шрифт */
            font-family: Arial, sans-serif;  /* Шрифт */
            text-align: center;  /* Выравнивание текста */
            padding: 5px;  /* Отступ внутри окна */
            color: red;
        }
    """)
    label_text.setStyleSheet("""
        QLabel {
            color: red;  /* Цвет текста */
            font-size: 16px;  /* Размер шрифта */
            font-weight: bold;  /* Жирный шрифт */
            font-family: Arial, sans-serif;  /* Шрифт */
            text-align: center;  /* Выравнивание текста */
            padding: 5px;  /* Отступ внутри окна */
            background-color: #404040;  /* Цвет фона */
        }
    """)
    label_text2.setStyleSheet("""
        QLabel {
            color: red;  /* Цвет текста */
            font-size: 22px;  /* Размер шрифта */
            font-weight: bold;  /* Жирный шрифт */
            font-family: Arial, sans-serif;  /* Шрифт */
            text-align: center;  /* Выравнивание текста */
            background-color: #404040;  /* Цвет фона */
        }
    """)
    btn_dir.setStyleSheet("""
        QPushButton {
            background-color: #404040;  /* Цвет фона */
            color: red;  /* Цвет текста */
            border: 3px solid #FFFFFF;  /* Граница кнопки */
            border-radius: 5px;  /* Закругленные углы */
            padding: 5px;  /* Отступ внутри кнопки */
            font-size: 13px;  /* Размер шрифта */
        }
        QPushButton:hover {
            background-color: #98343B;  /* Цвет фона кнопки при наведении */
            color: #000000;  /* Цвет текста кнопки при наведении */
            padding: 3px;  /* Отступ внутри кнопки */
            border: 3px solid #4EE590;  /* Граница кнопки */
            border-radius: 5px;  /* Закругленные углы */
            font-size: 11px;  /* Размер шрифта */
        }
        QPushButton:pressed {
            background-color: #404040;  /* Цвет фона кнопки при нажатии */
            border: 1px solid gray;  /* Граница кнопки */
            border-radius: 5px;  /* Закругленные углы */
            padding: 5px;  /* Отступ внутри кнопки */
            font-size: 13px;  /* Размер шрифта */
            color: red;  /* Цвет текста кнопки при нажатии */
        }
    """)
    btn_info.setStyleSheet("""
        QPushButton {
            background-color: #404040;  /* Цвет фона */
            color: red;  /* Цвет текста */
            border: 3px solid #FFFFFF;  /* Граница кнопки */
            border-radius: 5px;  /* Закругленные углы */
            padding: 5px;  /* Отступ внутри кнопки */
            font-size: 13px;  /* Размер шрифта */
        }
        QPushButton:hover {
            background-color: #98343B;  /* Цвет фона кнопки при наведении */
            color: #000000;  /* Цвет текста кнопки при наведении */
            padding: 3px;  /* Отступ внутри кнопки */
            border: 3px solid #4EE590;  /* Граница кнопки */
            border-radius: 5px;  /* Закругленные углы */
            font-size: 11px;  /* Размер шрифта */
        }
        QPushButton:pressed {
            background-color: #404040;  /* Цвет фона кнопки при нажатии */
            border: 1px solid gray;  /* Граница кнопки */
            border-radius: 5px;  /* Закругленные углы */
            padding: 5px;  /* Отступ внутри кнопки */
            font-size: 13px;  /* Размер шрифта */
            color: red;  /* Цвет текста кнопки при нажатии */
        }
    """)

def show_selected_image():
    """Отображение выбранного изображения"""
    if list_widget.currentRow() >= 0:
        filename = list_widget.currentItem().text()
        processor.load_image(processor.work_dir, filename)

# Настройка соединений
btn_dir.clicked.connect(show_folder_contents)
btn_info.clicked.connect(lambda: show_info())
list_widget.currentRowChanged.connect(show_selected_image)

# Подключение кнопок фильтров
btn_controls['left'].clicked.connect(lambda: processor.apply_filter(
    lambda img: img.transpose(Image.ROTATE_90)))
btn_controls['right'].clicked.connect(lambda: processor.apply_filter(
    lambda img: img.transpose(Image.ROTATE_270)))
btn_controls['flip'].clicked.connect(lambda: processor.apply_filter(
    lambda img: img.transpose(Image.FLIP_LEFT_RIGHT)))
btn_controls['sharp'].clicked.connect(lambda: processor.apply_filter(
    lambda img: img.filter(ImageFilter.SHARPEN)))
btn_controls['bw'].clicked.connect(lambda: processor.apply_filter(
    lambda img: img.convert('L')))
btn_controls['blur'].clicked.connect(lambda: processor.apply_filter(
    lambda img: img.filter(ImageFilter.BLUR)))
btn_controls['contour'].clicked.connect(lambda: processor.apply_filter(
    lambda img: img.filter(ImageFilter.CONTOUR)))
btn_controls['smooth'].clicked.connect(lambda: processor.apply_filter(
    lambda img: img.filter(ImageFilter.SMOOTH)))
btn_controls['detail'].clicked.connect(lambda: processor.apply_filter(
    lambda img: img.filter(ImageFilter.DETAIL)))
btn_controls['emboss'].clicked.connect(lambda: processor.apply_filter(
    lambda img: img.filter(ImageFilter.EMBOSS)))

# Подключение кнопок управления
btn_controls['apply'].clicked.connect(processor.save_modified)
btn_controls['revert'].clicked.connect(processor.revert)
btn_controls['undo'].clicked.connect(processor.undo)
btn_controls['redo'].clicked.connect(processor.redo)

# =============================================
# ЗАПУСК РЕДАКТОРА
# =============================================
win.show()
app.exec_()
