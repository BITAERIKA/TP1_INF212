# TP Data Science – Analyse de l’IMC

## 1. Description du projet
Ce TP a pour objectif de modéliser l’Indice de Masse Corporelle (IMC) à partir de données simulées de taille et de poids.
Le projet permet de :
- calculer l’IMC pour plusieurs individus
- visualiser la relation taille/IMC avec un graphique 2D
- inclure des captures d'écran des resultats pour le rapport

## 2. Structure du projet

tp_data_science_imc/
    │
    ├── src/           # code Python 
    │   └── main.py 
    ├── outputs/       # images générées (graphique) 
    └── README.md

## 3. Installation des dépendances

Bibliothèques nécessaires
pip install pandas matplotlib

## 4. Exécution du code
Dans le terminal, à partir du dossier du projet :
python src/main.py

-Affiche le tableau des IMC
-Génère et sauvegarde le graphique dans outputs/graph.png

## 5. Exemple de sortie
Taille (m)  Poids (kg)  IMC
1.7         60          20.76
1.8         80          24.69
1.6         50          19.53

## 6. Remarques
Les IMC sont calculés avec la formule IMC = poids / taille^2
Le graphique montre l’influence du poids et de la taille sur l’IMC
Capture d'écran inclue dans le rapport: outputs/graph.png
