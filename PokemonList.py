from kivy.core.text import Label as CoreLabel
from kivy.metrics import dp, sp
from kivy.properties import NumericProperty, ObjectProperty, StringProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.dropdown import DropDown
from kivy.uix.label import Label
from kivy.uix.recycleboxlayout import RecycleBoxLayout
from kivy.uix.recycleview import RecycleView
from kivy.uix.textinput import TextInput
from datasets import df


class PokemonButton(Button):
    pokemon_id = NumericProperty(0)
    callback = ObjectProperty(None, allownone=True)

    def on_release(self):
        self.callback(self.pokemon_id)


class GenerationButton(Button):
    generation = StringProperty('')
    callback = ObjectProperty(None, allownone=True)

    def on_release(self):
        self.callback(self.generation)


class PokemonListWidget(BoxLayout):
    def __init__(self, on_select, **kwargs):
        super().__init__(orientation='vertical', **kwargs)
        self.on_select = on_select
        self.ids_by_name = {name.lower(): i for i, name in df['name'].items()}

        self.add_widget(Label(text='Pokemon', size_hint_y=None, height=dp(50)))

        search_row = BoxLayout(size_hint_y=None, height=dp(35))
        self.search_input = TextInput(multiline=False, font_name='DejaVuSans',
                                      hint_text='Name / ID')
        self.search_input.bind(on_text_validate=self.search, text=self.suggest)
        search_button = Button(text='Find', size_hint_x=None, width=dp(45))
        search_button.bind(on_release=self.search)
        search_row.add_widget(self.search_input)
        search_row.add_widget(search_button)
        self.add_widget(search_row)

        self.dropdown = DropDown()
        self.dropdown.container.padding = dp(6)
        self.dropdown.container.spacing = dp(4)

        layout = RecycleBoxLayout(orientation='vertical', spacing=dp(2),
                                  size_hint_y=None, default_size=(None, dp(40)),
                                      default_size_hint=(1, None))
        layout.bind(minimum_height=layout.setter('height'))

        self.expanded = set()
        self.rv = RecycleView()
        self.rv.add_widget(layout)
        self.rv.key_viewclass = 'viewclass'
        self.rv.data = self.build_data()
        self.add_widget(self.rv)

        metric = CoreLabel(font_name='DejaVuSans', font_size=sp(15))
        texts = list(df['display_name']) + [self.header_text(g) for g in df['generation'].unique()]
        self.size_hint_x = None
        self.width = max(metric.get_extents(t)[0] for t in texts) + 30

    def find_matches(self, query, limit=6):
        query = query.strip().lower().lstrip('#')
        if not query:
            return []

        if query.isdecimal():
            number = int(query)
            return [number] if number in df.index else []

        query = query.replace(' ', '-')
        if query.startswith('nidoran'):
            query = query.replace('-m', '\u2642').replace('-f', '\u2640')

        names = [n for n in self.ids_by_name if n.startswith(query)]
        names.sort(key=lambda n: n != query)
        return [self.ids_by_name[n] for n in names[:limit]]

    def suggest(self, instance, value):
        self.dropdown.clear_widgets()
        matches = self.find_matches(value)

        if not matches or not instance.focus:
            self.dropdown.dismiss()
            return

        for pokemon_id in matches:
            item = Button(text=df.at[pokemon_id, 'display_name'], size_hint_y=None,
                          height=dp(35), font_name='DejaVuSans')
            item.bind(on_release=lambda _, i=pokemon_id: self.choose(i))
            self.dropdown.add_widget(item)

        if self.dropdown.attach_to is None:
            self.dropdown.open(instance)

    def choose(self, pokemon_id):
        self.dropdown.dismiss()
        self.search_input.text = ''
        self.search_input.hint_text = 'Name / ID'
        self.on_select(pokemon_id)

    def search(self, *args):
        matches = self.find_matches(self.search_input.text)

        if matches:
            self.choose(matches[0])
        else:
            self.search_input.text = ''
            self.search_input.hint_text = 'Not found'

    def header_text(self, generation):
        arrow = '▼' if generation in self.expanded else '▶'
        return f'{arrow} Generation {generation.split('-')[-1].upper()}'

    def build_data(self):
        data = []
        for generation, group in df.groupby('generation', sort=False):
            data.append({'viewclass': 'GenerationButton', 'text': self.header_text(generation),
                         'font_name': 'DejaVuSans', 'generation': generation,
                         'callback': self.toggle_generation})
            if generation in self.expanded:
                data += [{'viewclass': 'PokemonButton', 'text': name,
                          'font_name': 'DejaVuSans', 'pokemon_id': i,
                          'callback': self.on_select}
                         for i, name in group['display_name'].items()]
        return data

    def toggle_generation(self, generation):
        def scrollable(count):
            return max(count * dp(42) - dp(2) - self.rv.height, 0)

        offset = (1 - self.rv.scroll_y) * scrollable(len(self.rv.data))
        self.expanded ^= {generation}
        self.rv.data = self.build_data()

        new = scrollable(len(self.rv.data))
        self.rv.scroll_y = max(1 - offset / new, 0) if new else 1
