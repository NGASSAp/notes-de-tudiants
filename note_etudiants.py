import pandas as pd
import matplotlib.pyplot as plt

# chargement du fichier csv dans le projet

df = pd.read_csv("notes_etudiants.csv")

# affichage des informations générales

df.info()
df.describe()

# calcul de la moyenne par matière

moyenne_matiere = df.groupby("matiere")["note"].mean()
moyenne_matiere

# calcul de la moyenne par genre

moyenne_genre = df.groupby("genre")["note"].mean()
moyenne_genre

# visualisation des données

#histogramme des notes

plt.hist(df["note"], bins=5)
plt.title("histogramme des notes")
plt.suptitle(" ")
plt.xlabel("note")
plt.ylabel("nombre d'étudiants")
plt.show

# boxplot par genre

df.boxplot(column="note", by="genre")
plt.title("omparaison des notes par genre")
plt.suptitle(" ")
plt.xlabel("genre")
plt.ylabel("note")
plt.show()

# boxplot par matiere

df.boxplot(column="note", by="matiere")
plt.title("comparaison des notes par matiere")
plt.suptitle(" ")
plt.xlabel("matiere")
plt.ylabel("note")
plt.show()

# création d'une nouvelle colonne matiere-genre

df["matiere_genre"] = df["matiere"] + " - " + df["genre"]

# boxplot par matiere-genre

df.boxplot(column="note", by="matiere_genre")
plt.title("comparaison des notes par matiere")
plt.suptitle(" ")
plt.xlabel("matiere")
plt.ylabel("note")
plt.show()