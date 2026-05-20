import pandas as pd
import numpy as np

np.random.seed(42)
n = 1000

# Dataset 1 - sprzedaż
df_sprzedaz = pd.DataFrame({
    "id": range(1, n+1),
    "produkt_id": np.random.randint(1, 11, n),
    "kategoria": np.random.choice(["Elektronika", "Odzież", "Żywność", "Sport"], n),
    "kwota": np.round(np.random.uniform(10, 5000, n), 2),
    "region": np.random.choice(["Północ", "Południe", "Wschód", "Zachód"], n),
    "rok": np.random.choice([2022, 2023, 2024], n)
})

# Dataset 2 - produkty (do JOIN)
df_produkty = pd.DataFrame({
    "produkt_id": range(1, 11),
    "nazwa_produktu": ["Laptop", "Telefon", "Kurtka", "Buty", "Chleb",
                       "Mleko", "Rower", "Piłka", "Tablet", "Słuchawki"],
    "dostawca": ["TechCorp", "MobilePro", "FashionCo", "ShoesInc", "BakeryPl",
                 "DairyFarm", "CyclePro", "SportMax", "TechCorp", "AudioPro"]
})

import os
os.makedirs("data", exist_ok=True)
df_sprzedaz.to_csv("data/sprzedaz.csv", index=False)
df_produkty.to_csv("data/produkty.csv", index=False)
print("Dane wygenerowane!")