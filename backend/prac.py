import pandas as pd

data = pd.read_csv("dataset.csv")
keshav=data["category"]
print(keshav.isnull().sum())