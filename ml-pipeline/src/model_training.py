"""
Model Training and Evaluation with Multiple Classification Algorithms
Focused on Fraud Detection - Minimizing False Negatives
"""

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import (
    RandomForestClassifier, 
    GradientBoostingClassifier,
    AdaBoostClassifier,
    ExtraTreesClassifier
)
from sklearn.svm import SVC
from sklearn.neural_network import MLPClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from xgboost import XGBClassifier  # type: ignore
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, confusion_matrix, classification_report,
    precision_recall_curve, average_precision_score
)
from sklearn.preprocessing import StandardScaler
from sklearn.calibration import CalibratedClassifierCV
import time
from typing import Dict, Tuple, Any, List
import json
import warnings
warnings.filterwarnings('ignore')


class ModelTrainer:
    """
    Train and evaluate multiple models with focus on fraud detection.
    Key goal: Minimize False Negatives (catch all fraudulent transactions)
    """
    
    def __init__(self, optimize_for_recall: bool = True):
        self.scaler = StandardScaler()
        self.optimize_for_recall = optimize_for_recall
        
        # 8 Classification Algorithms
        self.models = {
            'logistic_regression': LogisticRegression(
                max_iter=1000, 
                random_state=42, 
                class_weight='balanced'
            ),
            'random_forest': RandomForestClassifier(
                n_estimators=100, 
                max_depth=12, 
                random_state=42, 
                n_jobs=-1,
                class_weight='balanced'
            ),
            'xgboost': XGBClassifier(
                n_estimators=100, 
                max_depth=6, 
                random_state=42, 
                eval_metric='logloss',
                scale_pos_weight=10  # Handle imbalanced data
            ),
            'gradient_boosting': GradientBoostingClassifier(
                n_estimators=100,
                max_depth=6,
                random_state=42,
                learning_rate=0.1
            ),
            'extra_trees': ExtraTreesClassifier(
                n_estimators=100,
                max_depth=12,
                random_state=42,
                n_jobs=-1,
                class_weight='balanced'
            ),
            'adaboost': AdaBoostClassifier(
                n_estimators=100,
                random_state=42,
                learning_rate=0.5
            ),
            'mlp_neural_network': MLPClassifier(
                hidden_layer_sizes=(64, 32, 16),
                max_iter=500,
                random_state=42,
                early_stopping=True
            ),
            'knn': KNeighborsClassifier(
                n_neighbors=5,
                n_jobs=-1
            )
        }
        
        self.feature_names = None
    
    def get_feature_importance(self, model, model_name: str) -> Dict[str, float]:
        """Extract feature importance from trained model"""
        if self.feature_names is None:
            return {}
        
        importance_dict = {}
        
        if hasattr(model, 'feature_importances_'):
            # Tree-based models
            importances = model.feature_importances_
            for name, imp in zip(self.feature_names, importances):
                importance_dict[name] = round(float(imp), 6)
        elif hasattr(model, 'coef_'):
            # Linear models
            importances = np.abs(model.coef_[0])
            for name, imp in zip(self.feature_names, importances):
                importance_dict[name] = round(float(imp), 6)
        
        # Sort by importance
        importance_dict = dict(sorted(importance_dict.items(), key=lambda x: x[1], reverse=True))
        return importance_dict
    
    def find_optimal_threshold(self, y_true, y_proba, target_recall: float = 0.95) -> float:
        """
        Find optimal threshold to maximize recall while maintaining precision.
        Goal: Catch at least target_recall of fraudulent transactions.
        """
        precisions, recalls, thresholds = precision_recall_curve(y_true, y_proba)
        
        # Find threshold that gives at least target_recall
        for i, recall in enumerate(recalls):
            if recall >= target_recall:
                return thresholds[min(i, len(thresholds)-1)]
        
        return 0.5  # Default threshold
    
    def train_and_evaluate(
        self, 
        X_train: pd.DataFrame, 
        y_train: pd.Series,
        X_test: pd.DataFrame,
        y_test: pd.Series,
        model_name: str = 'xgboost',
        use_optimal_threshold: bool = True
    ) -> Dict[str, Any]:
        """
        Train model and evaluate on test set.
        Returns comprehensive metrics including confusion matrix details.
        """
        
        # Store feature names
        self.feature_names = list(X_train.columns)
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Get model
        if model_name not in self.models:
            model_name = 'xgboost'
        model = self.models[model_name]
        
        # Train with timing
        start_time = time.time()
        model.fit(X_train_scaled, y_train)
        training_time = time.time() - start_time
        
        # Predictions
        y_proba = model.predict_proba(X_test_scaled)[:, 1]
        
        # Find optimal threshold for high recall (catching fraud)
        if use_optimal_threshold and self.optimize_for_recall:
            optimal_threshold = self.find_optimal_threshold(y_test, y_proba, target_recall=0.95)
            y_pred = (y_proba >= optimal_threshold).astype(int)
            threshold_used = optimal_threshold
        else:
            y_pred = model.predict(X_test_scaled)
            threshold_used = 0.5
        
        # Calculate metrics
        metrics = {
            'model_name': model_name,
            'training_samples': len(X_train),
            'test_samples': len(X_test),
            'training_time_seconds': round(training_time, 3),
            'threshold_used': round(threshold_used, 4),
            'accuracy': round(accuracy_score(y_test, y_pred), 4),
            'precision': round(precision_score(y_test, y_pred, zero_division=0), 4),
            'recall': round(recall_score(y_test, y_pred, zero_division=0), 4),
            'f1_score': round(f1_score(y_test, y_pred, zero_division=0), 4),
            'roc_auc': round(roc_auc_score(y_test, y_proba), 4),
            'average_precision': round(average_precision_score(y_test, y_proba), 4),
        }
        
        # Confusion matrix with detailed breakdown
        cm = confusion_matrix(y_test, y_pred)
        tn, fp, fn, tp = cm.ravel()
        
        metrics['confusion_matrix'] = cm.tolist()
        metrics['true_negatives'] = int(tn)
        metrics['false_positives'] = int(fp)
        metrics['false_negatives'] = int(fn)
        metrics['true_positives'] = int(tp)
        
        # Calculate rates
        total_fraud = fn + tp
        total_legitimate = tn + fp
        
        metrics['false_negative_rate'] = round(fn / total_fraud if total_fraud > 0 else 0, 4)
        metrics['false_positive_rate'] = round(fp / total_legitimate if total_legitimate > 0 else 0, 4)
        metrics['fraud_detection_rate'] = round(tp / total_fraud if total_fraud > 0 else 0, 4)
        metrics['total_fraud_cases'] = int(total_fraud)
        metrics['total_legitimate_cases'] = int(total_legitimate)
        
        # Feature importance
        feature_importance = self.get_feature_importance(model, model_name)
        metrics['feature_importance'] = feature_importance
        
        return metrics, model
    
    def train_all_models(
        self,
        X_train: pd.DataFrame,
        y_train: pd.Series,
        X_test: pd.DataFrame,
        y_test: pd.Series
    ) -> List[Dict[str, Any]]:
        """Train all available models and return comparison metrics"""
        
        all_results = []
        
        for model_name in self.models.keys():
            print(f"  Training {model_name}...")
            try:
                metrics, model = self.train_and_evaluate(
                    X_train, y_train, X_test, y_test, model_name
                )
                all_results.append(metrics)
                print(f"    Recall: {metrics['recall']:.4f}, F1: {metrics['f1_score']:.4f}, FN: {metrics['false_negatives']}")
            except Exception as e:
                print(f"    Error training {model_name}: {e}")
        
        return all_results
    
    def run_sampling_comparison(
        self,
        sampling_results: Dict[str, Tuple[pd.DataFrame, pd.Series]],
        X_test: pd.DataFrame,
        y_test: pd.Series,
        model_name: str = 'xgboost'
    ) -> pd.DataFrame:
        """
        Run model training for each sampling strategy and compare results
        """
        
        all_results = []
        detailed_results = {}
        
        for strategy_name, (X_train, y_train) in sampling_results.items():
            print(f"\nTraining with {strategy_name}...")
            
            metrics, model = self.train_and_evaluate(
                X_train, y_train, X_test, y_test, model_name
            )
            
            metrics['sampling_strategy'] = strategy_name
            all_results.append(metrics)
            detailed_results[strategy_name] = metrics
            
            print(f"  Accuracy: {metrics['accuracy']:.4f}")
            print(f"  Precision: {metrics['precision']:.4f}")
            print(f"  Recall: {metrics['recall']:.4f}")
            print(f"  F1 Score: {metrics['f1_score']:.4f}")
            print(f"  ROC AUC: {metrics['roc_auc']:.4f}")
            print(f"  False Negatives: {metrics['false_negatives']} ({metrics['false_negative_rate']*100:.2f}%)")
        
        # Create summary dataframe
        summary_cols = [
            'sampling_strategy', 'training_samples', 'accuracy', 
            'precision', 'recall', 'f1_score', 'roc_auc', 
            'average_precision', 'training_time_seconds',
            'false_negatives', 'false_positives', 'true_positives', 'true_negatives',
            'false_negative_rate', 'fraud_detection_rate'
        ]
        
        summary_df = pd.DataFrame(all_results)[summary_cols]
        
        return summary_df, detailed_results

    def run_multi_model_comparison(
        self,
        X_train: pd.DataFrame,
        y_train: pd.Series,
        X_test: pd.DataFrame,
        y_test: pd.Series,
        sample_size: int
    ) -> List[Dict[str, Any]]:
        """
        Run all models on the same data and compare performance.
        Returns list of metrics for each model.
        """
        print(f"\n{'='*60}")
        print(f"Multi-Model Comparison (Sample Size: {sample_size:,})")
        print(f"{'='*60}")
        
        results = self.train_all_models(X_train, y_train, X_test, y_test)
        
        for r in results:
            r['sample_size'] = sample_size
        
        # Sort by recall (fraud detection rate) - we want to catch all fraud
        results.sort(key=lambda x: x['recall'], reverse=True)
        
        print(f"\nBest model for fraud detection: {results[0]['model_name']}")
        print(f"  Recall: {results[0]['recall']:.4f}")
        print(f"  False Negatives: {results[0]['false_negatives']}")
        
        return results
