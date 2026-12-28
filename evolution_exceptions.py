EXCEPTIONS = {
    ('linoone', 'obstagoon'): 'linoone-galar',
    ('meowth', 'perrserker'): 'meowth-galar',
    ('corsola', 'cursola'): 'corsola-galar',
    ('farfetchd', 'sirfetchd'): 'farfetchd-galar',
    ('mr-mime', 'mr-rime'): 'mr-mime-galar',
    ('yamask', 'runerigus'): 'yamask-galar',
    ('qwilfish', 'overqwil'): 'qwilfish-hisui',
    ('sneasel', 'sneasler'): 'sneasel-hisui',
    ('basculin', 'basculegion'): 'basculin-white-striped',
    ('wooper', 'clodsire'): 'wooper-paldea',
}
REGIONS = ('alola', 'galar', 'hisui', 'paldea')


def find_region(name):
    for region in REGIONS:
        if name.endswith(f'-{region}') or f'-{region}-' in name:
            return region
    for (_, target), source in EXCEPTIONS.items():
        if name == target:
            return next((r for r in REGIONS if source.endswith(r)), None)
    return None


def get_evolutions(name, evolutions):
    if name not in evolutions:
        return []
    region = find_region(name)

    default = {}
    for form, data in evolutions.items():
        default.setdefault(data['species'], form)

    def form_of(species):
        for candidate in (f'{species}-{region}', f'{species}-{region}-standard'):
            if region and candidate in evolutions:
                return candidate
        return default.get(species, species)

    result = []
    for edge in evolutions[name]['evolutions']:
        source = form_of(edge['from'])
        required = EXCEPTIONS.get((edge['from'], edge['to']))
        if required:
            if required == 'basculin-white-striped':
                source = required
            elif source != required:
                continue
        elif source in EXCEPTIONS.values():
            continue
        result.append({**edge, 'from': source, 'to': form_of(edge['to'])})
    return result
