import json
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd
import requests

API = 'https://pokeapi.co/api/v2'
BASE_DIR = Path(__file__).parent
session = requests.Session()


def get(url, tries=3):
    for attempt in range(tries):
        try:
            response = session.get(url, timeout=20)
            response.raise_for_status()
            return response.json()
        except requests.RequestException:
            if attempt == tries - 1:
                raise
            time.sleep(2 * (attempt + 1))


def english(entries, key):
    texts = [e[key] for e in entries if e['language']['name'] == 'en' and e.get(key)]
    return ' '.join(texts[-1].split()) if texts else ''


def description(name):
    try:
        data = get(f'{API}/ability/{name}')
    except requests.RequestException as error:
        print(f'Error: {name}: {error}')
        return name, ''
    text = (english(data['effect_entries'], 'short_effect')
            or english(data['flavor_text_entries'], 'flavor_text'))
    return name, text


def main():
    column = pd.read_csv(BASE_DIR / 'pokemon.csv')['abilities'].dropna()
    names = sorted({name.strip() for row in column for name in row.split(',')})
    print(f'Abilities: {len(names)}')

    with ThreadPoolExecutor(max_workers=8) as pool:
        result = dict(pool.map(description, names))

    with open(BASE_DIR / 'abilities.json', 'w', encoding='utf-8') as file:
        json.dump(result, file, ensure_ascii=False, indent=2)

    missing = [name for name, text in result.items() if not text]
    print(f'Saved {len(result)} records. Without description: {missing or 'nothing'}')


if __name__ == '__main__':
    main()
