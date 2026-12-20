from kivy.app import App
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from plyer import tts


class AbecedarioApp(App):
    def build(self):
        layout = GridLayout(cols=4, padding=12, spacing=10)

        for letra in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            btn = Button(
                text=letra,
                font_size="32sp",
                bold=True,
                background_normal="",
                background_color=(0.18, 0.45, 0.85, 1),
            )
            btn.bind(on_press=lambda instance, l=letra: self.hablar(l))
            layout.add_widget(btn)

        return layout

    def hablar(self, letra):
        try:
            # En muchos motores TTS, leer una palabra corta en inglés ayuda a forzar fonética
            tts.speak(letra)
        except Exception as e:
            print(f"Error TTS con {letra}: {e}")


if __name__ == "__main__":
    AbecedarioApp().run()
