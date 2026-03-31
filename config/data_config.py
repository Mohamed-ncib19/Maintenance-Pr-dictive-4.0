"""
Configuration pour les chemins et paramètres des datasets
"""

# Chemins des données brutes
RAW_DATA_PATHS = {
    'ai4i_maintenance': 'data/raw/ai4i_2020_predictive_maintenance.csv',
    'dataco_supply_chain': 'data/raw/dataco_supply_chain.csv',
    'machine_maintenance': 'data/raw/machine_predictive_maintenance.csv'
}

# Chemins des données nettoyées
PROCESSED_DATA_PATHS = {
    'ai4i_cleaned': 'data/processed/ai4i_cleaned.csv',
    'supply_chain_cleaned': 'data/processed/supply_chain_cleaned.csv',
    'machine_cleaned': 'data/processed/machine_cleaned.csv',
    'mapping_table': 'data/mapping/product_category_mapping.csv',
    'integrated_data': 'data/processed/integrated_maintenance_data.csv'
}

# Colonnes attendues pour chaque dataset
EXPECTED_COLUMNS = {
    'ai4i_maintenance': [
        'UDI', 'Product ID', 'Type', 'Air temperature [K]', 
        'Process temperature [K]', 'Rotational speed [rpm]', 
        'Torque [Nm]', 'Tool wear [min]', 'Machine failure'
    ],
    'supply_chain': [
        'Product Name', 'Category Name', 'Days for shipping (real)',
        'Shipping Mode', 'Product Price', 'Order Status'
    ]
}

# Seuils de qualité des données
QUALITY_THRESHOLDS = {
    'missing_threshold': 0.3,  # 30% max de valeurs manquantes
    'duplicate_threshold': 0.05  # 5% max de doublons
}
