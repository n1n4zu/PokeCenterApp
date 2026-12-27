# PokeCenterApp

PokeCenterApp is a personal desktop utility built for quickly looking up Pokémon base stats and type matchups (strengths and weaknesses).

The application supports searching by both **name** and **Pokédex ID**, making it helpful for identifying which Pokémon corresponds to an undiscovered entry while playing the games.

## Features

- **Search by Name or ID:** Browse the scrollable Pokémon list or search by name (including `#ID` or numeric ID) with live dropdown suggestions.
- **Pokémon Details:** View ID, display name, primary and secondary types, generation, capture rate, height, and weight, along with the Pokémon sprite when available.
- **Interactive Radar Chart:** Visualize six base stats (HP, Attack, Defense, Special Attack, Special Defense, and Speed on a 0-255 scale) with hover and touch inspection.
- **Type Matchups:** Inspect type effectiveness per type, including super effective and not very effective attacking matchups as well as defensive weaknesses and resistances.
- **Sprite Downloader:** Fetch default front sprites from PokéAPI into the local `imgs` directory using `download_imgs.py`.

## Project Structure

- `PokeCenterApp.py`: Application entry point, window configuration, and Kivy styling.
- `Menu.py`: Main two-column layout displaying the Pokémon list, details, type matchups, and radar chart.
- `PokemonList.py`: Search bar, dropdown suggestions, and virtualized Pokémon list (`RecycleView`).
- `RadarChart.py`: Custom Kivy canvas widget rendering the six-axis base stat radar chart.
- `datasets.py`: Loads and normalizes `pokemon.csv` and `type_matrix.csv` using `pandas`.
- `func.py`: Helper UI components for wrapped labels and type matchup columns.
- `download_imgs.py`: Script for downloading Pokémon sprites from PokéAPI.
- `PokeCenter.spec`: PyInstaller specification for building the standalone application.

## Tech Stack

- Python
- Kivy
- pandas
- requests
- PyInstaller

## Automated Installation & Desktop Build

You can automatically download the entire repository, install all dependencies, fetch Pokémon sprites, and build the standalone desktop application by running `setup.py` on **Windows** or **Linux**:

```bash
python setup.py
```
    
1. The script automatically performs the following steps:

2. Creates the project directory in your Documents folder (`C:\Users\<user>\Documents\PokeCenter` on Windows or `/home/<user>/Documents/PokeCenter` on Linux) along with `imgs` and `imgs/icon` subdirectories.

3. Downloads all required source files, datasets (`pokemon.csv`, `type_matrix.csv`), `requirements.txt`, `PokeCenter.spec`, and the app icon directly from this repository.

4. Creates a Python virtual environment named `pkcvenv` inside the project directory.

5. Installs all required packages from `requirements.txt`.

6. Runs `download_imgs.py` to download Pokémon sprites from PokéAPI.

7. Builds the standalone desktop executable using PyInstaller (`python -m PyInstaller --noconfirm PokeCenter.spec`).

## Manual Setup

1. Clone the repository:

```bash
git clone [https://github.com/n1n4zu/PokeCenterApp.git](https://github.com/n1n4zu/PokeCenterApp.git)
cd PokeCenterApp
```

2. Install the dependencies:

```bash
  pip install -r requirements.txt
  ```
3. Ensure `pokemon.csv`, `type_matrix.csv`, and sprite assets are present in the project directory (you can download sprites into `imgs/` with `download_imgs.py`).

4. Run the application:

```bash
python PokeCenterApp.py
```

## Building an Executable Manually

You can package the app using PyInstaller and the provided spec file:

```bash
pyinstaller PokeCenter.spec
```
## Credits & Sources

- **Dataset:** [Pokemon Stats Dataset on Kaggle](https://www.kaggle.com/datasets/shreyashautomation/pokemon-stats-dataset)
- **Image / Logo:** [Pokemon Center Logo by Jormxdos on DeviantArt](https://www.deviantart.com/jormxdos/art/Pokemon-Center-Logo-1011676442)
- **Sprite Data:** Sprites fetched via [PokéAPI](https://pokeapi.co/) using `download_imgs.py`

## Disclaimer
This is a fan-made project created for personal use and is not affiliated with, endorsed by, or sponsored by Nintendo, Game Freak, or The Pokémon Company.