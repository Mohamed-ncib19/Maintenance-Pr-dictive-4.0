"""
Script de configuration initiale du projet
"""

import os
import sys
from pathlib import Path


def create_directories():
    """Crée la structure de dossiers nécessaire"""
    directories = [
        'data/raw',
        'data/processed',
        'data/mapping',
        'notebooks',
        'src/data_processing',
        'src/utils',
        'config',
        'scripts'
    ]
    
    print("Creation de la structure de dossiers...")
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"  - {directory}/")
    
    print("\nStructure de dossiers creee avec succes!")


def check_dependencies():
    """Vérifie si les dépendances sont installées"""
    print("\nVerification des dependances...")
    
    required_packages = [
        'pandas',
        'numpy',
        'sklearn',
        'matplotlib',
        'seaborn',
        'jupyter'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package)
            print(f"  - {package}: OK")
        except ImportError:
            print(f"  - {package}: MANQUANT")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\nDependances manquantes: {', '.join(missing_packages)}")
        print("Executez: pip install -r requirements.txt")
        return False
    else:
        print("\nToutes les dependances sont installees!")
        return True


def check_datasets():
    """Vérifie si les datasets sont présents"""
    print("\nVerification des datasets...")
    
    datasets = {
        'AI4I 2020': 'data/raw/ai4i_2020_predictive_maintenance.csv',
        'Supply Chain': 'data/raw/dataco_supply_chain.csv',
        'Machine Maintenance': 'data/raw/machine_predictive_maintenance.csv'
    }
    
    all_present = True
    for name, path in datasets.items():
        if Path(path).exists():
            size = Path(path).stat().st_size / (1024 * 1024)  # MB
            print(f"  - {name}: OK ({size:.2f} MB)")
        else:
            print(f"  - {name}: MANQUANT")
            all_present = False
    
    if not all_present:
        print("\nCertains datasets sont manquants.")
        print("Consultez GUIDE_UTILISATION.md pour les instructions de telechargement.")
        print("\nOptions:")
        print("  1. Telechargement automatique: python scripts/download_datasets.py")
        print("  2. Telechargement manuel depuis Kaggle (voir GUIDE_UTILISATION.md)")
        return False
    else:
        print("\nTous les datasets sont presents!")
        return True


def display_next_steps(deps_ok, data_ok):
    """Affiche les prochaines étapes"""
    print("\n" + "="*70)
    print("CONFIGURATION TERMINEE")
    print("="*70)
    
    if deps_ok and data_ok:
        print("\nVotre environnement est pret!")
        print("\nProchaines etapes:")
        print("  1. Executer le pipeline complet:")
        print("     python main.py")
        print("\n  2. Ou utiliser les notebooks Jupyter:")
        print("     jupyter notebook")
        print("     Puis ouvrir: 01_data_exploration.ipynb")
    else:
        print("\nConfiguration incomplete:")
        if not deps_ok:
            print("  - Installez les dependances: pip install -r requirements.txt")
        if not data_ok:
            print("  - Telechargez les datasets (voir GUIDE_UTILISATION.md)")
        print("\nPuis re-executez: python setup.py")


def main():
    """Fonction principale"""
    print("="*70)
    print("CONFIGURATION DU PROJET - MAINTENANCE PREDICTIVE 4.0")
    print("="*70)
    
    # Créer la structure
    create_directories()
    
    # Vérifier les dépendances
    deps_ok = check_dependencies()
    
    # Vérifier les datasets
    data_ok = check_datasets()
    
    # Afficher les prochaines étapes
    display_next_steps(deps_ok, data_ok)


if __name__ == "__main__":
    main()
