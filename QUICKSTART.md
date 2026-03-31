# Démarrage Rapide - Maintenance Prédictive 4.0

## Installation en 4 étapes

### Étape 1: Cloner le projet
```bash
git clone <votre-repo>
cd predictive-maintenance
```

### Étape 2: Installer les dépendances
```bash
pip install -r requirements.txt
```

### Étape 3: Télécharger les datasets

#### Option A: Téléchargement automatique (recommandé)
```bash
# Installer Kaggle CLI
pip install kaggle

# Configurer votre API key Kaggle
# 1. Allez sur https://www.kaggle.com/account
# 2. Cliquez sur "Create New API Token"
# 3. Placez kaggle.json dans ~/.kaggle/

# Télécharger les datasets
python scripts/download_datasets.py
```

#### Option B: Téléchargement manuel
1. **AI4I 2020 Predictive Maintenance**
   - https://www.kaggle.com/datasets/stephanmatzka/predictive-maintenance-dataset-ai4i-2020
   - Télécharger `ai4i2020.csv`
   - Renommer en `ai4i_2020_predictive_maintenance.csv`
   - Placer dans `data/raw/`

2. **DataCo Supply Chain**
   - https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis
   - Télécharger `DataCoSupplyChainDataset.csv`
   - Renommer en `dataco_supply_chain.csv`
   - Placer dans `data/raw/`

3. **Machine Predictive Maintenance**
   - https://www.kaggle.com/datasets/shivamb/machine-predictive-maintenance-classification
   - Télécharger `predictive_maintenance.csv`
   - Renommer en `machine_predictive_maintenance.csv`
   - Placer dans `data/raw/`

### Étape 4: Vérifier la configuration
```bash
python setup.py
```

## Utilisation

### Pipeline Automatique
Exécutez le pipeline complet de nettoyage et d'intégration:
```bash
python main.py
```

Résultats dans `data/processed/`:
- `ai4i_cleaned.csv`
- `supply_chain_cleaned.csv`
- `machine_cleaned.csv`
- `integrated_maintenance_data.csv`

### Notebooks Jupyter
Pour une analyse interactive:
```bash
jupyter notebook
```

Ouvrez les notebooks dans l'ordre:
1. `01_data_exploration.ipynb` - Exploration des données
2. `02_data_cleaning.ipynb` - Nettoyage
3. `03_data_integration.ipynb` - Intégration

## Exemple d'Utilisation Python

```python
# Importer les modules
from src.data_processing.data_cleaner import DataCleaner
from src.data_processing.data_integrator import DataIntegrator
import pandas as pd

# Charger les données
df_ai4i = pd.read_csv('data/raw/ai4i_2020_predictive_maintenance.csv')
df_supply = pd.read_csv('data/raw/dataco_supply_chain.csv', encoding='latin-1')

# Nettoyer
cleaner = DataCleaner()
df_ai4i_clean = cleaner.clean_ai4i_maintenance(df_ai4i)
df_supply_clean = cleaner.clean_supply_chain(df_supply)

# Intégrer
integrator = DataIntegrator()
mapping = integrator.create_mapping_table(df_ai4i_clean, df_supply_clean)
df_integrated = integrator.integrate_datasets(df_ai4i_clean, df_supply_clean, mapping)
df_final = integrator.add_decision_features(df_integrated)

# Sauvegarder
df_final.to_csv('data/processed/integrated_maintenance_data.csv', index=False)
print(f"Dataset final: {df_final.shape}")
```

## Résolution de Problèmes

### Erreur: Module not found
```bash
pip install -r requirements.txt
```

### Erreur: Fichier CSV non trouvé
Vérifiez que les fichiers sont dans `data/raw/` avec les bons noms.

### Erreur: Encoding
Pour le dataset Supply Chain, utilisez:
```python
pd.read_csv('file.csv', encoding='latin-1')
```

## Documentation Complète

Pour plus de détails, consultez:
- `GUIDE_UTILISATION.md` - Guide complet
- `README.md` - Vue d'ensemble du projet

## Support

Équipe DS3:
- Mohamed Aziz Mansour
- Rimel Zouari
- Mohamed Ncib

École Polytechnique de Sousse - 2025-2026
