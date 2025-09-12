import pandas as pd
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from utils.common_functions import save_to_format

file_path = "input/HCPC2025_OCT_ANWEB_v3.txt"

colspecs = [(0, 11), (11, 90), (90, 180), (180, 200), (200, 220), (220, 240), (240, 260), (260, 280)]
column_names = [
    "Code", "Description1", "Description2", "Type", "Unknown1", "Unknown2", "Unknown3", "Unknown4"
]

df = pd.read_fwf(file_path, colspecs=colspecs, names=column_names, dtype=str)

df_cols = ['Code', 'Description1']

df_small = df[['Code', 'Description1']]
df_small = df[df_cols]
df_small = df_small.rename(columns={'Description1': 'Description'})

for col in ['Code', 'Description']:
    df_small[col] = df_small[col].astype(str).str.strip() #removing whitespaces 
    df_small[col] = df_small[col].str.replace(r'\s+', ' ', regex=True) 

df_small = df_small.replace({'': None, 'nan': None, 'NaN': None}) #replace null/nan values
df_small = df_small.dropna(subset=['Code', 'Description']) #remove empty rows/columns
df_small = df_small.drop_duplicates(subset=['Code']) #remove duplicate codes

df_small['last_updated'] = '09-12-2025' #new column with today's date

save_to_format(df_small, baseFile="HCPC2025_OCT_ANWEB") #using save_to_format
