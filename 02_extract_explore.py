from pathlib import Path
import pandas as pd
folder_path = Path(__file__).resolve().parent
notice= pd.read_csv(folder_path / "notices.csv") 
directory= pd.read_csv(folder_path / "directory.csv")
#inspect the data

print(notice.head())
print(notice.info())
print(notice.describe())
print(notice.sample(5))
print(notice.shape)
print(notice.columns.tolist())

train= notice[notice['split']=='train']
print(pd.crosstab(index=train['label'], columns=train['split'], margins=True))

print (notice.isnull().sum())
print (notice.isna().sum())
print(notice["message_id"].duplicated().sum())
print(notice ["text"].duplicated().sum())   


groups = notice.groupby('template_group')["split"].nunique()
print(len(groups))
print(notice["split"].value_counts())
print(notice["split"].nunique())