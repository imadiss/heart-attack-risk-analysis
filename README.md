# Analyse exploratoire du risque de crise cardiaque

[English version](README.en.md) · [Notebook d’analyse](analysis.ipynb)

Cette étude examine les relations entre les mesures cliniques, les résultats enregistrés et les niveaux de risque attribués à **1 319 observations**. Les 11 variables du jeu de données couvrent notamment l’âge, la fréquence cardiaque, la pression artérielle, la glycémie et deux biomarqueurs cardiaques, la CK-MB et la troponine.

**Source des données** : Kaggle

## Résultats principaux

### Corrélations entre les variables cliniques

![Matrice de corrélation des sept variables numériques](correlation.png)

La corrélation linéaire la plus forte de la matrice relie les pressions artérielles systolique et diastolique (**r = 0,59**). La corrélation entre l’âge et la troponine est plus faible (**r = 0,19**).

### Distribution de l’âge

![Histogramme des âges après nettoyage des données](age.png)

L’histogramme représente la distribution des âges après nettoyage des données. La classe la plus représentée se situe autour de 60 ans.

## Méthodologie

- **Préparation des données avec pandas** — contrôle des types, recherche de doublons et de valeurs manquantes, harmonisation des catégories et examen des valeurs atypiques par scores Z.
- **Analyse statistique avec SciPy** — tests du χ² d’indépendance sur les tableaux de contingence.
- **Visualisation avec Matplotlib et Plotly** — distributions, comparaisons entre variables et matrice de corrélation interactive.

## Reproduction de l’analyse

L’exécution nécessite Python 3.11 et le fichier `Heart_Attack_Risk_Levels_Dataset.csv` à la racine du dépôt, au même niveau que `analysis.ipynb`. Le CSV est exclu du dépôt.

### Installation et exécution sous PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyterlab analysis.ipynb
```

L’exécution séquentielle des cellules dans JupyterLab produit les tableaux statistiques et les graphiques interactifs.
