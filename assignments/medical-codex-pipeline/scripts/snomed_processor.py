import polars as pl
from pathlib import Path
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from utils.common_functions import save_to_format

file_path = Path('input/sct2_Description_Full-en_US1000124_20250301.txt')

#reads the file with separator \t
df = pl.read_csv(
    file_path,
    separator='\t',
    has_header=True,
    quote_char=None,
    encoding='utf8-lossy',
    truncate_ragged_lines=True,
    dtypes={
        'id': pl.Utf8,
        'effectiveTime': pl.Utf8,
        'active': pl.Int32,
        'moduleId': pl.Utf8,
        'conceptId': pl.Utf8,
        'languageCode': pl.Utf8,
        'typeId': pl.Utf8,
        'term': pl.Utf8,
        'caseSignificanceId': pl.Utf8
    }
)

df_col = ['conceptId', 'term']
df_small = df[['conceptId', 'term']]
df_small = df[df_col]
df_small = df_small.rename({'conceptId': 'code', 'term': 'description'})

# cleaning date
df_small["description"].str.strip_chars().str.replace_all(r"\s+", " ").alias("description")
df_small = df_small.unique(subset=['code'])

# creating new update date column
df_small = df_small.with_columns([
    pl.lit("09-12-2025").alias("last_updated")
])

save_to_format(df_small, baseFile="sct2_Description_Full") # using the called save_to_format function to change the df_small dataframe, to a csv in output folder
