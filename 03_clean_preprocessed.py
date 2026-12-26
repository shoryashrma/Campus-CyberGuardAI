from pathlib import Path
import pandas as pd
folder_path = Path(__file__).resolve().parent
notice= pd.read_csv(folder_path / "notices.csv") # yahah pr folder path alocation se bola parameter mai ki folder path mai jao aur notices.csv file ko read karo
directory= pd.read_csv(folder_path / "directory.csv")# same here for directory.csv file

for table in [notice, directory]:
    if table.empty or table.replace('', pd.NA).isna().all().all():
        raise ValueError(f"The table {table} is empty or contains only missing values.")
notice["clean_text"]= notice["text"].str.replace(r'[^a-zA-Z0-9\s]', '', regex=True).str.lower().str.strip()#regualr expression are used for pattern matching and replacement. The pattern [^a-zA-Z0-9\s] matches any character that is not a letter (uppercase or lowercase), a digit, or whitespace. The ^ inside the brackets negates the character class, so it matches anything that is not in the specified set. The str.lower() method converts all characters in the string to lowercase, and str.strip() removes leading and trailing whitespace from the string.
notice["message_id"]= notice["message_id"].str.strip().str.upper()

#chanellice the directory.it menas whatever it is we are going to make it clean

for col in ["sender_code","display_name","category"]:
    directory[col]= directory[col].str.strip().str.lower()

directory["sender_code"]= directory["sender_code"].str.strip().str.upper()

for table in [notice, directory]:
    print(table.duplicated().sum())
    table.drop_duplicates(inplace=True)# issi column or row ko modify kake dega

#loc works on labels or iloc works on positions.    

sample=notice.loc[notice["split"]=="train"].iloc[0]
print(sample["text"])   
print(sample["clean_text"])

output= folder_path / "cleaned_data"

output.mkdir(exist_ok=True)

notice.to_csv(output / "cleaned_notices.csv", index=False)      
directory.to_csv(output / "cleaned_directory.csv", index=False)

print(len(notice))
print(len(directory))