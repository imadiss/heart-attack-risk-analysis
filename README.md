# Analyse exploratoire du risque de crise cardiaque

[English version](README.en.md) · [Notebook d’analyse](analysis.ipynb) · [Code des graphiques](overview.py)

Cette étude examine les relations entre les mesures cliniques, les résultats enregistrés et les niveaux de risque attribués à **1 319 observations**. Les 11 variables du jeu de données couvrent notamment l’âge, la fréquence cardiaque, la pression artérielle, la glycémie et deux biomarqueurs cardiaques, la CK-MB et la troponine.

**Source des données** : Kaggle

## Résultats principaux

![Résultats par niveau de risque et proportion d’observations classées à risque élevé par tranche d’âge](risk-overview.png)

**Niveau de risque et résultat.** Les 765 résultats positifs appartiennent tous au groupe à risque élevé. Ce groupe comprend également 47 résultats négatifs.

| Niveau de risque | Résultats positifs | Résultats négatifs | Total |
|---|---:|---:|---:|
| Faible | 0 | 275 | 275 |
| Modéré | 0 | 232 | 232 |
| Élevé | 765 | 47 | 812 |
| **Total** | **765** | **554** | **1 319** |

**Répartition par âge.** La proportion d’observations classées à risque élevé augmente à chaque tranche d’âge, de **38,8 %** chez les moins de 40 ans (59 sur 152) à **77,1 %** chez les 70 ans et plus (182 sur 236). Cette comparaison porte sur les 1 306 observations dont l’âge est renseigné.

**Limite d’interprétation.** Les règles d’attribution de `Risk_Level` ne sont pas documentées. Le lien observé avec `Result` ne permet donc pas d’évaluer la capacité de cette classification à prédire un événement clinique.

## Méthodologie

- **Préparation des données avec pandas** — contrôle des types, recherche de doublons et de valeurs manquantes, harmonisation des catégories et examen des valeurs atypiques par scores Z.
- **Analyse statistique avec SciPy** — tests du χ² d’indépendance sur les tableaux de contingence.
- **Visualisation avec Matplotlib et Plotly** — distributions, comparaisons entre variables et matrice de corrélation interactive.

Les graphiques de synthèse et le tableau reposent sur les données brutes. Le calcul regroupe les codes `+` et `positive`, ainsi que `-` et `negative`.

## Reproduction de l’analyse

L’exécution nécessite Python 3.11 et le fichier `Heart_Attack_Risk_Levels_Dataset.csv` à la racine du dépôt, au même niveau que `analysis.ipynb`. Le CSV est exclu du dépôt.

### Installation et exécution sous PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe overview.py
.\.venv\Scripts\python.exe -m jupyterlab analysis.ipynb
```

Le script [overview.py](overview.py) génère la figure de synthèse. L’exécution séquentielle des cellules dans JupyterLab produit les tableaux statistiques et les graphiques interactifs.
