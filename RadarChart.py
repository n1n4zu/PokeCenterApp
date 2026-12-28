from kivy.core.window import Window
from kivy.uix.widget import Widget
from kivy.core.text import Label as CoreLabel
from kivy.graphics import Color, Line, Mesh, Ellipse, Rectangle
from kivy.metrics import dp, sp
from kivy.clock import Clock
import math


class RadarChart(Widget):
    STATS = ['hp', 'attack', 'defense', 'special_attack', 'special_defense', 'speed']
    MAX = 255

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.values = [0] * len(self.STATS)
        self.names = [s.replace('_', ' ').title() for s in self.STATS]
        self.active = None
        self.points = []
        self.redraw = Clock.create_trigger(self.draw)
        self.bind(pos=self.redraw, size=self.redraw)

    def point(self, i, radius):
        angle = math.pi / 2 - i * math.pi / 3
        return (self.center_x + radius * math.cos(angle),
                self.center_y + radius * math.sin(angle))

    def hexagon(self, radius):
        return [c for i in range(6) for c in self.point(i, radius)]

    def text(self, text, x, y, background=False):
        label = CoreLabel(text=text, font_size=sp(13))
        label.refresh()
        w, h = label.texture.size
        if background:
            Color(0, 0, 0, 0.9)
            Rectangle(pos=(x - w / 2 - 4, y - h / 2 - 2), size=(w + 8, h + 4))
        Color(1, 1, 1)
        Rectangle(texture=label.texture, pos=(x - w / 2, y - h / 2), size=(w, h))

    def set_pokemon(self, pokemon):
        self.values = [pokemon[s] for s in self.STATS]
        self.active = None
        self.redraw()

    def draw(self, *args):
        self.canvas.clear()
        r = max(min(self.width / 2 - dp(100), self.height / 2 - dp(30)), dp(20))
        self.points = [self.point(i, r * v / self.MAX) for i, v in enumerate(self.values)]

        with self.canvas:
            Color(0.4, 0.4, 0.4)
            for step in (0.25, 0.5, 0.75, 1):
                Line(points=self.hexagon(r * step), close=True)
            for i in range(6):
                Line(points=[self.center_x, self.center_y, *self.point(i, r)])

            Color(0.2, 0.6, 1, 0.4)
            vertices = [self.center_x, self.center_y, 0, 0]
            for x, y in self.points + self.points[:1]:
                vertices += [x, y, 0, 0]
            Mesh(vertices=vertices, indices=list(range(8)), mode='triangle_fan')

            Color(0.2, 0.6, 1)
            Line(points=[c for p in self.points for c in p], close=True, width=dp(1.5))
            for x, y in self.points:
                Ellipse(pos=(x - dp(4), y - dp(4)), size=(dp(8), dp(8)))

            for i, name in enumerate(self.names):
                x, y = self.point(i, r + dp(18))
                side = x - self.center_x
                if abs(side) > 1:
                    x += math.copysign(dp(35), side)
                self.text(name, x, y)

        self.draw_overlay()

    def draw_overlay(self):
        self.canvas.after.clear()
        if self.active is None:
            return

        x, y = self.points[self.active]
        with self.canvas.after:
            Color(0.2, 0.6, 1)
            Ellipse(pos=(x - dp(7), y - dp(7)), size=(dp(14), dp(14)))
            self.text(f'{self.names[self.active]}: {self.values[self.active]}',
                      x, y + dp(20), background=True)

    def highlight(self, x, y):
        active = next((i for i, (px, py) in enumerate(self.points)
                       if math.hypot(px - x, py - y) < dp(12)), None)
        if active != self.active:
            self.active = active
            self.draw_overlay()

    def on_mouse(self, window, pos):
        self.highlight(*self.to_widget(*pos))

    def on_touch_down(self, touch):
        self.highlight(*touch.pos)
        return super().on_touch_down(touch)

    def on_parent(self, widget, parent):
        if parent:
            Window.bind(mouse_pos=self.on_mouse)
        else:
            Window.unbind(mouse_pos=self.on_mouse)
