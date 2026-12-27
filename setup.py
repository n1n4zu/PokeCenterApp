from getpass import getuser
import os
import sys
from sys import platform
from urllib.request import urlretrieve as wget
import subprocess


user = getuser()
WIN_PATH = f'C:\\Users\\{user}\\Documents\\PokeCenter'
LINUX_PATH = f'/home/{user}/Documents/PokeCenter'

if __name__ == '__main__':
    if platform == 'win32':
        os.makedirs(WIN_PATH, exist_ok=True)
        os.makedirs(WIN_PATH + '\\imgs', exist_ok=True)
        os.makedirs(WIN_PATH + '\\imgs\\icon', exist_ok=True)

        wget('https://raw.githubusercontent.com/n1n4zu/PokeCenterApp/main/imgs/icon/pokecentericon.ico',
             f'{WIN_PATH}\\imgs\\icon\\pokecentericon.ico')

        wget('https://raw.githubusercontent.com/n1n4zu/PokeCenterApp/main/PokeCenterApp.py',
             f'{WIN_PATH}\\PokeCenterApp.py')

        wget('https://raw.githubusercontent.com/n1n4zu/PokeCenterApp/main/PokemonList.py',
             f'{WIN_PATH}\\PokemonList.py')

        wget('https://raw.githubusercontent.com/n1n4zu/PokeCenterApp/main/Menu.py',
             f'{WIN_PATH}\\Menu.py')

        wget('https://raw.githubusercontent.com/n1n4zu/PokeCenterApp/main/datasets.py',
             f'{WIN_PATH}\\datasets.py')

        wget('https://raw.githubusercontent.com/n1n4zu/PokeCenterApp/main/download_imgs.py',
             f'{WIN_PATH}\\download_imgs.py')

        wget('https://raw.githubusercontent.com/n1n4zu/PokeCenterApp/main/func.py',
             f'{WIN_PATH}\\func.py')

        wget('https://raw.githubusercontent.com/n1n4zu/PokeCenterApp/main/RadarChart.py',
             f'{WIN_PATH}\\RadarChart.py')

        wget('https://raw.githubusercontent.com/n1n4zu/PokeCenterApp/main/type_matrix.csv',
             f'{WIN_PATH}\\type_matrix.csv')

        wget('https://raw.githubusercontent.com/n1n4zu/PokeCenterApp/main/pokemon.csv',
             f'{WIN_PATH}\\pokemon.csv')

        wget('https://raw.githubusercontent.com/n1n4zu/PokeCenterApp/main/requirements.txt',
             f'{WIN_PATH}\\requirements.txt')

        wget('https://raw.githubusercontent.com/n1n4zu/PokeCenterApp/main/PokeCenter.spec',
             f'{WIN_PATH}\\PokeCenter.spec')

        subprocess.run([sys.executable, '-m', 'venv', 'pkcvenv'], cwd=WIN_PATH, check=True)

        python = f'{WIN_PATH}\\pkcvenv\\Scripts\\python.exe'

        for command in (['-m', 'pip', 'install', '-r', 'requirements.txt'],
                        ['download_imgs.py'],
                        ['-m', 'PyInstaller', '--noconfirm', 'PokeCenter.spec']):
            subprocess.run([python, *command], cwd=WIN_PATH, check=True)

    if platform == 'linux':
        os.makedirs(LINUX_PATH, exist_ok=True)
        os.makedirs(LINUX_PATH + '/imgs', exist_ok=True)
        os.makedirs(LINUX_PATH + '/imgs/icon', exist_ok=True)

        wget('https://raw.githubusercontent.com/n1n4zu/PokeCenterApp/main/imgs/icon/pokecentericon.ico',
             f'{LINUX_PATH}/imgs/icon/pokecentericon.ico')

        wget('https://raw.githubusercontent.com/n1n4zu/PokeCenterApp/main/PokeCenterApp.py',
             f'{LINUX_PATH}/PokeCenterApp.py')

        wget('https://raw.githubusercontent.com/n1n4zu/PokeCenterApp/main/PokemonList.py',
             f'{LINUX_PATH}/PokemonList.py')

        wget('https://raw.githubusercontent.com/n1n4zu/PokeCenterApp/main/Menu.py',
             f'{LINUX_PATH}/Menu.py')

        wget('https://raw.githubusercontent.com/n1n4zu/PokeCenterApp/main/datasets.py',
             f'{LINUX_PATH}/datasets.py')

        wget('https://raw.githubusercontent.com/n1n4zu/PokeCenterApp/main/download_imgs.py',
             f'{LINUX_PATH}/download_imgs.py')

        wget('https://raw.githubusercontent.com/n1n4zu/PokeCenterApp/main/func.py',
             f'{LINUX_PATH}/func.py')

        wget('https://raw.githubusercontent.com/n1n4zu/PokeCenterApp/main/RadarChart.py',
             f'{LINUX_PATH}/RadarChart.py')

        wget('https://raw.githubusercontent.com/n1n4zu/PokeCenterApp/main/type_matrix.csv',
             f'{LINUX_PATH}/type_matrix.csv')

        wget('https://raw.githubusercontent.com/n1n4zu/PokeCenterApp/main/pokemon.csv',
             f'{LINUX_PATH}/pokemon.csv')

        wget('https://raw.githubusercontent.com/n1n4zu/PokeCenterApp/main/requirements.txt',
             f'{LINUX_PATH}/requirements.txt')

        wget('https://raw.githubusercontent.com/n1n4zu/PokeCenterApp/main/PokeCenter.spec',
             f'{LINUX_PATH}/PokeCenter.spec')

        subprocess.run([sys.executable, '-m', 'venv', 'pkcvenv'], cwd=LINUX_PATH, check=True)

        python = f'{LINUX_PATH}/pkcvenv/bin/python'

        subprocess.run(
            [python, '-m', 'pip', 'install', '-r',
             f'{LINUX_PATH}/requirements.txt'],
            check=True
        )
        subprocess.run([python, 'download_imgs.py'], cwd=LINUX_PATH, check=True)
        subprocess.run([python, '-m', 'PyInstaller', '--noconfirm',
                        'PokeCenter.spec'], cwd=LINUX_PATH, check=True)
