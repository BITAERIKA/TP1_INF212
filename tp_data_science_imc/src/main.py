import pandas as pd
import matplotlib.pyplot as plt

data = {
    "taille": [1.7, 1.8, 1.6, 1.75],
    "poids": [60, 80, 50, 90]
}

df = pd.DataFrame(data)

df["IMC"] = df["poids"] / (df["taille"] ** 2)

print(df)

plt.scatter(df["taille"], df["IMC"])
plt.xlabel("Taille")
plt.ylabel("IMC")
plt.title("Relation Taille - IMC")

plt.savefig("outputs/graph.png")

plt.show()