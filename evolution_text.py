import json
from pathlib import Path
from evolution_exceptions import get_evolutions

with open(Path(__file__).parent / 'evolutions.json', encoding='utf-8') as file:
    EVOLUTIONS = json.load(file)

TIMES = {'day': 'during the day', 'night': 'at night', 'dusk': 'at dusk',
         'full-moon': 'during a full moon'}
STATS = {1: 'Attack > Defense', -1: 'Attack < Defense', 0: 'Attack = Defense'}


def pretty(name):
    return name.replace('-', ' ').title()


def describe(method):
    trigger = method.get('trigger', '')
    if trigger == 'level-up':
        parts = [f"Level {method['min_level']}" if 'min_level' in method else 'Level up']
    elif trigger == 'use-item':
        parts = [f"Use {pretty(method.get('item', 'item'))}"]
    elif trigger == 'trade':
        parts = ['Trade']
    else:
        parts = [pretty(trigger)]
        if 'min_level' in method:
            parts.append(f"level {method['min_level']}")

    # dodatkowe warunki
    formats = {
        'held_item': lambda v: f'holding {pretty(v)}',
        'min_happiness': lambda v: f'friendship {v}+',
        'min_affection': lambda v: f'affection {v}+',
        'min_beauty': lambda v: f'beauty {v}+',
        'time_of_day': lambda v: TIMES.get(v, v),
        'location': lambda v: f'at {pretty(v)}',
        'region': lambda v: f'in {pretty(v)}',
        'known_move': lambda v: f'knowing {pretty(v)}',
        'known_move_type': lambda v: f'knowing a {pretty(v)} move',
        'used_move': lambda v: f'using {pretty(v)}',
        'min_move_count': lambda v: f'{v} times',
        'min_steps': lambda v: f'after {v} steps',
        'min_damage_taken': lambda v: f'after losing {v} HP',
        'party_species': lambda v: f'with {pretty(v)} in party',
        'party_type': lambda v: f'with a {pretty(v)} type in party',
        'trade_species': lambda v: f'for {pretty(v)}',
        'gender': lambda v: 'female only' if v == 1 else 'male only',
        'relative_physical_stats': lambda v: STATS[v],
        'near_special_rock': lambda v: 'near a special rock',
        'needs_overworld_rain': lambda v: 'while raining',
        'turn_upside_down': lambda v: 'console upside down',
        'needs_multiplayer': lambda v: 'in multiplayer',
        'allowed_natures': lambda v: 'depends on nature',
        'condition_expression': lambda v: f"random, {v['percentage_chance']}%",
    }
    parts += [make(method[key]) for key, make in formats.items() if key in method]
    return ', '.join(parts)


def pick_methods(edge):
    methods = edge['methods']
    picked = [m for m in methods if m.get('evolved_pokemon_form') == edge['to']]
    if not picked:
        picked = [m for m in methods
                  if 'evolved_pokemon_form' not in m
                  and m.get('required_pokemon_form', edge['from']) == edge['from']]
    picked = picked or methods
    if any(m.get('trigger') == 'use-item' for m in picked):
        picked = [m for m in picked if 'location' not in m]
    return picked


def evolution_lines(name):
    lines = []
    for edge in get_evolutions(name, EVOLUTIONS):
        how = ' or '.join(dict.fromkeys(map(describe, pick_methods(edge))))
        source, target = (f'[b]{pretty(n)}[/b]' if n == name else pretty(n)
                          for n in (edge['from'], edge['to']))
        lines.append(f'{source} → {target}: {how}')
    return lines or ['Does not evolve']
