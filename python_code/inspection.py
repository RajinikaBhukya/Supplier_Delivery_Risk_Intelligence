import pandas as pd
from pathlib import Path

#to locate the project folder 
project_folder=Path(__file__).resolve().parent.parent

#To locate csv dataset
file_path = project_folder / "Dataset" / "Supply Chain Dataset" / "Supply Chain Dataset" /"supply_chain_data_large.csv"

#to load the dataset 
df = pd.read_csv(file_path)

#display basic information
print("DATASET OVERVIEW")
print("----------------")
print("Number of rows:",df.shape[0])
print("Number of columns:",df.shape[1])

print("\n COLUMN NAMES")
print(df.columns.tolist())

print("\nDATA TYPES")
print(df.dtypes)

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE ORDER IDs")
print(df["order_id"].duplicated().sum())

print("\nUNIQUE SUPPLIERS")
print(df["supplier_id"].nunique())

print("\nTRANSPORT MODES")
print(df["transport_mode"].value_counts())

print("\nSEASON COUNTS")
print(df["season"].value_counts())

print("\nNUMERICAL SUMMARY")
print(df.describe())
