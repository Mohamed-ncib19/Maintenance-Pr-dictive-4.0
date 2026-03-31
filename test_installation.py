"""
Script de test pour vérifier l'installation
"""

import sys
from pathlib import Path


def test_imports():
    """Teste les imports des modules"""
    print("Test des imports...")
    
    try:
        import pandas as pd
        print("  - pandas: OK")
    except ImportError as e:
        print(f"  - pandas: ERREUR - {e}")
        return False
    
    try:
        import numpy as np
        print("  - numpy: OK")
    except ImportError as e:
        print(f"  - numpy: ERREUR - {e}")
        return False
    
    try:
        from sklearn import __version__
        print("  - scikit-learn: OK")
    except ImportError as e:
        print(f"  - scikit-learn: ERREUR - {e}")
        return False
    
    try:
        import matplotlib
        print("  - matplotlib: OK")
    except ImportError as e:
        print(f"  - matplotlib: ERREUR - {e}")
        return False
    
    try:
        import seaborn
        print("  - seaborn: OK")
    except ImportError as e:
        print(f"  - seaborn: ERREUR - {e}")
        return False
    
    return True


def test_project_modules():
    """Teste les modules du projet"""
    print("\nTest des modules du projet...")
    
    try:
        from src.data_processing import DataCleaner, DataIntegrator
        print("  - data_processing: OK")
    except ImportError as e:
        print(f"  - data_processing: ERREUR - {e}")
        return False
    
    try:
        from src.utils import DataValidator
        print("  - utils: OK")
    except ImportError as e:
        print(f"  - utils: ERREUR - {e}")
        return False
    
    try:
        from config import RAW_DATA_PATHS, PROCESSED_DATA_PATHS
        print("  - config: OK")
    except ImportError as e:
        print(f"  - config: ERREUR - {e}")
        return False
    
    return True


def test_structure():
    """Teste la structure des dossiers"""
    print("\nTest de la structure des dossiers...")
    
    required_dirs = [
        'data/raw',
        'data/processed',
        'data/mapping',
        'src/data_processing',
        'src/utils',
        'config',
        'notebooks',
        'scripts'
    ]
    
    all_exist = True
    for directory in required_dirs:
        if Path(directory).exists():
            print(f"  - {directory}: OK")
        else:
            print(f"  - {directory}: MANQUANT")
            all_exist = False
    
    return all_exist


def test_files():
    """Teste la présence des fichiers essentiels"""
    print("\nTest des fichiers essentiels...")
    
    required_files = [
        'main.py',
        'setup.py',
        'requirements.txt',
        'README.md',
        'GUIDE_UTILISATION.md',
        'QUICKSTART.md',
        'src/data_processing/data_cleaner.py',
        'src/data_processing/data_integrator.py',
        'src/utils/data_validator.py',
        'config/data_config.py'
    ]
    
    all_exist = True
    for file in required_files:
        if Path(file).exists():
            print(f"  - {file}: OK")
        else:
            print(f"  - {file}: MANQUANT")
            all_exist = False
    
    return all_exist


def main():
    """Fonction principale"""
    print("="*70)
    print("TEST D'INSTALLATION - MAINTENANCE PREDICTIVE 4.0")
    print("="*70)
    
    # Tests
    imports_ok = test_imports()
    modules_ok = test_project_modules()
    structure_ok = test_structure()
    files_ok = test_files()
    
    # Résumé
    print("\n" + "="*70)
    print("RESULTAT DES TESTS")
    print("="*70)
    
    tests = {
        'Imports Python': imports_ok,
        'Modules du projet': modules_ok,
        'Structure des dossiers': structure_ok,
        'Fichiers essentiels': files_ok
    }
    
    for test_name, result in tests.items():
        status = "REUSSI" if result else "ECHOUE"
        print(f"  - {test_name}: {status}")
    
    all_ok = all(tests.values())
    
    if all_ok:
        print("\nTous les tests sont passes!")
        print("\nVous pouvez maintenant:")
        print("  1. Telecharger les datasets (voir QUICKSTART.md)")
        print("  2. Executer: python main.py")
    else:
        print("\nCertains tests ont echoue.")
        print("Verifiez l'installation et consultez GUIDE_UTILISATION.md")
    
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
