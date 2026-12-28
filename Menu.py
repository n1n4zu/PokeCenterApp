import pandas as pd
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.image import Image
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from datasets import df, IMG_DIR, type_matrix, BASE_DIR
from evolution_text import evolution_lines
from PokemonList import PokemonListWidget
from RadarChart import RadarChart
import json


with open(BASE_DIR / 'abilities.json', encoding='utf-8') as file:
    ABILITIES = json.load(file)

def wrapped_label(text, **kwargs):
    label = Label(text=text, size_hint_y=None, halign='center', **kwargs)
    label.bind(width=lambda obj, w: setattr(obj, 'text_size', (w, None)),
               texture_size=lambda obj, size: setattr(obj, 'height', size[1]))
    return label


def type_column(type_name, combined):
    attack = type_matrix.loc[type_name]
    defense = type_matrix[type_name]

    column = BoxLayout(orientation='vertical', size_hint_y=None, spacing=dp(4))
    column.bind(minimum_height=column.setter('height'))
    column.add_widget(wrapped_label(f'[b]{type_name.upper()}[/b]', markup=True))

    sections = [
        ('Super effective', attack[attack == 2]),
        ('Not very effective', attack[attack == 0.5]),
        ('No effect', attack[attack == 0]),
        ('Weak', defense[(defense == 2) & (combined > 1)]),
        ('Resists', defense[(defense == 0.5) & (combined > 0) & (combined < 1)]),
        ('Immune', defense[defense == 0]),
    ]

    for title, values in sections:
        types = ', '.join(t.capitalize() for t in values.index) or '-'
        column.add_widget(wrapped_label(f'[b]{title}[/b]', markup=True))
        column.add_widget(wrapped_label(types))

    return column


def auto_grid(cols, **kwargs):
    grid = GridLayout(cols=cols, size_hint_y=None, **kwargs)
    grid.bind(minimum_height=grid.setter('height'))
    return grid


class MenuWidget(GridLayout):
    def __init__(self, **kwargs):
        super().__init__(cols=2, spacing=dp(10), **kwargs)
        self.add_widget(PokemonListWidget(on_select=self.show_details))

        self.details = BoxLayout(orientation='vertical')
        self.details.add_widget(Label(text='Choose pokemon'))
        self.add_widget(self.details)

        self.content = auto_grid(1, spacing=dp(15))
        self.details_scroll = ScrollView()
        self.details_scroll.add_widget(self.content)

        self.image = Image(fit_mode='contain', size_hint_y=None, height=dp(200))

        self.table = auto_grid(2)
        self.cells = [Label(font_name='DejaVuSans', size_hint_y=None, height=dp(20))
                      for _ in range(8)]

        for cell in self.cells:
            self.table.add_widget(cell)

        self.extreme_cells = [wrapped_label('', markup=True) for _ in range(3)]

        self.matchups = auto_grid(2, spacing=dp(10))
        self.abilities = auto_grid(1, spacing=dp(4))
        self.evolutions = auto_grid(1, spacing=dp(4))
        self.chart = RadarChart(size_hint_y=None, height=dp(300))

        for widget in (self.image, self.table, self.matchups, self.abilities,
                       self.evolutions, self.chart):
            self.content.add_widget(widget)

    def show_details(self, pokemon_id):
        pokemon = df.loc[pokemon_id]
        types = [t for t in (pokemon['type_1'], pokemon['type_2']) if pd.notna(t)]

        if self.details_scroll.parent is None:
            self.details.clear_widgets()
            self.details.add_widget(self.details_scroll)

        self.update_image(pokemon)
        self.update_table(pokemon_id, pokemon, types)
        self.update_extremes(types)
        self.update_matchups(types)
        self.update_abilities(pokemon['abilities'])
        self.update_evolutions(pokemon['file_name'])
        self.chart.set_pokemon(pokemon)
        self.details_scroll.scroll_y = 1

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

    def update_extremes(self, types):
        for cell in self.extreme_cells:
            self.table.remove_widget(cell)

        if len(types) < 2:
            return

        effective = (type_matrix.loc[types] == 2).all(axis=0)
        combined = type_matrix[types].prod(axis=1)

        results = [
            ('Extremely effective', effective),
            ('Extremely weak (4x)', combined == 4),
            ('Extremely resists (1/4x)', combined == 0.25),
        ]
        for cell, (title, mask) in zip(self.extreme_cells, results):
            names = ', '.join(t.capitalize() for t in mask[mask].index) or '-'
            cell.text = f'[b]{title}[/b]\n{names}'
            self.table.add_widget(cell)

    def update_matchups(self, types):
        self.matchups.clear_widgets()
        self.matchups.cols = len(types)
        combined = type_matrix[types].prod(axis=1)
        for type_name in types:
            self.matchups.add_widget(type_column(type_name, combined))

    def update_evolutions(self, name):
        self.evolutions.clear_widgets()
        self.evolutions.add_widget(wrapped_label('[b]Evolutions[/b]', markup=True))
        for line in evolution_lines(name):
            self.evolutions.add_widget(
                wrapped_label(line, markup=True, font_name='DejaVuSans'))

    def update_abilities(self, abilities):
        self.abilities.clear_widgets()
        self.abilities.add_widget(wrapped_label('[b]Abilities[/b]', markup=True))

        names = abilities.split(',') if pd.notna(abilities) else []
        for name in (n.strip() for n in names):
            title = name.replace('-', ' ').title()
            text = ABILITIES.get(name) or 'No description'
            self.abilities.add_widget(
                wrapped_label(f'[b]{title}[/b]\n{text}', markup=True))
