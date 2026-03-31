"""
Module de modèles prédictifs pour la maintenance prédictive
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, precision_score, recall_score, 
                             f1_score, classification_report, confusion_matrix,
                             roc_auc_score, roc_curve)
from sklearn.pipeline import Pipeline
import joblib
import warnings
warnings.filterwarnings('ignore')


class PredictiveMaintenanceModel:
    """Classe pour entraîner et évaluer les modèles de prédiction de panne"""
    
    def __init__(self):
        self.models = {}
        self.best_model = None
        self.best_model_name = None
        self.scaler = None
        self.label_encoders = {}
        self.results = {}
    
    def prepare_features(self, df: pd.DataFrame, target_col: str = 'Machine failure') -> tuple:
        """Prépare les features et la cible pour l'entraînement"""
        df_model = df.copy()
        
        # Colonnes à exclure (identifiants, cibles, et colonnes qui fuient)
        exclude_cols = ['UDI', 'Product ID', 'Product_ID', 'Category_Name', 
                        'Mapping_Type', 'Logistics_Urgency',
                        # Colonnes de types de panne (data leakage)
                        'TWF', 'HDF', 'PWF', 'OSF', 'RNF',
                        # Target derivative (data leakage)
                        'Estimated_Maintenance_Cost']
        
        # Ajouter Type (product quality L/M/H) - ordinal encoding AVANT de sélectionner les colonnes
        if 'Type' in df_model.columns:
            type_map = {'L': 0, 'M': 1, 'H': 2}
            df_model['Type_Encoded'] = df_model['Type'].map(type_map)
            exclude_cols.append('Type')  # Exclude original Type column
        
        # Garder uniquement les colonnes numériques
        numeric_cols = df_model.select_dtypes(include=[np.number]).columns.tolist()
        if target_col in numeric_cols:
            numeric_cols.remove(target_col)
        
        feature_cols = [c for c in numeric_cols if c not in exclude_cols]
        
        # Features et cible
        X = df_model[feature_cols].copy()
        y = df_model[target_col].copy()
        
        # Gérer les valeurs manquantes
        X = X.fillna(X.median())
        
        return X, y, feature_cols
    
    def train_models(self, X: pd.DataFrame, y: pd.Series, test_size: float = 0.2):
        """Entraîne plusieurs modèles et les compare"""
        
        # Split données
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=42, stratify=y
        )
        
        # Standardisation
        self.scaler = StandardScaler()
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Définition des modèles
        self.models = {
            'Logistic Regression': LogisticRegression(
                class_weight='balanced', max_iter=1000, random_state=42
            ),
            'Random Forest': RandomForestClassifier(
                n_estimators=100, class_weight='balanced', random_state=42, n_jobs=-1
            ),
            'Gradient Boosting': GradientBoostingClassifier(
                n_estimators=100, random_state=42
            )
        }
        
        # Entraînement et évaluation
        print("="*60)
        print("ENTRAÎNEMENT DES MODÈLES")
        print("="*60)
        
        for name, model in self.models.items():
            print(f"\n{name}:")
            print("-" * 40)
            
            # Entraînement
            if name == 'Logistic Regression':
                model.fit(X_train_scaled, y_train)
                y_pred = model.predict(X_test_scaled)
                y_prob = model.predict_proba(X_test_scaled)[:, 1]
            else:
                model.fit(X_train, y_train)
                y_pred = model.predict(X_test)
                y_prob = model.predict_proba(X_test)[:, 1]
            
            # Métriques
            accuracy = accuracy_score(y_test, y_pred)
            precision = precision_score(y_test, y_pred, zero_division=0)
            recall = recall_score(y_test, y_pred, zero_division=0)
            f1 = f1_score(y_test, y_pred, zero_division=0)
            roc_auc = roc_auc_score(y_test, y_prob)
            
            # Cross-validation
            if name == 'Logistic Regression':
                cv_scores = cross_val_score(model, X_train_scaled, y_train, cv=5, scoring='f1')
            else:
                cv_scores = cross_val_score(model, X_train, y_train, cv=5, scoring='f1')
            
            print(f"Accuracy:  {accuracy:.4f}")
            print(f"Precision: {precision:.4f}")
            print(f"Recall:    {recall:.4f}")
            print(f"F1-Score:  {f1:.4f}")
            print(f"ROC-AUC:   {roc_auc:.4f}")
            print(f"CV F1:     {cv_scores.mean():.4f} (+/- {cv_scores.std()*2:.4f})")
            
            self.results[name] = {
                'accuracy': accuracy,
                'precision': precision,
                'recall': recall,
                'f1': f1,
                'roc_auc': roc_auc,
                'cv_f1_mean': cv_scores.mean(),
                'cv_f1_std': cv_scores.std()
            }
        
        # Sélectionner le meilleur modèle
        self._select_best_model()
        
        return X_test, y_test
    
    def _select_best_model(self):
        """Sélectionne le meilleur modèle basé sur F1-Score"""
        best_f1 = 0
        for name, result in self.results.items():
            if result['f1'] > best_f1:
                best_f1 = result['f1']
                self.best_model_name = name
                self.best_model = self.models[name]
        
        print(f"\n{'='*60}")
        print(f"MEILLEUR MODÈLE: {self.best_model_name}")
        print(f"F1-Score: {best_f1:.4f}")
        print("="*60)
    
    def tune_best_model(self, X: pd.DataFrame, y: pd.Series):
        """Optimise les hyperparamètres du meilleur modèle"""
        print(f"\nOptimisation des hyperparamètres pour {self.best_model_name}...")
        
        if self.best_model_name == 'Random Forest':
            param_grid = {
                'n_estimators': [50, 100, 200],
                'max_depth': [5, 10, 15, None],
                'min_samples_split': [2, 5, 10]
            }
        elif self.best_model_name == 'Gradient Boosting':
            param_grid = {
                'n_estimators': [50, 100, 150],
                'learning_rate': [0.05, 0.1, 0.2],
                'max_depth': [3, 5, 7]
            }
        else:
            print("Pas d'optimisation nécessaire pour Logistic Regression")
            return
        
        X_scaled = self.scaler.fit_transform(X)
        
        grid_search = GridSearchCV(
            self.best_model, param_grid, cv=5, scoring='f1', n_jobs=-1
        )
        grid_search.fit(X_scaled, y)
        
        print(f"Meilleurs paramètres: {grid_search.best_params_}")
        print(f"Meilleur score F1: {grid_search.best_score_:.4f}")
        
        self.best_model = grid_search.best_estimator_
    
    def get_feature_importance(self, feature_names: list) -> pd.DataFrame:
        """Retourne l'importance des features (coefficients pour LR, importance pour tree models)"""
        if self.best_model is None:
            print("Attention: Aucun modèle entraîné. Appelez train_models() d'abord.")
            return None
        if hasattr(self.best_model, 'feature_importances_'):
            importance = self.best_model.feature_importances_
            return pd.DataFrame({
                'Feature': feature_names,
                'Importance': importance
            }).sort_values('Importance', ascending=False)
        elif hasattr(self.best_model, 'coef_'):
            importance = np.abs(self.best_model.coef_[0])
            return pd.DataFrame({
                'Feature': feature_names,
                'Importance': importance
            }).sort_values('Importance', ascending=False)
        return None
    
    def save_model(self, filepath: str):
        """Sauvegarde le modèle entraîné"""
        model_data = {
            'model': self.best_model,
            'scaler': self.scaler,
            'model_name': self.best_model_name,
            'results': self.results
        }
        joblib.dump(model_data, filepath)
        print(f"Modèle sauvegardé: {filepath}")
    
    def load_model(self, filepath: str):
        """Charge un modèle entraîné"""
        model_data = joblib.load(filepath)
        self.best_model = model_data['model']
        self.scaler = model_data['scaler']
        self.best_model_name = model_data['model_name']
        self.results = model_data['results']
        print(f"Modèle chargé: {filepath}")
    
    def predict(self, X: pd.DataFrame) -> np.ndarray:
        """Fait des prédictions sur de nouvelles données"""
        if self.best_model is None:
            raise ValueError("Aucun modèle entraîné. Utilisez train_models() d'abord.")
        
        X_scaled = self.scaler.transform(X)
        return self.best_model.predict(X_scaled)
    
    def predict_proba(self, X: pd.DataFrame) -> np.ndarray:
        """Retourne les probabilités de prédiction"""
        if self.best_model is None:
            raise ValueError("Aucun modèle entraîné. Utilisez train_models() d'abord.")
        
        X_scaled = self.scaler.transform(X)
        return self.best_model.predict_proba(X_scaled)
    
    def print_classification_report(self, X_test: pd.DataFrame, y_test: pd.Series):
        """Affiche le rapport de classification détaillé"""
        y_pred = self.predict(X_test)
        print("\n" + "="*60)
        print("RAPPORT DE CLASSIFICATION")
        print("="*60)
        print(classification_report(y_test, y_pred, target_names=['Normal', 'Panne']))
        
        print("\nMatrice de confusion:")
        cm = confusion_matrix(y_test, y_pred)
        print(f"  TN={cm[0,0]:4d}  FP={cm[0,1]:4d}")
        print(f"  FN={cm[1,0]:4d}  TP={cm[1,1]:4d}")


def train_pipeline(data_path: str, model_path: str = 'models/maintenance_model.pkl'):
    """Pipeline complet d'entraînement"""
    # Chargement des données
    df = pd.read_csv(data_path)
    
    # Initialisation du modèle
    model = PredictiveMaintenanceModel()
    
    # Préparation des features
    X, y, feature_cols = model.prepare_features(df)
    
    print(f"Features: {len(feature_cols)}")
    print(f"Échantillons: {len(X)}")
    print(f"Distribution cible: {y.value_counts().to_dict()}")
    
    # Entraînement
    X_test, y_test = model.train_models(X, y)
    
    # Optimisation (optionnelle)
    # model.tune_best_model(X, y)
    
    # Rapport final
    model.print_classification_report(X_test, y_test)
    
    # Importance des features
    importance = model.get_feature_importance(feature_cols)
    if importance is not None:
        print("\nTop 10 Features:")
        print(importance.head(10).to_string(index=False))
    
    # Sauvegarde
    import os
    os.makedirs('models', exist_ok=True)
    model.save_model(model_path)
    
    return model


if __name__ == "__main__":
    train_pipeline('data/processed/integrated_maintenance_data.csv')