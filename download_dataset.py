import kagglehub
from kagglehub import KaggleDatasetAdapter

df = kagglehub.load_dataset(
  KaggleDatasetAdapter.PANDAS,
  "shreyashautomation/pokemon-stats-dataset",
  'pokemon_complete_stats.csv',)

df.to_csv('pokemon.csv')
