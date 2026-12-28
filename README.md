# PokeCenterApp

PokeCenterApp is a personal desktop utility built for quickly looking up Pokémon base stats and type matchups (strengths and weaknesses).

The application supports searching by both **name** and **Pokédex ID**, making it helpful for identifying which Pokémon corresponds to an undiscovered entry while playing the games.

## Features

- **Search by Name or ID:** Search by name (including `#ID` or numeric ID) with live dropdown suggestions.
- **Generation-Grouped List:** Browse a virtualized Pokémon list organized into collapsible generation sections.
- **Pokémon Details:** View ID, display name, primary and secondary types, generation, capture rate, height, and weight, along with the Pokémon sprite when available.
- **Dual-Type Summary:** Automatically highlights types that are extremely effective (both types super effective) and extremely weak (both types weak) when a Pokémon has two types.
- **Type Matchups:** Inspect type effectiveness per type, including super effective and not very effective attacking matchups as well as defensive weaknesses and resistances.
- **Abilities:** View each Pokémon's abilities along with their descriptions loaded from `abilities.json`.
- **Evolutions & Requirements:** Display evolution chains and how to achieve each evolution (level, items, trades, friendship, time of day, location, known moves, regional forms, and special conditions).
- **Interactive Radar Chart:** Visualize six base stats (HP, Attack, Defense, Special Attack, Special Defense, and Speed on a 0-255 scale) with hover and touch inspection.
- **Data & Asset Downloaders:** Fetch sprites, ability descriptions, and evolution data from PokéAPI using the included scripts.
- **Automated Setup:** Download the repository files, create a virtual environment, fetch assets, and build a standalone desktop executable using `setup.py`.

## Project Structure

- `setup.py`: Automated installer that downloads project files, sets up a virtual environment, installs dependencies, downloads sprites, and builds the desktop app.
- `PokeCenterApp.py`: Application entry point, window configuration, and Kivy styling.
- `Menu.py`: Main two-column scrollable layout displaying the Pokémon list, details, dual-type summary, matchups, abilities, evolutions, and radar chart.
- `PokemonList.py`: Search bar, dropdown suggestions, and collapsible generation-grouped Pokémon list (`RecycleView`).
- `RadarChart.py`: Custom Kivy canvas widget rendering the six-axis base stat radar chart.
- `datasets.py`: Loads and normalizes `pokemon.csv` and `type_matrix.csv` using `pandas`.
- `evolution_text.py`: Formats evolution chains and human-readable evolution conditions from `evolutions.json`.
- `evolution_exceptions.py`: Handles regional form mappings and evolution edge cases.
- `download_imgs.py`: Script for downloading Pokémon sprites from PokéAPI.
- `download_abilities.py`: Script for downloading English ability descriptions into `abilities.json` from PokéAPI.
- `download_evolutions.py`: Script for downloading evolution chains into `evolutions.json` from PokéAPI.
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
    
The script automatically performs the following steps:

1. Creates the project directory in your Documents folder (`C:\Users\<user>\Documents\PokeCenter` on Windows or `/home/<user>/Documents/PokeCenter` on Linux) along with `imgs` and `imgs/icon` subdirectories.

2. Downloads all required source files, datasets (`pokemon.csv`, `type_matrix.csv`), `requirements.txt`, `PokeCenter.spec`, and the app icon directly from this repository.

3. Creates a Python virtual environment named `pkcvenv` inside the project directory.

4. Installs all required packages from `requirements.txt`.

5. Runs `download_imgs.py` to download Pokémon sprites from PokéAPI.

6. Builds the standalone desktop executable using PyInstaller (`python -m PyInstaller --noconfirm PokeCenter.spec`).

## Manual Setup

1. Clone the repository:

```bash
git clone https://github.com/n1n4zu/PokeCenterApp.git
cd PokeCenterApp
```

2. Install the dependencies:

```bash
  pip install -r requirements.txt
  ```
3. Ensure pokemon.csv, type_matrix.csv, abilities.json, evolutions.json, and sprite assets are present in the project directory. You can generate or refresh them using:

```bash
python download_imgs.py
python download_abilities.py
python download_evolutions.py
```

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
