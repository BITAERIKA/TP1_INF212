# TP Data Science – Visualisation de fonctions de deux variables

## 1. Description du projet
Ce TP permet de visualiser des fonctions de deux variables f(x,y) sous forme de surfaces 3D.
Les fonctions étudiées :
1. f1(x,y) = √(x² + y²)  Domaine: R^2
2. f2(x,y) = sin(√(x² + y²))  Domaine: R^2
3. f3(x,y) = (x² + 3y²) * exp(-x² - y²)  Domaine: R^2
4. f4(x,y) = (sin x + sin y)/(x y)  (les points x=0 ou y=0 sont remplacés par 0 pour éviter les divisions par zéro)  Domaine: R^2\x=0 ou y=0

Le projet inclut la génération des graphiques et des captures d'écran pour le rapport

## 2. Structure du projet

tp_fonctions_2D/ 
    │ 
    ├── src/           # code Python 
    │   └── main.py 
    ├── outputs/       # images générées 
    └── README.md
    
## 3. Installation des dépendances

Bibliothèques nécessaires
pip install pandas matplotlib

## 4. Exécution du code
Dans le terminal, à partir du dossier du projet :
python src/main.py

- Changez la fonction dans le code (f1, f2, f3, f4)
- Le graphique 3D correspondant sera affiché et sauvegardé dans outputs/

## 5. Remarques
Les surfaces permettent de visualiser le comportement des fonctions
La gestion des singularités (f4) est faite pour éviter les divisions par zéro
