import pandas as pd
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from datasets import df, IMG_DIR
from func import type_column
from PokemonList import PokemonListWidget
from RadarChart import RadarChart


class MenuWidget(GridLayout):
    def __init__(self, **kwargs):
        super().__init__(cols=2, spacing=dp(10), **kwargs)
        self.add_widget(PokemonListWidget(on_select=self.show_details))

        self.details = BoxLayout(orientation='vertical')
        self.details.add_widget(Label(text='Choose pokemon'))
        self.add_widget(self.details)

        self.content = BoxLayout(orientation='vertical')
        self.image = Image(fit_mode='contain')

        table = GridLayout(cols=2, size_hint_y=None, height=dp(80))
        self.cells = [Label(font_name='DejaVuSans') for _ in range(8)]
        for cell in self.cells:
            table.add_widget(cell)

        self.matchups = GridLayout(cols=2, size_hint_y=None, spacing=dp(10))
        self.matchups.bind(minimum_height=self.matchups.setter('height'))
        self.scroll = ScrollView()
        self.scroll.add_widget(self.matchups)

        self.chart = RadarChart()

        for widget in (self.image, table, self.scroll, self.chart):
            self.content.add_widget(widget)

    def show_details(self, pokemon_id):
        pokemon = df.loc[pokemon_id]
        types = [t for t in (pokemon['type_1'], pokemon['type_2']) if pd.notna(t)]

        if self.content.parent is None:
            self.details.clear_widgets()
            self.details.add_widget(self.content)

        self.update_image(pokemon)
        self.update_table(pokemon_id, pokemon, types)
        self.update_matchups(types)
        self.chart.set_pokemon(pokemon)

    def update_image(self, pokemon):
        path = IMG_DIR / f'{pokemon['file_name']}.png'
        exists = path.exists()
        self.image.source = str(path) if exists else ''
        self.image.opacity = 1 if exists else 0

    def update_table(self, pokemon_id, pokemon, types):
        texts = [
            f'ID: {pokemon_id}',
            f'Name: {pokemon['display_name']}',
            f'Type 1: {types[0].capitalize()}',
            f'Type 2: {types[1].capitalize() if len(types) == 2 else '-'}',
            f'Generation: {pokemon['generation'].split('-')[-1].upper()}',
            f'Capture rate: {pokemon['capture_rate']}',
            f'Height: {pokemon['height_dm'] / 10:.2f} m',
            f'Weight: {pokemon['weight_hg'] / 10:.2f} kg',
        ]
        for cell, text in zip(self.cells, texts):
            cell.text = text

    def update_matchups(self, types):
        self.matchups.clear_widgets()
        self.matchups.cols = len(types)
        for type_name in types:
            self.matchups.add_widget(type_column(type_name))
        self.scroll.scroll_y = 1
