# Analyse exploratoire du risque de crise cardiaque

Comment les mesures cliniques varient-elles selon le niveau de risque attribué à chaque observation ? Le [notebook Python](analysis.ipynb) explore cette question sur **1 319 observations et 11 variables** avec pandas, SciPy, Matplotlib et Plotly.

## Répartition des données brutes

| Niveau de risque | Résultat positif | Résultat négatif | Total |
|---|---:|---:|---:|
| Faible | 0 | 275 | 275 |
| Modéré | 0 | 232 | 232 |
| Élevé | 765 | 47 | 812 |
| **Total** | **765** | **554** | **1 319** |

Ce tableau regroupe les codes `+` et `positive`, ainsi que `-` et `negative`. Les 765 résultats positifs figurent tous dans le groupe à risque élevé. Sans connaître les règles d’attribution de `Risk_Level`, on ne peut pas en déduire une performance prédictive.

## Parcours du notebook

1. Vérifier les types, les valeurs manquantes, les doublons et les valeurs aberrantes.
2. Harmoniser les catégories et normaliser les variables numériques.
3. Comparer les distributions, examiner les associations avec le test du χ² et visualiser les corrélations.
4. Explorer les graphiques interactifs de pression artérielle, de fréquence cardiaque et de biomarqueurs.

## Exécution locale

Le fichier `Heart_Attack_Risk_Levels_Dataset.csv` est exclu du dépôt. Si tu disposes d’une copie autorisée, place-la à côté de `analysis.ipynb`. La source et la licence du fichier restent à documenter.

Avec Python 3.11, depuis la racine du dépôt sous PowerShell, exécute les commandes suivantes.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyterlab analysis.ipynb
```

Dans JupyterLab, exécute toutes les cellules dans l’ordre pour afficher les graphiques. Avant de publier des modifications, efface les sorties des cellules pour éviter de partager des lignes du CSV.

Cette analyse descriptive a une vocation pédagogique. Elle ne permet pas de poser un diagnostic individuel.
