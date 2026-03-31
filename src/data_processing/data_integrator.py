"""
Module d'intégration des datasets pour la maintenance prédictive
"""

import pandas as pd
import numpy as np
from typing import Dict, Tuple


class DataIntegrator:
    """Classe pour intégrer les différents datasets"""
    
    def __init__(self):
        self.mapping_table = None
    
    def create_mapping_table(self, ai4i_df: pd.DataFrame, supply_df: pd.DataFrame) -> pd.DataFrame:
        """
        Crée une table de mapping entre Product ID et Category
        """
        print("Création de la table de mapping...")
        
        # Extraire les Product IDs uniques du dataset AI4I
        if 'Product ID' in ai4i_df.columns:
            product_ids = ai4i_df['Product ID'].unique()
        else:
            product_ids = [f"P{i}" for i in range(1, 101)]
        
        # Extraire les catégories uniques du supply chain
        if 'Category Name' in supply_df.columns:
            categories = supply_df['Category Name'].unique()
        else:
            categories = ['CATEGORY_A', 'CATEGORY_B', 'CATEGORY_C']
        
        # Créer le mapping (simulation intelligente)
        mapping_data = []
        for i, product_id in enumerate(product_ids):
            category = categories[i % len(categories)]
            mapping_data.append({
                'Product_ID': product_id,
                'Category_Name': category,
                'Mapping_Type': 'AUTO_GENERATED'
            })
        
        self.mapping_table = pd.DataFrame(mapping_data)
        print(f"Table de mapping créée: {len(self.mapping_table)} entrées")
        return self.mapping_table
    
    def integrate_datasets(self, 
                          ai4i_df: pd.DataFrame, 
                          supply_df: pd.DataFrame,
                          mapping_df: pd.DataFrame = None) -> pd.DataFrame:
        """
        Intègre les datasets AI4I et Supply Chain via la table de mapping
        """
        print("Intégration des datasets...")
        
        if mapping_df is None:
            mapping_df = self.mapping_table
        
        # Étape 1: Joindre AI4I avec Mapping
        if 'Product ID' in ai4i_df.columns:
            df_merged = ai4i_df.merge(
                mapping_df, 
                left_on='Product ID', 
                right_on='Product_ID', 
                how='left'
            )
        else:
            df_merged = ai4i_df.copy()
            df_merged['Category_Name'] = 'DEFAULT_CATEGORY'
        
        # Étape 2: Agréger les données supply chain par catégorie
        supply_agg = self._aggregate_supply_chain(supply_df)
        
        # Normaliser le nom de colonne pour la jointure
        if 'Category Name' in supply_agg.columns:
            supply_agg = supply_agg.rename(columns={'Category Name': 'Category_Name'})
        
        # Étape 3: Joindre avec les données supply chain agrégées
        df_integrated = df_merged.merge(
            supply_agg,
            on='Category_Name',
            how='left'
        )
        
        print(f"Intégration terminée: {len(df_integrated)} lignes")
        return df_integrated
    
    def _aggregate_supply_chain(self, supply_df: pd.DataFrame) -> pd.DataFrame:
        """
        Agrège les données supply chain par catégorie
        """
        agg_dict = {}
        
        if 'Days for shipping (real)' in supply_df.columns:
            agg_dict['Days for shipping (real)'] = ['mean', 'max']
        if 'Product Price' in supply_df.columns:
            agg_dict['Product Price'] = ['mean', 'std']
        
        if not agg_dict:
            group_col = 'Category_Name' if 'Category_Name' in supply_df.columns else 'Category Name'
            return pd.DataFrame({group_col: []})
        
        group_col = 'Category_Name' if 'Category_Name' in supply_df.columns else 'Category Name'
        supply_agg = supply_df.groupby(group_col).agg(agg_dict).reset_index()
        
        # Aplatir les colonnes multi-niveaux
        supply_agg.columns = ['_'.join(col).strip('_') if col[1] else col[0] 
                              for col in supply_agg.columns.values]
        
        return supply_agg
    
    def add_decision_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Ajoute des features pour la prise de décision
        """
        print("Ajout des features de décision...")
        df_enhanced = df.copy()
        
        # Feature 1: Niveau de risque basé sur les capteurs
        if all(col in df_enhanced.columns for col in ['Tool wear [min]', 'Torque [Nm]']):
            df_enhanced['Risk_Score'] = (
                (df_enhanced['Tool wear [min]'] / df_enhanced['Tool wear [min]'].max()) * 0.5 +
                (df_enhanced['Torque [Nm]'] / df_enhanced['Torque [Nm]'].max()) * 0.5
            )
        
        # Feature 2: Urgence logistique
        if 'Days for shipping (real)_mean' in df_enhanced.columns:
            df_enhanced['Logistics_Urgency'] = pd.cut(
                df_enhanced['Days for shipping (real)_mean'],
                bins=[0, 3, 7, float('inf')],
                labels=['LOW', 'MEDIUM', 'HIGH']
            )
        
        # Feature 3: Coût estimé de maintenance (basé sur le risque, pas sur la panne)
        if 'Product Price_mean' in df_enhanced.columns and 'Risk_Score' in df_enhanced.columns:
            df_enhanced['Estimated_Maintenance_Cost'] = (
                df_enhanced['Product Price_mean'] * 
                (1 + df_enhanced['Risk_Score'] * 2)  # Risque élevé = coût x3
            )
        
        print(f"Features ajoutées")
        return df_enhanced
