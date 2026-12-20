# Analyse exploratoire du risque de crise cardiaque

[English version](README.en.md) · [Notebook](analysis.ipynb) · [Code des graphiques](overview.py)

Comment les mesures cliniques varient-elles selon le niveau de risque attribué à chaque observation ? Le [notebook Python](analysis.ipynb) explore cette question sur **1 319 observations et 11 variables** avec pandas, SciPy, Matplotlib et Plotly.

## Répartition des données brutes

![Résultats par niveau de risque et proportion de cas classés à risque élevé par tranche d’âge](risk-overview.png)

Parmi les 1 306 observations dont l’âge est renseigné, la part classée à risque élevé passe de **38,8 % chez les moins de 40 ans** (59 sur 152) à **77,1 % chez les 70 ans et plus** (182 sur 236). Le graphique par âge exclut les 13 observations sans âge renseigné. Le tableau ci-dessous les inclut.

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

Le fichier `Heart_Attack_Risk_Levels_Dataset.csv` est exclu du dépôt. Si tu disposes d’une copie autorisée de la version utilisée pour ce projet, place-la à côté de `analysis.ipynb`.

Avec Python 3.11, depuis la racine du dépôt sous PowerShell, exécute les commandes suivantes.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe overview.py
.\.venv\Scripts\python.exe -m jupyterlab analysis.ipynb
```

Dans JupyterLab, exécute toutes les cellules dans l’ordre pour afficher les graphiques. Avant de publier des modifications, efface les sorties des cellules pour éviter de partager des lignes du CSV.

Cette analyse descriptive a une vocation pédagogique. Elle ne permet pas de poser un diagnostic individuel.

## Origine des données

Les données proviennent de **Kaggle**. Deux notebooks publics, ceux de [Kifayat Ullah](https://www.kaggle.com/code/kifayatullahe/eda-ml-modeling-100) et de [Jerome Obafemi](https://www.kaggle.com/code/jeromeobafemi/heart-attack-risk-dataset-analysis), chargent `heart-attack-risk-assessment-dataset/Heart_Attack_Risk_Levels_Dataset.csv` et affichent les mêmes dimensions que le fichier du projet (1 319 lignes et 11 colonnes).

Kaggle affiche leur source comme privée. Le fichier du projet comporte 13 âges manquants et plusieurs libellés pour le sexe, tandis que le premier notebook présente des âges complets et un codage numérique du sexe. Ces références documentent donc une version apparentée. L’auteur du jeu de données et sa licence restent à confirmer.
