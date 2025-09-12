import pandas as pd
import os

# save_to_format function takes a dataframe (df), basefile name (baseFile), string type output directory
def save_to_format(df:pd.DataFrame, baseFile: str, outputDir: str='output') -> None:
    if not os.path.exists(outputDir): # check if output exist, if not create
        os.makedirs(outputDir,exist_ok=True)
    csv_path = os.path.join(outputDir, f"{baseFile}.csv") # create csv file it not exist

    if isinstance(df, pd.DataFrame): 
        df.to_csv(csv_path, index = False)
    else:
        df.write_csv(csv_path) 