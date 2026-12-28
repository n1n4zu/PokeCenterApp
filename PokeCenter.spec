import sys

deps = []
if sys.platform == 'win32':
    from kivy_deps import sdl2, glew
    deps = [Tree(p) for p in (sdl2.dep_bins + glew.dep_bins)]

a = Analysis(
    ['PokeCenterApp.py'],
    datas=[
        ('pokemon.csv', '.'),
        ('type_matrix.csv', '.'),
        ('imgs', 'imgs'),
        ('evolutions.json', '.'),
        ('evolution_exceptions.py', '.'),
        ('evolution_text.py', '.'),
        ('abilities.json', '.'),
    ],
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    exclude_binaries=True,
    name='PokeCenter',
    console=False,
    icon='imgs/icon/pokecentericon.ico' if sys.platform == 'win32' else None,
)

coll = COLLECT(exe, a.binaries, a.datas, *deps, name='PokeCenter')
