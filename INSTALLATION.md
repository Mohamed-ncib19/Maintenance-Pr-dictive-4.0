# Guide d'Installation - Maintenance Prédictive 4.0

## Étapes d'Installation

### Étape 1: Installer les dépendances Python

```powershell
pip install -r requirements.txt
```

Si vous avez des problèmes, essayez:
```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Étape 2: Vérifier l'installation

```powershell
python test_installation.py
```

Vous devriez voir tous les tests "REUSSI" sauf les datasets.

### Étape 3: Télécharger les datasets

#### Option A: Téléchargement Manuel (Recommandé pour Windows)

1. **AI4I 2020 Predictive Maintenance**
   - Allez sur: https://www.kaggle.com/datasets/stephanmatzka/predictive-maintenance-dataset-ai4i-2020
   - Cliquez sur "Download" (vous devez être connecté à Kaggle)
   - Extrayez le fichier `ai4i2020.csv`
   - Renommez-le en `ai4i_2020_predictive_maintenance.csv`
   - Placez-le dans `data/raw/`

2. **DataCo Supply Chain**
   - Allez sur: https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis
   - Téléchargez `DataCoSupplyChainDataset.csv`
   - Renommez-le en `dataco_supply_chain.csv`
   - Placez-le dans `data/raw/`

3. **Machine Predictive Maintenance**
   - Allez sur: https://www.kaggle.com/datasets/shivamb/machine-predictive-maintenance-classification
   - Téléchargez `predictive_maintenance.csv`
   - Renommez-le en `machine_predictive_maintenance.csv`
   - Placez-le dans `data/raw/`

#### Option B: Téléchargement Automatique (avec Kaggle CLI)

Si vous préférez utiliser Kaggle CLI:

```powershell
# Installer Kaggle CLI
pip install kaggle

# Configurer l'API key
# 1. Allez sur https://www.kaggle.com/account
# 2. Cliquez sur "Create New API Token"
# 3. Téléchargez kaggle.json
# 4. Placez-le dans C:\Users\<votre-nom>\.kaggle\kaggle.json

# Télécharger les datasets
python scripts/download_datasets.py
```

### Étape 4: Vérifier que tout est prêt

```powershell
python setup.py
```

Vous devriez voir:
```
Votre environnement est pret!
```

### Étape 5: Exécuter le pipeline

```powershell
python main.py
```

## Résolution de Problèmes

### Erreur: "No module named 'pandas'"
**Solution**: Installez les dépendances
```powershell
pip install -r requirements.txt
```

### Erreur: "pip n'est pas reconnu"
**Solution**: Ajoutez Python au PATH ou utilisez:
```powershell
python -m pip install -r requirements.txt
```

### Erreur: "Permission denied"
**Solution**: Exécutez PowerShell en tant qu'administrateur ou utilisez:
```powershell
pip install --user -r requirements.txt
```

### Les datasets ne se téléchargent pas automatiquement
**Solution**: Téléchargez-les manuellement depuis Kaggle (Option A ci-dessus)

### Erreur d'encodage avec le dataset Supply Chain
**Solution**: Le code gère déjà cela avec `encoding='latin-1'`

## Vérification Finale

Après l'installation, votre structure devrait ressembler à:

```
Maintenance_Prédictive_4.0/
├── data/
│   ├── raw/
│   │   ├── ai4i_2020_predictive_maintenance.csv
│   │   ├── dataco_supply_chain.csv
│   │   └── machine_predictive_maintenance.csv
│   ├── processed/  (sera créé automatiquement)
│   └── mapping/    (sera créé automatiquement)
├── src/
├── notebooks/
├── config/
├── scripts/
└── main.py
```

## Commandes Utiles

```powershell
# Vérifier la version de Python
python --version

# Vérifier les packages installés
pip list

# Vérifier l'installation complète
python test_installation.py

# Configurer l'environnement
python setup.py

# Exécuter le pipeline
python main.py

# Lancer Jupyter
jupyter notebook
```

## Support

Si vous rencontrez des problèmes:
1. Vérifiez que Python 3.8+ est installé
2. Vérifiez que pip est à jour: `python -m pip install --upgrade pip`
3. Consultez GUIDE_UTILISATION.md pour plus de détails
4. Contactez l'équipe DS3

Équipe:
- Mohamed Aziz Mansour
- Rimel Zouari
- Mohamed Ncib

École Polytechnique de Sousse - 2025-2026
