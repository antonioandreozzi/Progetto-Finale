import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# PARTE 1 – Creazione del file CSV

dati_vendite = {
    "Data": [
        "2024-01-01", "2024-01-01", "2024-01-02", "2024-01-02", "2024-01-03",
        "2024-01-03", "2024-01-04", "2024-01-04", "2024-01-05", "2024-01-05",
        "2024-01-06", "2024-01-06", "2024-01-07", "2024-01-07", "2024-01-08",
        "2024-01-08", "2024-01-09", "2024-01-09", "2024-01-10", "2024-01-10",
        "2024-01-11", "2024-01-11", "2024-01-12", "2024-01-12", "2024-01-13",
        "2024-01-13", "2024-01-14", "2024-01-14", "2024-01-15", "2024-01-15"
    ],
    "Negozio": [
        "Milano", "Roma", "Napoli", "Milano", "Roma",
        "Napoli", "Milano", "Roma", "Napoli", "Milano",
        "Roma", "Napoli", "Milano", "Roma", "Napoli",
        "Milano", "Roma", "Napoli", "Milano", "Roma",
        "Napoli", "Milano", "Roma", "Napoli", "Milano",
        "Roma", "Napoli", "Milano", "Roma", "Napoli"
    ],
    "Prodotto": [
        "Smartphone", "Laptop", "TV", "Tablet", "Smartphone",
        "Laptop", "TV", "Tablet", "Smartphone", "Laptop",
        "TV", "Tablet", "Smartphone", "Laptop", "TV",
        "Tablet", "Smartphone", "Laptop", "TV", "Tablet",
        "Smartphone", "Laptop", "TV", "Tablet", "Smartphone",
        "Laptop", "TV", "Tablet", "Smartphone", "Laptop"
    ],
    "Quantita": [
        5, 3, 2, 4, 6,
        2, 3, 5, 4, 2,
        3, 6, 5, 3, 2,
        4, 6, 3, 2, 5,
        4, 3, 6, 2, 5,
        3, 4, 6, 2, 3
    ],
    "Prezzo_unitario": [
        499.99, 899.99, 699.99, 349.99, 499.99,
        899.99, 699.99, 349.99, 499.99, 899.99,
        699.99, 349.99, 499.99, 899.99, 699.99,
        349.99, 499.99, 899.99, 699.99, 349.99,
        499.99, 899.99, 699.99, 349.99, 499.99,
        899.99, 699.99, 349.99, 499.99, 899.99
    ]
}

df = pd.DataFrame(dati_vendite)
df.to_csv("vendite.csv", index=False)
print("File vendite.csv creato!")


# PARTE 2 – Importazione con Pandas

df = pd.read_csv("vendite.csv")

print("\n" + "=" * 50)
print("PARTE 2 – Importazione CSV")
print("=" * 50)
print("\nPrime 5 righe:")
print(df.head())
print("\nRighe e colonne:", df.shape)
print("\nInformazioni generali:")
print(df.info())


# PARTE 3 – Elaborazioni con Pandas

df["Incasso"] = df["Quantita"] * df["Prezzo_unitario"]

incasso_totale = df["Incasso"].sum()
incasso_medio_negozio = df.groupby("Negozio")["Incasso"].mean()
top3_prodotti = df.groupby("Prodotto")["Quantita"].sum().sort_values(ascending=False).head(3)
incasso_negozio_prodotto = df.groupby(["Negozio", "Prodotto"])["Incasso"].mean()

print("\n" + "=" * 50)
print("PARTE 3 – Elaborazioni Pandas")
print("=" * 50)
print("\nIncasso totale: ", round(incasso_totale, 2))
print("\nIncasso medio per negozio:")
print(incasso_medio_negozio)
print("\nTop 3 prodotti piu venduti:")
print(top3_prodotti)
print("\nIncasso medio per negozio e prodotto:")
print(incasso_negozio_prodotto)


# PARTE 4 – Uso di NumPy

q = df["Quantita"].to_numpy()
media_q = round(np.mean(q), 2)
minimo_q = np.min(q)
massimo_q = np.max(q)
deviazione_q = round(np.std(q), 2)
sopra_media = round((np.sum(q > media_q) / len(q)) * 100, 2)

print("\n" + "=" * 50)
print("PARTE 4 – NumPy")
print("=" * 50)
print("Media quantita:          ", media_q)
print("Minimo quantita:         ", minimo_q)
print("Massimo quantita:        ", massimo_q)
print("Deviazione standard:     ", deviazione_q)
print("Sopra la media (%):      ", sopra_media)

# Array 2D con Quantita e Prezzo_unitario
array2d = np.column_stack((df["Quantita"].to_numpy(), df["Prezzo_unitario"].to_numpy()))
incasso_numpy = array2d[:, 0] * array2d[:, 1]

print("\nIncasso calcolato con NumPy:")
print(incasso_numpy)
print("\nIncasso calcolato con Pandas:")
print(df["Incasso"].to_numpy())


# PARTE 5 – Visualizzazioni con Matplotlib

# Grafico a barre: incasso per negozio
plt.figure()
df.groupby("Negozio")["Incasso"].sum().plot(kind="bar")
plt.title("Incasso totale per Negozio")
plt.xlabel("Negozio")
plt.ylabel("Incasso (euro)")
plt.show()

# Grafico a torta: percentuale incassi per prodotto
plt.figure()
incasso_prodotto = df.groupby("Prodotto")["Incasso"].sum()
plt.pie(incasso_prodotto.values, labels=incasso_prodotto.index, autopct="%1.1f%%")
plt.title("Percentuale Incassi per Prodotto")
plt.show()

# Grafico a linee: andamento giornaliero
plt.figure()
andamento = df.groupby("Data")["Incasso"].sum()
plt.plot(andamento.index, andamento.values)
plt.title("Andamento Giornaliero Incassi")
plt.xlabel("Data")
plt.ylabel("Incasso (euro)")
plt.xticks(rotation=45)
plt.show()


# PARTE 6 – Analisi Avanzata

categorie = {
    "Smartphone": "Informatica",
    "Laptop":     "Informatica",
    "TV":         "Elettrodomestici",
    "Tablet":     "Informatica"
}

df["Categoria"] = df["Prodotto"].map(categorie)

incasso_categoria = df.groupby("Categoria")["Incasso"].sum()
quantita_media_categoria = df.groupby("Categoria")["Quantita"].mean()

print("\n" + "=" * 50)
print("PARTE 6 – Analisi Avanzata")
print("=" * 50)
print("\nIncasso per categoria:")
print(incasso_categoria)
print("\nQuantita media per categoria:")
print(quantita_media_categoria)

df.to_csv("vendite_analizzate.csv", index=False)
print("\nFile vendite_analizzate.csv salvato!")


# PARTE 7 – Estensioni

# Grafico combinato
fig, ax1 = plt.subplots()
ax1.bar(incasso_categoria.index, incasso_categoria.values, color="steelblue", label="Incasso")
ax1.set_ylabel("Incasso (euro)")
ax2 = ax1.twinx()
ax2.plot(quantita_media_categoria.index, quantita_media_categoria.values, color="red", marker="o", label="Quantita media")
ax2.set_ylabel("Quantita media")
plt.title("Incasso e Quantita media per Categoria")
plt.show()


# Funzione top N prodotti
def top_n_prodotti(n):
    risultato = df.groupby("Prodotto")["Incasso"].sum().sort_values(ascending=False).head(n)
    print("Top " + str(n) + " prodotti per incasso:")
    print(risultato)

top_n_prodotti(3)