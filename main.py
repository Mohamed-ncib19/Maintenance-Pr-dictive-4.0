"""
Script principal pour le pipeline de maintenance prédictive
"""

import pandas as pd
import sys
from pathlib import Path

# Ajouter le répertoire src au path
sys.path.append(str(Path(__file__).parent))

from src.data_processing.data_cleaner import DataCleaner
from src.data_processing.data_integrator import DataIntegrator
from src.utils.data_validator import DataValidator
from config.data_config import RAW_DATA_PATHS, PROCESSED_DATA_PATHS


def main():
    """
    Pipeline complet de traitement des données
    """
    print("="*70)
    print("MAINTENANCE PRÉDICTIVE 4.0 - PIPELINE DE DONNÉES")
    print("="*70)
    
    # Étape 1: Chargement des données brutes
    print("\nÉTAPE 1: Chargement des données brutes...")
    try:
        df_ai4i = pd.read_csv(RAW_DATA_PATHS['ai4i_maintenance'])
        df_supply = pd.read_csv(RAW_DATA_PATHS['dataco_supply_chain'], encoding='latin-1')
        df_machine = pd.read_csv(RAW_DATA_PATHS['machine_maintenance'])
        print("Tous les datasets chargés avec succès")
    except FileNotFoundError as e:
        print(f"Erreur: {e}")
        print("Veuillez placer les fichiers CSV dans le dossier data/raw/")
        return
    
    # Étape 2: Validation initiale
    print("\nÉTAPE 2: Validation initiale...")
    validator = DataValidator()
    for name, df in [("AI4I", df_ai4i), ("Supply Chain", df_supply), ("Machine", df_machine)]:
        report = validator.validate_dataset(df, name)
        validator.print_validation_report(report)
    
    # Étape 3: Nettoyage
    print("\nÉTAPE 3: Nettoyage des données...")
    cleaner = DataCleaner()
    df_ai4i_clean = cleaner.clean_ai4i_maintenance(df_ai4i)
    df_supply_clean = cleaner.clean_supply_chain(df_supply)
    df_machine_clean = cleaner.clean_machine_maintenance(df_machine)
    
    # Rapport de nettoyage
    print("\nRapport de nettoyage:")
    cleaning_report = cleaner.generate_report()
    print(cleaning_report.to_string(index=False))
    
    # Étape 4: Intégration
    print("\nÉTAPE 4: Intégration des datasets...")
    integrator = DataIntegrator()
    mapping_table = integrator.create_mapping_table(df_ai4i_clean, df_supply_clean)
    df_integrated = integrator.integrate_datasets(df_ai4i_clean, df_supply_clean, mapping_table)
    df_final = integrator.add_decision_features(df_integrated)
    
    # Étape 5: Sauvegarde
    print("\nÉTAPE 5: Sauvegarde des données traitées...")
    
    # Créer les dossiers si nécessaire
    Path('data/processed').mkdir(parents=True, exist_ok=True)
    Path('data/mapping').mkdir(parents=True, exist_ok=True)
    
    df_ai4i_clean.to_csv(PROCESSED_DATA_PATHS['ai4i_cleaned'], index=False)
    df_supply_clean.to_csv(PROCESSED_DATA_PATHS['supply_chain_cleaned'], index=False)
    df_machine_clean.to_csv(PROCESSED_DATA_PATHS['machine_cleaned'], index=False)
    mapping_table.to_csv(PROCESSED_DATA_PATHS['mapping_table'], index=False)
    df_final.to_csv(PROCESSED_DATA_PATHS['integrated_data'], index=False)
    
    print("Tous les fichiers sauvegardés")
    
    # Résumé final
    print("\n" + "="*70)
    print("PIPELINE TERMINÉ AVEC SUCCÈS")
    print("="*70)
    print(f"\nRésumé:")
    print(f"  - Dataset AI4I nettoyé: {len(df_ai4i_clean)} lignes")
    print(f"  - Dataset Supply Chain nettoyé: {len(df_supply_clean)} lignes")
    print(f"  - Dataset Machine nettoyé: {len(df_machine_clean)} lignes")
    print(f"  - Table de mapping: {len(mapping_table)} entrées")
    print(f"  - Dataset intégré final: {len(df_final)} lignes, {len(df_final.columns)} colonnes")
    print(f"\nFichiers disponibles dans:")
    print(f"  - data/processed/")
    print(f"  - data/mapping/")
    print("\nProchaines étapes:")
    print("  1. Ouvrir les notebooks Jupyter pour l'analyse")
    print("  2. Développer le modèle de prédiction")
    print("  3. Créer le système de décision intelligent")


if __name__ == "__main__":
    main()
