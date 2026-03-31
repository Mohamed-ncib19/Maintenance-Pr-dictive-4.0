# Maintenance Prédictive 4.0
## Une Approche Intégrée pour la Décision Industrielle

### Vue d'Ensemble
Ce projet intègre des données de capteurs IoT et de chaîne d'approvisionnement pour optimiser les décisions de maintenance industrielle. En combinant l'état technique des machines avec les contraintes logistiques, le système détermine le moment optimal pour intervenir.

### Datasets Utilisés
1. **AI4I 2020 Predictive Maintenance** - Données capteurs et pannes
   - Lien: https://www.kaggle.com/datasets/stephanmatzka/predictive-maintenance-dataset-ai4i-2020
   
2. **DataCo Supply Chain** - Données logistiques
   - Lien: https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis
   
3. **Machine Predictive Maintenance Classification** - Données de validation
   - Lien: https://www.kaggle.com/datasets/shivamb/machine-predictive-maintenance-classification

### Installation Rapide

```bash
# 1. Cloner le projet
git clone <votre-repo>
cd predictive-maintenance

# 2. Installer les dépendances
pip install -r requirements.txt

# 3. Télécharger les datasets
# Option A: Automatique (nécessite Kaggle CLI configuré)
python scripts/download_datasets.py

# Option B: Manuel
# Téléchargez les datasets depuis les liens ci-dessus
# Placez-les dans data/raw/ selon les instructions dans GUIDE_UTILISATION.md

# 4. Exécuter le pipeline
python main.py
```

### Structure du Projet
```
predictive-maintenance/
├── data/
│   ├── raw/                    # Données brutes (à télécharger)
│   ├── processed/              # Données nettoyées
│   └── mapping/                # Tables de mapping
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_data_cleaning.ipynb
│   └── 03_data_integration.ipynb
├── src/
│   ├── data_processing/
│   │   ├── data_cleaner.py
│   │   └── data_integrator.py
│   └── utils/
│       └── data_validator.py
├── scripts/
│   └── download_datasets.py
├── config/
│   └── data_config.py
├── main.py
├── requirements.txt
└── GUIDE_UTILISATION.md
```

### Utilisation

#### Pipeline Automatique
```bash
python main.py
```

#### Notebooks Interactifs
```bash
jupyter notebook
```
Ouvrez les notebooks dans l'ordre: 01 → 02 → 03

### Résultats

Le pipeline génère:
- Datasets nettoyés (sans doublons, valeurs manquantes, outliers)
- Table de mapping produit-catégorie
- Dataset intégré avec features de décision:
  - **Risk_Score**: Score de risque technique (0-1)
  - **Logistics_Urgency**: Urgence logistique (LOW/MEDIUM/HIGH)
  - **Estimated_Maintenance_Cost**: Coût estimé

### Documentation

Consultez `GUIDE_UTILISATION.md` pour:
- Instructions détaillées de téléchargement des datasets
- Guide d'utilisation des modules Python
- Exemples de code
- Dépannage

### Équipe
- Mohamed Aziz Mansour
- Rimel Zouari
- Mohamed Ncib
- Groupe DS3

École Polytechnique de Sousse - Année Universitaire 2025-2026
