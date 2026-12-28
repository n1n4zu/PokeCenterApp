import kivy
from kivy.app import App
from kivy.core.window import Window
from kivy.lang import Builder
from kivy.utils import get_color_from_hex
from Menu import MenuWidget
from pathlib import Path


kivy.require('2.3.0')

STYLE = '''
#:import rgb kivy.utils.get_color_from_hex

<Button>:
    background_normal: ''
    background_down: ''
    background_color: 0, 0, 0, 0
    color: rgb('#ffffff')
    canvas.before:
        Color:
            rgba: rgb('#8e1b1b') if self.state == 'down' else rgb('#d32f2f')
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [dp(12)]

<GenerationButton>:
    color: rgb('#0b2540')
    canvas.before:
        Color:
            rgba: rgb('#0288d1') if self.state == 'down' else rgb('#81d4fa')
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [dp(12)]
            
<DropDown>:
    canvas.before:
        Color:
            rgba: rgb('#424242')
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [dp(12)]
'''


class PokeCenterApp(App):
    def build(self):
        self.icon = str(str(Path(__file__).parent / 'imgs/icon/pokecentericon.ico'))
        Window.clearcolor = get_color_from_hex('#1e1e2e')
        Builder.load_string(STYLE)
        return MenuWidget()


if __name__ == '__main__':
    PokeCenterApp().run()
