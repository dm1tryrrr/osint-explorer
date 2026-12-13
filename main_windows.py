import sys, urllib.parse, webbrowser
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QComboBox, QTextEdit, QMessageBox, QFrame
)

def google_url(query):
    return "https://www.google.com/search?q=" + urllib.parse.quote_plus(query)

class App(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("OSINT Explorer 2.0 — публичные сведения")
        self.resize(960, 760)
        self.setStyleSheet("""
            QWidget { background:#101827; color:#e7edf7; font-size:14px; }
            QLineEdit, QComboBox, QTextEdit {
                background:#1b293d; border:1px solid #34465f; border-radius:8px;
                padding:9px; color:#f4f7fb;
            }
            QPushButton { background:#2563eb; border:0; border-radius:8px;
                padding:11px 14px; color:white; font-weight:600; }
            QPushButton:hover { background:#3978f5; }
            QLabel#muted { color:#9fb0c8; }
            QFrame#panel { background:#172338; border:1px solid #2b3c55; border-radius:12px; }
        """)
        root = QWidget()
        lay = QVBoxLayout(root)
        lay.setContentsMargins(26,22,26,22)
        lay.setSpacing(12)

        heading = QLabel("OSINT EXPLORER 2.0")
        heading.setStyleSheet("font-size:27px;font-weight:800;color:#75a7ff;")
        lay.addWidget(heading)
        sub = QLabel("Инструмент для работы с добровольно опубликованными и предоставленными с разрешения сведениями")
        sub.setObjectName("muted")
        sub.setWordWrap(True)
        lay.addWidget(sub)

        panel = QFrame(); panel.setObjectName("panel")
        p = QVBoxLayout(panel); p.setContentsMargins(18,18,18,18); p.setSpacing(10)
        p.addWidget(QLabel("Публичное имя или никнейм"))
        self.name = QLineEdit(); self.name.setPlaceholderText("Например: имя фамилия или публичный ник")
        p.addWidget(self.name)
        p.addWidget(QLabel("Тип поиска"))
        self.kind = QComboBox()
        self.kind.addItems(["Общие публичные упоминания", "Публичные профили LinkedIn",
                            "Публичные профили GitHub", "Публичные сведения об образовании",
                            "Публичные сведения о работе", "Публичные фотографии"])
        p.addWidget(self.kind)
        row = QHBoxLayout()
        b = QPushButton("Искать в браузере"); b.clicked.connect(self.search)
        row.addWidget(b)
        p.addLayout(row)
        lay.addWidget(panel)

        panel2 = QFrame(); panel2.setObjectName("panel")
        p2 = QVBoxLayout(panel2); p2.setContentsMargins(18,18,18,18); p2.setSpacing(9)
        p2.addWidget(QLabel("Место, которое человек сам указал публично или сообщил с разрешения"))
        self.place = QLineEdit(); self.place.setPlaceholderText("Город или регион — не домашний адрес")
        p2.addWidget(self.place)
        bmap = QPushButton("Открыть место на карте"); bmap.clicked.connect(self.open_map)
        p2.addWidget(bmap)
        p2.addWidget(QLabel("Заметки / ссылки, предоставленные с разрешения"))
        self.notes = QTextEdit(); self.notes.setPlaceholderText("Добавь ссылки на публичные биографии, резюме или материалы, которыми можно пользоваться...")
        self.notes.setMaximumHeight(100)
        p2.addWidget(self.notes)
        lay.addWidget(panel2)

        info = QLabel("Ограничения: приложение не определяет скрытую геолокацию, не извлекает EXIF-координаты, не ищет закрытые фотографии и не использует утечки. Фото-поиск открывает только обычный поиск публичных изображений; проверяй права и контекст.")
        info.setObjectName("muted"); info.setWordWrap(True)
        lay.addWidget(info)
        self.setCentralWidget(root)

    def search(self):
        term = self.name.text().strip()
        if not term:
            QMessageBox.information(self, "Нужен запрос", "Введи публичное имя или никнейм.")
            return
        if len(term) > 160:
            QMessageBox.warning(self, "Слишком длинно", "Сократи запрос до 160 символов.")
            return
        suffix = {
            "Общие публичные упоминания": "",
            "Публичные профили LinkedIn": " site:linkedin.com/in",
            "Публичные профили GitHub": " site:github.com",
            "Публичные сведения об образовании": " education university",
            "Публичные сведения о работе": " career employment",
            "Публичные фотографии": " public profile photo",
        }[self.kind.currentText()]
        url = google_url('"' + term + '"' + suffix)
        if self.kind.currentText() == "Публичные фотографии":
            url = "https://www.google.com/search?tbm=isch&q=" + urllib.parse.quote_plus('"' + term + '" public profile')
        webbrowser.open(url)

    def open_map(self):
        place = self.place.text().strip()
        if not place:
            QMessageBox.information(self, "Нужно место", "Укажи город или регион, который человек сам сделал публичным или сообщил с разрешения.")
            return
        if len(place) > 120:
            QMessageBox.warning(self, "Слишком длинно", "Укажи только город или регион.")
            return
        webbrowser.open("https://www.openstreetmap.org/search?query=" + urllib.parse.quote_plus(place))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = App(); w.show()
    sys.exit(app.exec())
