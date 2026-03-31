"""
Script pour télécharger automatiquement les datasets depuis Kaggle
Nécessite l'installation de kaggle CLI et la configuration de l'API key
"""

import os
import subprocess
from pathlib import Path

# Configuration
DATASETS = {
    'ai4i': {
        'kaggle_id': 'stephanmatzka/predictive-maintenance-dataset-ai4i-2020',
        'original_file': 'ai4i2020.csv',
        'target_file': 'ai4i_2020_predictive_maintenance.csv'
    },
    'supply_chain': {
        'kaggle_id': 'shashwatwork/dataco-smart-supply-chain-for-big-data-analysis',
        'original_file': 'DataCoSupplyChainDataset.csv',
        'target_file': 'dataco_supply_chain.csv'
    },
    'machine': {
        'kaggle_id': 'shivamb/machine-predictive-maintenance-classification',
        'original_file': 'predictive_maintenance.csv',
        'target_file': 'machine_predictive_maintenance.csv'
    }
}

RAW_DATA_DIR = Path('data/raw')


def check_kaggle_installed():
    """Vérifie si Kaggle CLI est installé"""
    try:
        subprocess.run(['kaggle', '--version'], capture_output=True, check=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False


def download_dataset(dataset_info):
    """Télécharge un dataset depuis Kaggle"""
    kaggle_id = dataset_info['kaggle_id']
    original_file = dataset_info['original_file']
    target_file = dataset_info['target_file']
    
    print(f"\nTéléchargement de {kaggle_id}...")
    
    # Télécharger le dataset
    cmd = ['kaggle', 'datasets', 'download', '-d', kaggle_id, '-p', str(RAW_DATA_DIR), '--unzip']
    
    try:
        subprocess.run(cmd, check=True)
        print(f"Téléchargement réussi")
        
        # Renommer le fichier si nécessaire
        original_path = RAW_DATA_DIR / original_file
        target_path = RAW_DATA_DIR / target_file
        
        if original_path.exists() and original_file != target_file:
            original_path.rename(target_path)
            print(f"Fichier renommé: {target_file}")
        
        return True
    except subprocess.CalledProcessError as e:
        print(f"Erreur lors du téléchargement: {e}")
        return False


def main():
    """Fonction principale"""
    print("="*70)
    print("TÉLÉCHARGEMENT DES DATASETS KAGGLE")
    print("="*70)
    
    # Vérifier Kaggle CLI
    if not check_kaggle_installed():
        print("\nERREUR: Kaggle CLI n'est pas installé")
        print("\nPour installer:")
        print("  pip install kaggle")
        print("\nPuis configurez votre API key:")
        print("  1. Allez sur https://www.kaggle.com/account")
        print("  2. Cliquez sur 'Create New API Token'")
        print("  3. Placez le fichier kaggle.json dans ~/.kaggle/")
        print("  4. Sur Linux/Mac: chmod 600 ~/.kaggle/kaggle.json")
        return
    
    print("\nKaggle CLI détecté")
    
    # Créer le dossier data/raw si nécessaire
    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
    
    # Télécharger chaque dataset
    success_count = 0
    for name, info in DATASETS.items():
        if download_dataset(info):
            success_count += 1
    
    # Résumé
    print("\n" + "="*70)
    print(f"TÉLÉCHARGEMENT TERMINÉ: {success_count}/{len(DATASETS)} datasets")
    print("="*70)
    
    if success_count == len(DATASETS):
        print("\nTous les datasets ont été téléchargés avec succès!")
        print("Vous pouvez maintenant exécuter: python main.py")
    else:
        print("\nCertains datasets n'ont pas pu être téléchargés.")
        print("Veuillez les télécharger manuellement depuis Kaggle.")


if __name__ == "__main__":
    main()
