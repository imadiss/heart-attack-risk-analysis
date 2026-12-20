# Analyse exploratoire du risque de crise cardiaque

[English version](README.en.md) · [Notebook d’analyse](analysis.ipynb)

Cette étude examine les relations entre les mesures cliniques, les résultats enregistrés et les niveaux de risque attribués à **1 319 observations**. Les 11 variables du jeu de données couvrent notamment l’âge, la fréquence cardiaque, la pression artérielle, la glycémie et deux biomarqueurs cardiaques, la CK-MB et la troponine.

**Source des données** : Kaggle

## Résultats principaux

### Âge et niveaux de risque

| Distribution des âges | Répartition des niveaux de risque |
|:---:|:---:|
| ![Histogramme des âges après nettoyage](age.png) | ![Diagramme circulaire des niveaux de risque](risk-levels.png) |

La classe d’âge la plus représentée se situe autour de 60 ans. Dans l’ensemble de l’échantillon, **61,6 %** des observations relèvent du niveau de risque élevé, **20,8 %** du niveau faible et **17,6 %** du niveau modéré.

### Corrélations entre les variables cliniques

| Matrice de corrélation | Pressions artérielles systolique et diastolique |
|:---:|:---:|
| ![Corrélations entre les sept variables numériques](correlation.png) | ![Nuage de points des deux mesures de pression artérielle](blood-pressure.png) |

La corrélation linéaire la plus forte de la matrice relie les pressions artérielles systolique et diastolique (**r = 0,59**). Le nuage de points montre la dispersion des mesures autour de cette tendance.

### Fréquence cardiaque et troponine

| Fréquence cardiaque par niveau de risque et par sexe | Troponine selon le résultat |
|:---:|:---:|
| ![Distribution de la fréquence cardiaque par groupe](heart-rate.png) | ![Distribution de la troponine selon le résultat positif ou négatif](troponin.png) |

Les médianes de fréquence cardiaque sont proches dans les trois catégories de risque. La médiane de la troponine est plus élevée dans le groupe des résultats positifs, avec un chevauchement des deux distributions.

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
