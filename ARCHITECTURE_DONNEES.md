# Architecture des Données - Maintenance Prédictive 4.0

## Vue d'Ensemble

Ce document décrit l'architecture des données du projet, incluant les sources, les transformations et les relations entre les datasets.

## 1. Sources de Données

### 1.1 AI4I 2020 Predictive Maintenance Dataset
**Source**: https://www.kaggle.com/datasets/stephanmatzka/predictive-maintenance-dataset-ai4i-2020

**Description**: Données synthétiques reflétant des scénarios réels de maintenance industrielle.

**Colonnes principales**:
- `UDI`: Identifiant unique (1-10000)
- `Product ID`: Identifiant produit (L/M/H + numéro de série)
- `Type`: Type de produit (L=Low, M=Medium, H=High quality)
- `Air temperature [K]`: Température ambiante (295-305 K)
- `Process temperature [K]`: Température de processus (305-315 K)
- `Rotational speed [rpm]`: Vitesse de rotation (1168-2886 rpm)
- `Torque [Nm]`: Couple (3.8-76.6 Nm)
- `Tool wear [min]`: Usure de l'outil (0-253 min)
- `Machine failure`: Label de panne (0=Non, 1=Oui)
- `TWF, HDF, PWF, OSF, RNF`: Types de pannes spécifiques

**Taille**: ~10,000 lignes

### 1.2 DataCo Smart Supply Chain Dataset
**Source**: https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis

**Description**: Données de chaîne d'approvisionnement pour l'analyse big data.

**Colonnes utilisées**:
- `Product Name`: Nom du produit
- `Category Name`: Catégorie du produit
- `Days for shipping (real)`: Délai de livraison réel (jours)
- `Days for shipment (scheduled)`: Délai prévu
- `Shipping Mode`: Mode d'expédition
- `Product Price`: Prix du produit
- `Order Status`: Statut de la commande
- `Late_delivery_risk`: Risque de retard

**Taille**: ~180,000 lignes

### 1.3 Machine Predictive Maintenance Classification
**Source**: https://www.kaggle.com/datasets/shivamb/machine-predictive-maintenance-classification

**Description**: Dataset de validation avec features additionnelles.

**Colonnes**:
- Features similaires au dataset AI4I
- Utilisé pour validation croisée

**Taille**: ~10,000 lignes

## 2. Architecture de Traitement

```
┌─────────────────────────────────────────────────────────────┐
│                    DONNÉES BRUTES (data/raw/)                │
├─────────────────────────────────────────────────────────────┤
│  1. ai4i_2020_predictive_maintenance.csv                    │
│  2. dataco_supply_chain.csv                                 │
│  3. machine_predictive_maintenance.csv                      │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                  NETTOYAGE (DataCleaner)                     │
├─────────────────────────────────────────────────────────────┤
│  - Suppression des doublons                                 │
│  - Gestion des valeurs manquantes                           │
│  - Validation des types de données                          │
│  - Suppression des outliers (méthode IQR)                   │
│  - Normalisation des chaînes de caractères                  │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│              DONNÉES NETTOYÉES (data/processed/)             │
├─────────────────────────────────────────────────────────────┤
│  1. ai4i_cleaned.csv                                        │
│  2. supply_chain_cleaned.csv                                │
│  3. machine_cleaned.csv                                     │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│              TABLE DE MAPPING (data/mapping/)                │
├─────────────────────────────────────────────────────────────┤
│  product_category_mapping.csv                               │
│  - Product_ID → Category_Name                               │
│  - Pont entre données techniques et logistiques             │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│              INTÉGRATION (DataIntegrator)                    │
├─────────────────────────────────────────────────────────────┤
│  1. Jointure AI4I + Mapping (sur Product_ID)                │
│  2. Agrégation Supply Chain (par Category_Name)             │
│  3. Jointure avec données agrégées                          │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│           ENRICHISSEMENT (Features de Décision)              │
├─────────────────────────────────────────────────────────────┤
│  - Risk_Score: Score de risque technique                    │
│  - Logistics_Urgency: Urgence logistique                    │
│  - Estimated_Maintenance_Cost: Coût estimé                  │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│           DATASET FINAL (data/processed/)                    │
├─────────────────────────────────────────────────────────────┤
│  integrated_maintenance_data.csv                            │
│  - Données techniques + logistiques + décision              │
└─────────────────────────────────────────────────────────────┘
```

## 3. Schéma de Données Final

### 3.1 Features Techniques (AI4I)
```
UDI                         : int64
Product ID                  : object
Type                        : object
Air temperature [K]         : float64
Process temperature [K]     : float64
Rotational speed [rpm]      : float64
Torque [Nm]                 : float64
Tool wear [min]             : float64
Machine failure             : int64
Temp_Diff                   : float64  (dérivée)
```

### 3.2 Features Logistiques (Supply Chain agrégées)
```
Category_Name                       : object
Days for shipping (real)_mean       : float64
Days for shipping (real)_max        : float64
Product Price_mean                  : float64
Product Price_std                   : float64
```

### 3.3 Features de Décision (créées)
```
Risk_Score                  : float64  (0-1)
Logistics_Urgency           : category (LOW/MEDIUM/HIGH)
Estimated_Maintenance_Cost  : float64
```

## 4. Relations entre Datasets

### 4.1 Clé de Jointure Primaire
```
AI4I.Product_ID → Mapping.Product_ID → Mapping.Category_Name → Supply_Chain.Category_Name
```

### 4.2 Type de Jointure
- **AI4I ← Mapping**: LEFT JOIN (garder toutes les machines)
- **Résultat ← Supply Chain**: LEFT JOIN (garder toutes les machines même sans données logistiques)

### 4.3 Agrégation Supply Chain
Les données supply chain sont agrégées par catégorie:
```python
supply_agg = supply_df.groupby('Category_Name').agg({
    'Days for shipping (real)': ['mean', 'max'],
    'Product Price': ['mean', 'std']
})
```

## 5. Règles de Nettoyage

### 5.1 AI4I Dataset
- Suppression des doublons complets
- Suppression des lignes avec valeurs manquantes
- Conversion des colonnes numériques en float64
- Suppression des outliers (IQR × 3) pour température
- Création de Temp_Diff = Process temp - Air temp

### 5.2 Supply Chain Dataset
- Suppression des doublons
- Suppression si Product Name ou Category Name manquant
- Normalisation: UPPER() et strip() pour les noms
- Validation: Days for shipping >= 0
- Validation: Product Price > 0

### 5.3 Machine Maintenance Dataset
- Suppression des doublons
- Suppression des valeurs manquantes
- Conversion des colonnes numériques

## 6. Calcul des Features de Décision

### 6.1 Risk_Score
```python
Risk_Score = (Tool_wear_normalized × 0.5) + (Torque_normalized × 0.5)
```
Où normalized = valeur / max(valeur)

### 6.2 Logistics_Urgency
```python
if Days_for_shipping_mean <= 3:
    Logistics_Urgency = 'LOW'
elif Days_for_shipping_mean <= 7:
    Logistics_Urgency = 'MEDIUM'
else:
    Logistics_Urgency = 'HIGH'
```

### 6.3 Estimated_Maintenance_Cost
```python
Estimated_Maintenance_Cost = Product_Price_mean × (1 + Machine_failure × 2)
```
- Si pas de panne: coût = prix moyen
- Si panne: coût = prix moyen × 3

## 7. Qualité des Données

### 7.1 Métriques de Qualité
- Taux de complétude: % de valeurs non manquantes
- Taux de doublons: % de lignes dupliquées
- Score de qualité: (100 - % manquant + 100 - % doublons) / 2

### 7.2 Seuils Acceptables
- Valeurs manquantes: < 30%
- Doublons: < 5%
- Score de qualité: > 80/100

## 8. Volumétrie

### Avant Nettoyage
- AI4I: ~10,000 lignes
- Supply Chain: ~180,000 lignes
- Machine: ~10,000 lignes

### Après Nettoyage (estimé)
- AI4I: ~9,500 lignes (95% conservation)
- Supply Chain: ~170,000 lignes (94% conservation)
- Machine: ~9,800 lignes (98% conservation)

### Dataset Final
- Lignes: ~9,500 (basé sur AI4I)
- Colonnes: ~20-25 (techniques + logistiques + décision)

## 9. Format de Stockage

Tous les fichiers sont stockés en CSV:
- Encodage: UTF-8 (sauf Supply Chain: latin-1)
- Séparateur: virgule (,)
- Index: Non inclus
- Header: Oui

## 10. Évolution Future

### Phase 2 (à venir)
- Ajout de données temps réel via API
- Intégration de données météo
- Historique de maintenance
- Données de coûts réels

### Phase 3 (à venir)
- Base de données relationnelle (PostgreSQL)
- Data warehouse pour analytics
- Pipeline ETL automatisé
- Versioning des données (DVC)
