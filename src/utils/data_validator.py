"""
Module de validation de la qualité des données
"""

import pandas as pd
import numpy as np
from typing import Dict, List


class DataValidator:
    """Classe pour valider la qualité des données"""
    
    @staticmethod
    def validate_dataset(df: pd.DataFrame, dataset_name: str) -> Dict:
        """
        Valide un dataset et retourne un rapport de qualité
        """
        report = {
            'dataset_name': dataset_name,
            'total_rows': len(df),
            'total_columns': len(df.columns),
            'missing_values': {},
            'duplicates': 0,
            'data_types': {},
            'quality_score': 0
        }
        
        # 1. Valeurs manquantes
        missing = df.isnull().sum()
        report['missing_values'] = {
            col: {'count': int(count), 'percentage': f"{(count/len(df)*100):.2f}%"}
            for col, count in missing.items() if count > 0
        }
        
        # 2. Doublons
        report['duplicates'] = int(df.duplicated().sum())
        
        # 3. Types de données
        report['data_types'] = {col: str(dtype) for col, dtype in df.dtypes.items()}
        
        # 4. Score de qualité (0-100)
        missing_score = 100 - (sum(missing) / (len(df) * len(df.columns)) * 100)
        duplicate_score = 100 - (report['duplicates'] / len(df) * 100)
        report['quality_score'] = (missing_score + duplicate_score) / 2
        
        return report
    
    @staticmethod
    def print_validation_report(report: Dict):
        """
        Affiche un rapport de validation formaté
        """
        print(f"\n{'='*60}")
        print(f"RAPPORT DE VALIDATION: {report['dataset_name']}")
        print(f"{'='*60}")
        print(f"Lignes: {report['total_rows']:,}")
        print(f"Colonnes: {report['total_columns']}")
        print(f"Score de Qualité: {report['quality_score']:.2f}/100")
        print(f"\nValeurs Manquantes:")
        if report['missing_values']:
            for col, info in report['missing_values'].items():
                print(f"  - {col}: {info['count']} ({info['percentage']})")
        else:
            print("  Aucune valeur manquante")
        print(f"\nDoublons: {report['duplicates']}")
        print(f"{'='*60}\n")
