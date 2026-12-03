import kivy
kivy.require('2.1.0')
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.image import Image
from kivy.core.audio import SoundLoader
from kivy.clock import Clock
from kivy.core.window import Window
import random

# Настройки
DURATION = 15
VOLUME = 0.35
BASE_SIZE = 120
IMAGE_NAMES = ["image1.png", "image2.png", "image3.png", "image4.png", "image5.png", "image6.png", "image7.png"]

class BouncerWidget(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.time_elapsed = 0
        self.images = []
        
        # Загрузка музыки
        try:
            self.sound = SoundLoader.load('music.mp3')
            if self.sound:
                self.sound.volume = VOLUME
                self.sound.loop = True
                self.sound.play()
        except Exception:
            pass

        # Создание картинок
        for img_name in IMAGE_NAMES:
            try:
                img = Image(source=img_name, size_hint=(None, None), size=(BASE_SIZE, BASE_SIZE))
                img.x = random.randint(0, Window.width - BASE_SIZE)
                img.y = random.randint(0, Window.height - BASE_SIZE)
                img.vx = random.choice([-8, -6, -4, 4, 6, 8])
                img.vy = random.choice([-8, -6, -4, 4, 6, 8])
                self.add_widget(img)
                self.images.append(img)
            except Exception:
                pass

        # Запуск таймеров
        Clock.schedule_interval(self.update, 1.0 / 60.0)
        Clock.schedule_once(self.stop_app, DURATION)

    def update(self, dt):
        for img in self.images:
            img.x += img.vx
            img.y += img.vy
            
            if img.x <= 0 or img.x >= Window.width - BASE_SIZE:
                img.vx *= -1
                img.x = max(0, min(img.x, Window.width - BASE_SIZE))
            if img.y <= 0 or img.y >= Window.height - BASE_SIZE:
                img.vy *= -1
                img.y = max(0, min(img.y, Window.height - BASE_SIZE))

    def stop_app(self, dt):
        App.get_running_app().stop()

class BouncerApp(App):
    def build(self):
        return BouncerWidget()

if __name__ == '__main__':
    BouncerApp().run()
