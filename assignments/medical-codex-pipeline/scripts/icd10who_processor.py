import pandas as pd
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from utils.common_functions import save_to_format

file_path = 'input/icd102019syst_codes.txt'

columns = ['level', 'type', 'usage', 'sort', 'parent', 'code', 'display_code', 
           'icd10_code', 'title_en', 'parent_title', 'detailed_title', 
           'definition', 'mortality_code', 'morbidity_code1', 'morbidity_code2',
           'morbidity_code3', 'morbidity_code4']

df = pd.read_csv(file_path, sep=';', header=None, names=columns) #reading with seperator ;

df_col = ['code', 'detailed_title']
df_small = df[['code', 'detailed_title']]
df_small = df[df_col]
df_small = df_small.rename(columns={'detailed_title': 'description'})

#cleaning and rmeoving extra and trailing white spaces
for col in ['code', 'description']:
    df_small[col] = df_small[col].astype(str).str.strip()    
    df_small[col] = df_small[col].str.replace(r'\s+', ' ', regex=True)  

df_small = df_small.replace({'': None, 'nan': None, 'NaN': None})
df_small = df_small.dropna(subset=['code', 'description'])
df_small = df_small.drop_duplicates(subset=['code'])

df_small['last_updated'] = '09-12-2025'

#using save_to_format function
save_to_format(df_small, baseFile="icd102019syst_codes")