import json
import time
from concurrent.futures import ThreadPoolExecutor

import pandas as pd
import requests

API = 'https://pokeapi.co/api/v2'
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
    return None


def clean(details):
    result = {}
    for key, value in details.items():
        if value is None or value is False or value == '':
            continue
        if isinstance(value, dict):
            value = value.get('name') or value.get('url') or value
        result[key] = value
    return result


def walk(node, edges):
    for child in node['evolves_to']:
        edges.append({
            'from': node['species']['name'],
            'to': child['species']['name'],
            'methods': [clean(d) for d in child['evolution_details']],
        })
        walk(child, edges)


def main():
    species_list = get(f'{API}/pokemon-species?limit=2000')['results']
    print(f'Species: {len(species_list)}')

    with ThreadPoolExecutor(max_workers=8) as pool:
        species = list(pool.map(lambda s: get(s['url']), species_list))

        chain_urls = sorted({s['evolution_chain']['url']
                             for s in species if s['evolution_chain']})
        print(f'The chain of evolutions: {len(chain_urls)}')
        chains = dict(zip(chain_urls, pool.map(get, chain_urls)))

    edges_by_url = {}
    for url, chain in chains.items():
        edges_by_url[url] = []
        walk(chain['chain'], edges_by_url[url])

    result = {}
    for s in species:
        url = s['evolution_chain']['url'] if s['evolution_chain'] else None
        for variety in s['varieties']:
            result[variety['pokemon']['name']] = {
                'species': s['name'],
                'evolutions': edges_by_url.get(url, []),
            }

    with open('evolutions.json','w', encoding='utf-8') as file:
        json.dump(result, file, ensure_ascii=False, indent=2)

    missing = set(pd.read_csv('pokemon.csv')['name']) - set(result)
    print(f'Saved {len(result)} records. Missing from CSV: {sorted(missing) or 'nothing'}')


if __name__ == '__main__':
    main()