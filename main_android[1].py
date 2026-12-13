import webbrowser
from urllib.parse import quote_plus
from kivy.app import App
from kivy.lang import Builder
from kivy.core.window import Window

KV = """
BoxLayout:
    orientation: "vertical"
    padding: "16dp"
    spacing: "10dp"
    canvas.before:
        Color:
            rgba: 0.06, 0.09, 0.15, 1
        Rectangle:
            pos: self.pos
            size: self.size
    Label:
        text: "OSINT EXPLORER 2.0"
        font_size: "23sp"
        bold: True
        color: 0.45, 0.65, 1, 1
        size_hint_y: None
        height: "44dp"
    Label:
        text: "Только публичные сведения и данные, предоставленные с разрешения"
        color: 0.72, 0.78, 0.87, 1
        text_size: self.width, None
        size_hint_y: None
        height: "48dp"
    TextInput:
        id: query
        hint_text: "Публичное имя или никнейм"
        multiline: False
        size_hint_y: None
        height: "48dp"
    Spinner:
        id: category
        text: "Общие публичные упоминания"
        values: ["Общие публичные упоминания", "Публичные профили LinkedIn", "Публичные профили GitHub", "Публичные сведения об образовании", "Публичные сведения о работе", "Публичные фотографии"]
        size_hint_y: None
        height: "48dp"
    Button:
        text: "Искать в браузере"
        size_hint_y: None
        height: "48dp"
        on_release: app.search(query.text, category.text)
    TextInput:
        id: place
        hint_text: "Публично указанный город или регион (не адрес)"
        multiline: False
        size_hint_y: None
        height: "48dp"
    Button:
        text: "Открыть место на карте"
        size_hint_y: None
        height: "48dp"
        on_release: app.open_map(place.text)
    Label:
        text: "Не определяет скрытую геолокацию, не ищет закрытые фото и не использует утечки. Не вводи домашние адреса, пароли или приватные контакты."
        color: 0.72, 0.78, 0.87, 1
        text_size: self.width, None
        halign: "left"
        valign: "top"
"""

class Explorer(App):
    def build(self):
        Window.clearcolor = (0.06, 0.09, 0.15, 1)
        return Builder.load_string(KV)

    def search(self, term, category):
        term = term.strip()
        if not term or len(term) > 160:
            return
        suffixes = {
            "Общие публичные упоминания": "",
            "Публичные профили LinkedIn": " site:linkedin.com/in",
            "Публичные профили GitHub": " site:github.com",
            "Публичные сведения об образовании": " education university",
            "Публичные сведения о работе": " career employment",
            "Публичные фотографии": " public profile photo",
        }
        q = '"' + term + '"' + suffixes.get(category, "")
        if category == "Публичные фотографии":
            url = "https://www.google.com/search?tbm=isch&q=" + quote_plus('"' + term + '" public profile')
        else:
            url = "https://www.google.com/search?q=" + quote_plus(q)
        webbrowser.open(url)

    def open_map(self, place):
        place = place.strip()
        if not place or len(place) > 120:
            return
        webbrowser.open("https://www.openstreetmap.org/search?query=" + quote_plus(place))

if __name__ == "__main__":
    Explorer().run()
