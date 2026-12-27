from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.metrics import dp
from datasets import type_matrix


def wrapped_label(text, **kwargs):
    label = Label(text=text, size_hint_y=None, halign='center', **kwargs)
    label.bind(width=lambda obj, w: setattr(obj, 'text_size', (w, None)),
               texture_size=lambda obj, size: setattr(obj, 'height', size[1]))
    return label


def type_column(type_name):
    attack = type_matrix.loc[type_name]
    defense = type_matrix[type_name]

    column = BoxLayout(orientation='vertical', size_hint_y=None, spacing=dp(4))
    column.bind(minimum_height=column.setter('height'))
    column.add_widget(wrapped_label(f'[b]{type_name.upper()}[/b]', markup=True))

    sections = [
        ('Super effective', attack[attack == 2]),
        ('Not very effective', attack[attack == 0.5]),
        ('Weak', defense[defense == 2]),
        ('Resists', defense[defense == 0.5]),
    ]
    for title, values in sections:
        types = ', '.join(t.capitalize() for t in values.index) or '-'
        column.add_widget(wrapped_label(f'[b]{title}[/b]', markup=True))
        column.add_widget(wrapped_label(types))

    return column