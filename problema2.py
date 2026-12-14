import pandas as pd
import matplotlib.pyplot as plt

# Datele studentului
prenume = "Mihai-Octavian"
nume = "Neagu"

X = len(prenume)  # 14 caractere (inclusiv cratima)
Y = len(nume)     # 5 caractere
# X % 6 = 14 % 6 = 2 -> culori: rosu, albastru | marker: stea ('*')

# Citirea datelor din fisierul CSV (nemodificat)
df = pd.read_csv("data.csv")

# 1. Plotare toate valorile pentru toate coloanele (Durata, Puls, MaxPuls, Calorii)
plt.figure(figsize=(10, 5))
for col in ["Durata", "Puls", "MaxPuls", "Calorii"]:
    plt.plot(df.index, df[col], label=col)
plt.title("1. Toate valorile (Durata, Puls, MaxPuls, Calorii)")
plt.xlabel("Index inregistrare")
plt.ylabel("Valoare")
plt.legend()
plt.grid(True)

# 2. Plotare primele X=14 valori pentru coloanele Durata, Puls, Calorii
primele_x = df[["Durata", "Puls", "Calorii"]].head(X)
plt.figure(figsize=(10, 5))
for col in ["Durata", "Puls", "Calorii"]:
    plt.plot(primele_x.index, primele_x[col], marker="o", label=col)
plt.title(f"2. Primele X={X} valori (Durata, Puls, Calorii)")
plt.xlabel("Index inregistrare")
plt.ylabel("Valoare")
plt.legend()
plt.grid(True)

# 3. Plotare ultimele Y=5 valori pentru Durata si Puls (X%6 == 2 -> rosu, albastru, marker stea '*')
ultimele_y = df[["Durata", "Puls"]].tail(Y)
plt.figure(figsize=(10, 5))
plt.plot(ultimele_y.index, ultimele_y["Durata"], color="red", marker="*", markersize=10, label="Durata")
plt.plot(ultimele_y.index, ultimele_y["Puls"], color="blue", marker="*", markersize=10, label="Puls")
plt.title(f"3. Ultimele Y={Y} valori (Durata - rosu, Puls - albastru, marker stea)")
plt.xlabel("Index inregistrare")
plt.ylabel("Valoare")
plt.legend()
plt.grid(True)

plt.show()