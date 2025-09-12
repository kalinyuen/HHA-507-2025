import polars as pl
from pathlib import Path
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from utils.common_functions import save_to_format

file_path = Path('input/RXNATOMARCHIVE.RRF')

columns = [
    'rxaui', 'aui', 'str', 'archive_timestamp', 'created_timestamp', 
    'updated_timestamp', 'code', 'is_brand', 'lat', 'last_released', 
    'saui', 'vsab', 'rxcui', 'sab', 'tty', 'merged_to_rxcui'
]

# reading with '|' seperator
df = pl.read_csv(
    file_path,
    separator='|',
    has_header=False,
    new_columns=columns,
    truncate_ragged_lines=True
)

df_col = ['code', 'str']
df_small = df[['code', 'str']]
df_small = df[df_col]
df_small = df_small.rename({'str': 'description'})

df_small["description"].str.strip_chars().str.replace_all(r"\s+", " ").alias("description")
df_small = df_small.unique(subset=['code'])

# new column for update date
df_small = df_small.with_columns([
    pl.lit("09-12-2025").alias("last_updated")
])

# save_to_format function to change small dataframe to csv in output folder
save_to_format(df_small, baseFile="RXNATOMARCHIVE")
