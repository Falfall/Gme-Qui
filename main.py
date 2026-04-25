import random
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.properties import StringProperty, ListProperty, BooleanProperty
from kivy.core.audio import SoundLoader
from kivy.clock import Clock

class SplashScreen(Screen):
    def on_enter(self):
        Clock.schedule_once(self.go_to_home, 5)

    def go_to_home(self, dt):
        self.manager.current = 'home'

class HomeScreen(Screen):
    def play_button_sound(self):
        sound = SoundLoader.load('assets/sounds/button.mp3')
        if sound:
            sound.play()

class AkunScreen(Screen):
    nickname = StringProperty("")

    def play_button_sound(self):
        sound = SoundLoader.load('assets/sounds/button.mp3')
        if sound:
            sound.play()

    def on_login(self):
        nickname_input = self.ids.nickname_input.text.strip()
        if nickname_input:
            self.nickname = nickname_input
            self.manager.get_screen('mode_selection').update_nickname(self.nickname)
            self.manager.current = 'mode_selection'
        else:
            print("nickname is empty!")

class ModeSelectionScreen(Screen):
    nickname = StringProperty("")

    def play_button_sound(self):
        sound = SoundLoader.load('assets/sounds/button.mp3')
        if sound:
            sound.play()

    def update_nickname(self, nickname):
        self.nickname = nickname

class PengenalanBentukScreen(Screen):
    question_text = StringProperty("Ini Bentuk Apa:")
    choices = ListProperty([])
    question_image = StringProperty("")
    current_level = 1
    correct_answers = 0
    waiting = BooleanProperty(False)  # untuk mencegah klik ganda saat delay

    level_data = {
        1: ["Persegi", "Lingkaran", "Segitiga", "Persegi Panjang"],
        2: ["Persegi", "Lingkaran", "Segitiga", "Persegi Panjang"],
        3: ["Persegi", "Lingkaran", "Segitiga", "Persegi Panjang", "Kubus", "Balok", "Prisma"]
    }
    all_shapes = ["Persegi", "Lingkaran", "Segitiga", "Persegi Panjang", "Kubus", "Balok", "Prisma"]

    def on_pre_enter(self):
        self.set_new_question()

    def set_new_question(self):
        available_shapes = self.level_data.get(self.current_level, [])
        if not available_shapes:
            return

        self.correct_answer = random.choice(available_shapes)
        self.question_image = f'assets/images/{self.correct_answer.lower().replace(" ", "_")}.png'

        # Pilihan salah hanya dari bentuk yang ada di level ini
        incorrect_choices = [s for s in available_shapes if s != self.correct_answer]
        # Jika kurang dari 3 (seharusnya tidak karena level 1 & 2 punya 4 bentuk), fallback
        if len(incorrect_choices) < 3:
            fallback = [s for s in self.all_shapes if s != self.correct_answer]
            needed = 3 - len(incorrect_choices)
            incorrect_choices.extend(random.sample(fallback, needed))
        wrong_choices = random.sample(incorrect_choices, 3)

        all_choices = wrong_choices + [self.correct_answer]
        random.shuffle(all_choices)
        self.choices = all_choices
        self.question_text = "Ini Bentuk Apa?"

    def check_answer(self, answer):
        if self.waiting:
            return
        self.waiting = True

        if answer == self.correct_answer:
            self.correct_answers += 1
            self.question_text = "Benar!"
            self.play_sound('true')
            if self.correct_answers >= 3:
                self.correct_answers = 0
                if self.current_level < 3:
                    self.current_level += 1
                    self.question_text = f"Naik ke Level {self.current_level}! "
                    Clock.schedule_once(self.reset_question, 1.5)
                else:
                    self.question_text = "Selamat! Kamu menyelesaikan semua level! "
                    Clock.schedule_once(self.back_to_mode, 2)
                return
        else:
            self.question_text = "Salah!Coba lagi."
            self.play_sound('false')
            self.correct_answers = 0

        Clock.schedule_once(self.reset_question, 1.5)

    def reset_question(self, dt):
        self.set_new_question()
        self.waiting = False

    def back_to_mode(self, dt):
        self.waiting = False
        self.current_level = 1
        self.correct_answers = 0
        self.manager.current = 'mode_selection'

    def play_sound(self, sound_name):
        sound = SoundLoader.load(f'assets/sounds/{sound_name}.mp3')
        if sound:
            sound.play()

    def play_button_sound(self):
        self.play_sound('button')

class HitungLuasScreen(Screen):
    selected_shape = StringProperty('')

    def on_shape_selected(self, value):
        self.selected_shape = value

    def play_button_sound(self):
        sound = SoundLoader.load('assets/sounds/button.mp3')
        if sound:
            sound.play()

class InputScreen(Screen):
    selected_shape = StringProperty('')
    result_text = StringProperty('')
    input_image = StringProperty('')

    def prepare_inputs(self, selected_shape):
        self.selected_shape = selected_shape
        self.result_text = ''
        self.input_image = f'assets/images/{selected_shape.lower().replace(" ", "_")}.png'
        if selected_shape == 'Persegi':
            self.ids.input_label.text = "Masukkan sisi:"
            self.ids.input_field.hint_text = "Sisi"
        elif selected_shape == 'Lingkaran':
            self.ids.input_label.text = "Masukkan jari-jari:"
            self.ids.input_field.hint_text = "Jari-jari"
        elif selected_shape == 'Segitiga':
            self.ids.input_label.text = "Masukkan alas dan tinggi (pisahkan dengan koma):"
            self.ids.input_field.hint_text = "Alas, Tinggi"
        elif selected_shape == 'Persegi Panjang':
            self.ids.input_label.text = "Masukkan panjang dan lebar (pisahkan dengan koma):"
            self.ids.input_field.hint_text = "Panjang, Lebar"
        elif selected_shape == 'Kubus':
            self.ids.input_label.text = "Masukkan panjang sisi:"
            self.ids.input_field.hint_text = "Sisi"
        elif selected_shape == 'Balok':
            self.ids.input_label.text = "Masukkan panjang, lebar, dan tinggi (pisahkan dengan koma):"
            self.ids.input_field.hint_text = "Panjang, Lebar, Tinggi"
        elif selected_shape == 'Prisma':
            self.ids.input_label.text = "Masukkan alas, tinggi alas, dan tinggi prisma (pisahkan dengan koma):"
            self.ids.input_field.hint_text = "Alas, Tinggi Alas, Tinggi Prisma"

    def calculate_result(self):
        try:
            input_data = self.ids.input_field.text.split(',')
            if self.selected_shape == 'Persegi':
                if len(input_data) != 1:
                    self.result_text = 'Masukkan hanya satu sisi!'
                else:
                    sisi = float(input_data[0])
                    luas = sisi ** 2
                    self.result_text = f"Luas Persegi: {luas}"
            elif self.selected_shape == 'Lingkaran':
                if len(input_data) != 1:
                    self.result_text = 'Masukkan hanya satu jari-jari!'
                else:
                    jari_jari = float(input_data[0])
                    luas = 3.14 * (jari_jari ** 2)
                    self.result_text = f"Luas Lingkaran: {luas}"
            elif self.selected_shape == 'Segitiga':
                if len(input_data) != 2:
                    self.result_text = 'Masukkan alas dan tinggi!'
                else:
                    alas, tinggi = map(float, input_data)
                    luas = 0.5 * alas * tinggi
                    self.result_text = f"Luas Segitiga: {luas}"
            elif self.selected_shape == 'Persegi Panjang':
                if len(input_data) != 2:
                    self.result_text = 'Masukkan panjang dan lebar!'
                else:
                    panjang, lebar = map(float, input_data)
                    luas = panjang * lebar
                    self.result_text = f"Luas Persegi Panjang: {luas}"
            elif self.selected_shape == 'Kubus':
                if len(input_data) != 1:
                    self.result_text = 'Masukkan hanya satu sisi!'
                else:
                    sisi = float(input_data[0])
                    volume = sisi ** 3
                    self.result_text = f"Volume Kubus: {volume}"
            elif self.selected_shape == 'Balok':
                if len(input_data) != 3:
                    self.result_text = 'Masukkan panjang, lebar, dan tinggi!'
                else:
                    panjang, lebar, tinggi = map(float, input_data)
                    volume = panjang * lebar * tinggi
                    self.result_text = f"Volume Balok: {volume}"
            elif self.selected_shape == 'Prisma':
                if len(input_data) != 3:
                    self.result_text = 'Masukkan alas, tinggi alas, dan tinggi prisma!'
                else:
                    alas, tinggi_alas, tinggi_prisma = map(float, input_data)
                    volume = (alas * tinggi_alas / 2) * tinggi_prisma
                    self.result_text = f"Volume Prisma: {volume}"
            else:
                self.result_text = 'Pilih Bangun Terlebih Dahulu!!'
        except ValueError:
            self.result_text = "Input tidak valid! Pastikan Anda memasukkan angka yang benar."
        except Exception as e:
            self.result_text = f"Terjadi kesalahan: {str(e)}"

    def play_button_sound(self):
        sound = SoundLoader.load('assets/sounds/button.mp3')
        if sound:
            sound.play()

class MainApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(SplashScreen(name='splash'))
        sm.add_widget(HomeScreen(name='home'))
        sm.add_widget(AkunScreen(name='akun'))
        sm.add_widget(ModeSelectionScreen(name='mode_selection'))
        sm.add_widget(PengenalanBentukScreen(name='pengenalan_bentuk'))
        sm.add_widget(HitungLuasScreen(name='hitung_luas'))
        sm.add_widget(InputScreen(name='input_screen'))
        return sm

if __name__ == '__main__':
    MainApp().run()