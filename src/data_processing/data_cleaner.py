"""
Module de nettoyage des données pour la maintenance prédictive
"""

import pandas as pd
import numpy as np
from typing import Dict, Tuple
import warnings
warnings.filterwarnings('ignore')


class DataCleaner:
    """Classe pour nettoyer et préparer les datasets"""
    
    def __init__(self):
        self.cleaning_report = {}
    
    def clean_ai4i_maintenance(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Nettoie le dataset AI4I 2020 Predictive Maintenance
        """
        print("Nettoyage du dataset AI4I Maintenance...")
        df_clean = df.copy()
        initial_rows = len(df_clean)
        
        # 1. Supprimer les doublons
        df_clean = df_clean.drop_duplicates()
        duplicates_removed = initial_rows - len(df_clean)
        
        # 2. Gérer les valeurs manquantes
        missing_before = df_clean.isnull().sum().sum()
        df_clean = df_clean.dropna()
        missing_removed = missing_before
        
        # 3. Valider les types de données
        if 'Air temperature [K]' in df_clean.columns:
            df_clean['Air temperature [K]'] = pd.to_numeric(df_clean['Air temperature [K]'], errors='coerce')
        if 'Process temperature [K]' in df_clean.columns:
            df_clean['Process temperature [K]'] = pd.to_numeric(df_clean['Process temperature [K]'], errors='coerce')
        if 'Rotational speed [rpm]' in df_clean.columns:
            df_clean['Rotational speed [rpm]'] = pd.to_numeric(df_clean['Rotational speed [rpm]'], errors='coerce')
        if 'Torque [Nm]' in df_clean.columns:
            df_clean['Torque [Nm]'] = pd.to_numeric(df_clean['Torque [Nm]'], errors='coerce')
        if 'Tool wear [min]' in df_clean.columns:
            df_clean['Tool wear [min]'] = pd.to_numeric(df_clean['Tool wear [min]'], errors='coerce')
        
        # 4. Supprimer les outliers extrêmes (méthode IQR)
        df_clean = self._remove_outliers(df_clean, ['Air temperature [K]', 'Process temperature [K]'])
        
        # 5. Créer des features dérivées
        if 'Air temperature [K]' in df_clean.columns and 'Process temperature [K]' in df_clean.columns:
            df_clean['Temp_Diff'] = df_clean['Process temperature [K]'] - df_clean['Air temperature [K]']
        
        self.cleaning_report['ai4i'] = {
            'initial_rows': initial_rows,
            'final_rows': len(df_clean),
            'duplicates_removed': duplicates_removed,
            'missing_values_handled': missing_removed,
            'rows_removed': initial_rows - len(df_clean)
        }
        
        print(f"Nettoyage terminé: {initial_rows} -> {len(df_clean)} lignes")
        return df_clean

    
    def clean_supply_chain(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Nettoie le dataset DataCo Supply Chain
        """
        print("Nettoyage du dataset Supply Chain...")
        df_clean = df.copy()
        initial_rows = len(df_clean)
        
        # 1. Supprimer les doublons
        df_clean = df_clean.drop_duplicates()
        
        # 2. Gérer les valeurs manquantes
        df_clean = df_clean.dropna(subset=['Product Name', 'Category Name'])
        
        # 3. Normaliser les noms de produits et catégories
        if 'Product Name' in df_clean.columns:
            df_clean['Product Name'] = df_clean['Product Name'].str.strip().str.upper()
        if 'Category Name' in df_clean.columns:
            df_clean['Category Name'] = df_clean['Category Name'].str.strip().str.upper()
        
        # 4. Valider les délais de livraison
        if 'Days for shipping (real)' in df_clean.columns:
            df_clean['Days for shipping (real)'] = pd.to_numeric(df_clean['Days for shipping (real)'], errors='coerce')
            df_clean = df_clean[df_clean['Days for shipping (real)'] >= 0]
        
        # 5. Valider les prix
        if 'Product Price' in df_clean.columns:
            df_clean['Product Price'] = pd.to_numeric(df_clean['Product Price'], errors='coerce')
            df_clean = df_clean[df_clean['Product Price'] > 0]
        
        self.cleaning_report['supply_chain'] = {
            'initial_rows': initial_rows,
            'final_rows': len(df_clean),
            'rows_removed': initial_rows - len(df_clean)
        }
        
        print(f"Nettoyage terminé: {initial_rows} -> {len(df_clean)} lignes")
        return df_clean
    
    def clean_machine_maintenance(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Nettoie le dataset Machine Predictive Maintenance
        """
        print("Nettoyage du dataset Machine Maintenance...")
        df_clean = df.copy()
        initial_rows = len(df_clean)
        
        # 1. Supprimer les doublons
        df_clean = df_clean.drop_duplicates()
        
        # 2. Gérer les valeurs manquantes
        df_clean = df_clean.dropna()
        
        # 3. Valider les colonnes numériques
        numeric_cols = df_clean.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            df_clean[col] = pd.to_numeric(df_clean[col], errors='coerce')
        
        df_clean = df_clean.dropna()
        
        self.cleaning_report['machine_maintenance'] = {
            'initial_rows': initial_rows,
            'final_rows': len(df_clean),
            'rows_removed': initial_rows - len(df_clean)
        }
        
        print(f"Nettoyage terminé: {initial_rows} -> {len(df_clean)} lignes")
        return df_clean
    
    def _remove_outliers(self, df: pd.DataFrame, columns: list) -> pd.DataFrame:
        """
        Supprime les outliers en utilisant la méthode IQR
        """
        df_clean = df.copy()
        for col in columns:
            if col in df_clean.columns:
                Q1 = df_clean[col].quantile(0.25)
                Q3 = df_clean[col].quantile(0.75)
                IQR = Q3 - Q1
                lower_bound = Q1 - 3 * IQR
                upper_bound = Q3 + 3 * IQR
                df_clean = df_clean[(df_clean[col] >= lower_bound) & (df_clean[col] <= upper_bound)]
        return df_clean
    
    def generate_report(self) -> pd.DataFrame:
        """
        Génère un rapport de nettoyage
        """
        report_data = []
        for dataset, stats in self.cleaning_report.items():
            report_data.append({
                'Dataset': dataset,
                'Lignes Initiales': stats['initial_rows'],
                'Lignes Finales': stats['final_rows'],
                'Lignes Supprimées': stats['rows_removed'],
                'Taux de Conservation': f"{(stats['final_rows']/stats['initial_rows']*100):.2f}%"
            })
        return pd.DataFrame(report_data)
