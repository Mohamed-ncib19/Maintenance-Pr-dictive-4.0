# Guide d'Utilisation - Maintenance Prédictive 4.0

## 1. Téléchargement des Datasets

### Dataset 1: AI4I 2020 Predictive Maintenance
- **Lien**: https://www.kaggle.com/datasets/stephanmatzka/predictive-maintenance-dataset-ai4i-2020
- **Description**: Données de capteurs IoT (température, couple, vitesse de rotation, usure d'outil) avec labels de pannes
- **Fichier à télécharger**: `ai4i2020.csv`
- **Renommer en**: `ai4i_2020_predictive_maintenance.csv`
- **Placer dans**: `data/raw/`

### Dataset 2: DataCo Smart Supply Chain
- **Lien**: https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis
- **Description**: Données de chaîne d'approvisionnement (coûts, délais de livraison, statuts de commande)
- **Fichier à télécharger**: `DataCoSupplyChainDataset.csv`
- **Renommer en**: `dataco_supply_chain.csv`
- **Placer dans**: `data/raw/`

### Dataset 3: Machine Predictive Maintenance Classification
- **Lien**: https://www.kaggle.com/datasets/shivamb/machine-predictive-maintenance-classification
- **Description**: Dataset de validation avec features additionnelles pour la maintenance prédictive
- **Fichier à télécharger**: `predictive_maintenance.csv`
- **Renommer en**: `machine_predictive_maintenance.csv`
- **Placer dans**: `data/raw/`

## 2. Structure des Dossiers

Créez la structure suivante avant de commencer:

```
predictive-maintenance/
├── data/
│   ├── raw/                    # Placer les 3 fichiers CSV ici
│   ├── processed/              # Sera créé automatiquement
│   └── mapping/                # Sera créé automatiquement
├── notebooks/
├── src/
├── config/
└── requirements.txt
```

## 3. Installation des Dépendances

```bash
pip install -r requirements.txt
```

## 4. Exécution du Pipeline

### Option 1: Script Principal (Automatique)

Exécutez le pipeline complet de nettoyage et d'intégration:

```bash
python main.py
```

Ce script va:
1. Charger les 3 datasets depuis `data/raw/`
2. Valider la qualité des données
3. Nettoyer les données (doublons, valeurs manquantes, outliers)
4. Créer une table de mapping entre produits et catégories
5. Intégrer les datasets
6. Ajouter des features de décision
7. Sauvegarder les résultats dans `data/processed/`

### Option 2: Notebooks Jupyter (Interactif)

Pour une analyse détaillée étape par étape:

```bash
jupyter notebook
```

Puis ouvrez les notebooks dans l'ordre:
1. `01_data_exploration.ipynb` - Exploration et validation initiale
2. `02_data_cleaning.ipynb` - Nettoyage des données
3. `03_data_integration.ipynb` - Intégration et création de features

## 5. Résultats Attendus

Après l'exécution, vous trouverez dans `data/processed/`:

- `ai4i_cleaned.csv` - Dataset AI4I nettoyé
- `supply_chain_cleaned.csv` - Dataset Supply Chain nettoyé
- `machine_cleaned.csv` - Dataset Machine nettoyé
- `product_category_mapping.csv` - Table de mapping (dans `data/mapping/`)
- `integrated_maintenance_data.csv` - Dataset final intégré avec features de décision

## 6. Features Créées

Le dataset final contient:

### Features Techniques (du dataset AI4I)
- Air temperature [K]
- Process temperature [K]
- Rotational speed [rpm]
- Torque [Nm]
- Tool wear [min]
- Machine failure (label)
- Temp_Diff (feature dérivée)

### Features Logistiques (du dataset Supply Chain)
- Days for shipping (real)_mean - Délai moyen de livraison par catégorie
- Days for shipping (real)_max - Délai maximum de livraison
- Product Price_mean - Prix moyen par catégorie
- Product Price_std - Écart-type des prix

### Features de Décision (créées par intégration)
- **Risk_Score**: Score de risque basé sur l'usure et le couple (0-1)
- **Logistics_Urgency**: Niveau d'urgence logistique (LOW/MEDIUM/HIGH)
- **Estimated_Maintenance_Cost**: Coût estimé de maintenance

## 7. Utilisation des Modules Python

### Nettoyage de Données

```python
from src.data_processing.data_cleaner import DataCleaner
import pandas as pd

# Charger les données
df = pd.read_csv('data/raw/ai4i_2020_predictive_maintenance.csv')

# Nettoyer
cleaner = DataCleaner()
df_clean = cleaner.clean_ai4i_maintenance(df)

# Rapport de nettoyage
report = cleaner.generate_report()
print(report)
```

### Intégration de Données

```python
from src.data_processing.data_integrator import DataIntegrator

# Créer l'intégrateur
integrator = DataIntegrator()

# Créer la table de mapping
mapping = integrator.create_mapping_table(df_ai4i, df_supply)

# Intégrer les datasets
df_integrated = integrator.integrate_datasets(df_ai4i, df_supply, mapping)

# Ajouter les features de décision
df_final = integrator.add_decision_features(df_integrated)
```

### Validation de Données

```python
from src.utils.data_validator import DataValidator

validator = DataValidator()
report = validator.validate_dataset(df, "Mon Dataset")
validator.print_validation_report(report)
```

## 8. Prochaines Étapes

Après avoir préparé les données, vous pouvez:

1. **Développer le modèle de prédiction**
   - Utiliser scikit-learn pour créer un modèle de classification
   - Prédire les pannes machines (Machine failure)
   - Évaluer avec précision, rappel, F1-score

2. **Créer le système de décision**
   - Implémenter la logique de décision basée sur Risk_Score et Logistics_Urgency
   - Définir les seuils d'intervention
   - Optimiser les coûts de maintenance

3. **Visualiser les résultats**
   - Créer des dashboards avec Matplotlib/Seaborn
   - Analyser les patterns de pannes
   - Suivre les KPIs de maintenance

## 9. Dépannage

### Erreur: Fichier non trouvé
- Vérifiez que les fichiers CSV sont dans `data/raw/`
- Vérifiez les noms de fichiers (respectez la casse)

### Erreur: Encoding
- Le dataset Supply Chain utilise l'encoding 'latin-1'
- Utilisez: `pd.read_csv('file.csv', encoding='latin-1')`

### Erreur: Mémoire insuffisante
- Le dataset Supply Chain est volumineux (~180k lignes)
- Utilisez: `pd.read_csv('file.csv', low_memory=False)`

## 10. Contact et Support

Pour toute question:
- Mohamed Aziz Mansour
- Rimel Zouari
- Mohamed Ncib
- Groupe DS3

École Polytechnique de Sousse - Année Universitaire 2025-2026
