import csv
import time
from pathlib import Path
import requests

CSV_FILE = 'pokemon.csv'
OUTPUT_DIR = Path('imgs')
API_URL = 'https://pokeapi.co/api/v2/pokemon/{pokemon_id}'
REQUEST_DELAY = 0.05


def download_pokemon_sprites(csv_path: str = CSV_FILE, output_dir: Path = OUTPUT_DIR) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)

    with open(csv_path, mode='r', encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    total = len(rows)
    downloaded = 0
    skipped = 0
    errors = 0

    with requests.Session() as session:
        for index, row in enumerate(rows, start=1):
            pokemon_id = row.get('id', '').strip()
            pokemon_name = row.get('name', '').strip()

            if not pokemon_id or not pokemon_name:
                print(f'[{index}/{total}] Skipped row with empty id or name: {row}')
                errors += 1
                continue

            safe_name = Path(pokemon_name).name
            target_path = output_dir / f'{safe_name}.png'

            if target_path.exists():
                skipped += 1
                continue

            try:
                api_resp = session.get(API_URL.format(pokemon_id=pokemon_id), timeout=15)
                api_resp.raise_for_status()
                data = api_resp.json()

                sprites = data.get('sprites', {})
                official_artwork = (
                    sprites.get('other', {})
                    .get('official-artwork', {})
                    .get('front_default')
                )

                sv_icon = (
                    sprites.get('versions', {})
                    .get('generation-ix', {})
                    .get('scarlet-violet', {})
                    .get('icons', {})
                    .get('front_default')
                )

                sprite_url = official_artwork or sv_icon or sprites.get('front_default')
                if not sprite_url:
                    print(f'[{index}/{total}] Missing front_default for id={pokemon_id} ({pokemon_name})')
                    errors += 1
                    continue

                img_resp = session.get(sprite_url, timeout=15)
                img_resp.raise_for_status()

                target_path.write_bytes(img_resp.content)
                downloaded += 1

                if index % 50 == 0 or index == total:
                    print(f'[{index}/{total}] Downloaded: {downloaded}, skipped: {skipped}, errors: {errors}')

            except requests.RequestException as exc:
                print(f'[{index}/{total}] Error with id={pokemon_id} ({pokemon_name}): {exc}')
                errors += 1

            time.sleep(REQUEST_DELAY)

    print(f'\nDone! Downloaded: {downloaded}, skipped (already existed): {skipped}, errors: {errors}')


if __name__ == '__main__':
    download_pokemon_sprites()
