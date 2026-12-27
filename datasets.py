from pathlib import Path
import pandas as pd


BASE_DIR = Path(__file__).parent
IMG_DIR = BASE_DIR / 'imgs'
KEEP_HYPHEN = {'porygon-z', 'jangmo-o', 'hakamo-o', 'kommo-o'}

df = pd.read_csv(BASE_DIR / 'pokemon.csv', index_col='id')
df['file_name'] = df['name']
df['name'] = df['name'].replace({
    'nidoran-m': 'nidoran\u2642',
    'nidoran-f': 'nidoran\u2640',
})
df['display_name'] = [
    (name if name in KEEP_HYPHEN else name.replace('-', ' ')).title()
    for name in df['name']
]

type_matrix = pd.read_csv(BASE_DIR / 'type_matrix.csv', index_col='attacker')
type_matrix = type_matrix.rename(index={'fight': 'fighting'}, columns={'fight': 'fighting'})
