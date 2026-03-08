import pandas as pd
import csv


data = csv.reader("nato_phonetic_alphabet.csv")
df = pd.DataFrame(data)
dict = {}
for (letter, code) in df.iterrows():
    dict.update()
print(dict)