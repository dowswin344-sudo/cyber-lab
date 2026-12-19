import re
from pathlib import Path

# Localiser le fichier messages.txt
chemin_fichier = Path(__file__).parent / "messages.txt"

# Lire le fichier
with open(chemin_fichier, "r", encoding="utf-8") as fichier:
    contenu = fichier.read()

# Transformer le contenu en une liste de mots
mots = re.findall(r"\b\w+\b", contenu.lower())

# Liste des mots à surveiller
mots_suspects = ["code", "urgent", "pin"]

# Compter les occurrences
for mot in mots_suspects:
    nombre = mots.count(mot)
    print(f"{mot.upper()} : {nombre}")