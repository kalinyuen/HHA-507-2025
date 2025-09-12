import pandas as pd 
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from utils.common_functions import save_to_format

loinc = pd.read_csv('input/Loinc.csv')

loinc.LOINC_NUM
loinc.LONG_COMMON_NAME

# smaller dataframe
list_cols = ['LOINC_NUM', 'LONG_COMMON_NAME']
loinc_small = loinc[['LOINC_NUM', 'LONG_COMMON_NAME']]
loinc_small = loinc[list_cols]

# last_updated_date
loinc_small['last_updated'] = '09-12-2025'

# renaming headers
loinc_small = loinc_small.rename(columns={
    'LOINC_NUM': 'code',
    'LONG_COMMON_NAME': 'description',
})

# using save_to_format function
save_to_format(loinc_small, baseFile="loinc_small")