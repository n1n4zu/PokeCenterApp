import subprocess
import sys
from pathlib import Path
from urllib.request import urlretrieve


REPO = 'https://raw.githubusercontent.com/n1n4zu/PokeCenterApp/main'
TARGET = Path.home() / 'Documents' / 'PokeCenter'
FILES = [
    'PokeCenterApp.py', 'PokemonList.py', 'Menu.py', 'datasets.py',
    'download_imgs.py', 'func.py', 'RadarChart.py', 'type_matrix.csv',
    'pokemon.csv', 'requirements.txt', 'PokeCenter.spec',
    'imgs/icon/pokecentericon.ico', 'abilities.json', 'evolution_exceptions.py',
    'evolution_text.py', 'evolutions.json'
]


def run(*args):
    subprocess.run(args, cwd=TARGET, check=True)


if __name__ == '__main__':
    for name in FILES:
        path = TARGET / name
        path.parent.mkdir(parents=True, exist_ok=True)
        print('Pobieram', name)
        urlretrieve(f'{REPO}/{name}', path)

    venv = TARGET / 'pkcvenv'
    run(sys.executable, '-m', 'venv', str(venv))
    python = str(venv / ('Scripts/python.exe' if sys.platform == 'win32' else 'bin/python'))

    run(python, '-m', 'pip', 'install', '-r', 'requirements.txt', 'requests')
    run(python, 'download_imgs.py')
    run(python, '-m', 'PyInstaller', '--noconfirm', 'PokeCenter.spec')
