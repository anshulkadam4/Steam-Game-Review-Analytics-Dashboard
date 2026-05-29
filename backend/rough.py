# test.py

from database import create_dataframe


df = create_dataframe(1245620)

print(df.head())
print(df.shape)
print(df["sentiment"].value_counts())
