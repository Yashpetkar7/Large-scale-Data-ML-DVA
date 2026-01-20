"""
Run all sampling experiments and save results
Enhanced with multi-model comparison, confusion matrices, and feature importance
"""

import sys
sys.path.append('/app/src')

import pandas as pd
import numpy as np
import json
import os
from sampling_strategies import SamplingStrategies, compare_sample_distributions  # type: ignore
from model_training import ModelTrainer  # type: ignore
from active_learning import ActiveLearner  # type: ignore

# Paths
DATA_PATH = "/app/data/transactions.parquet"
RESULTS_PATH = "/app/results"


def run_part1_experiments():
    """Part 1: Sampling Strategy Comparison"""
    
    print("="*60)
    print("PART 1: SAMPLING STRATEGY COMPARISON")
    print("="*60)
    
    # Load data
    print("\nLoading data...")
    df = pd.read_parquet(DATA_PATH)
    print(f"Loaded {len(df):,} records")
    
    # Initialize
    sampler = SamplingStrategies(df)
    trainer = ModelTrainer(optimize_for_recall=True)
    
    # Get test set (held out from all experiments)
    X_test, y_test = sampler.get_full_test_set(test_size=0.2)
    print(f"Test set: {len(X_test):,} samples")
    
    # Sample sizes to compare
    sample_sizes = [10000, 50000, 100000]
    
    all_results = []
    all_confusion_matrices = []
    all_feature_importance = []
    
    for sample_size in sample_sizes:
        print(f"\n{'='*40}")
        print(f"Sample Size: {sample_size:,}")
        print(f"{'='*40}")
        
        # Generate samples with different strategies
        sampling_results = {
            'random': sampler.random_sampling(sample_size),
            'stratified': sampler.stratified_sampling(sample_size),
            'cluster_based': sampler.cluster_based_sampling(sample_size)
        }
        
        # Compare distributions
        dist_comparison = compare_sample_distributions(sampling_results)
        print("\nSample Distributions:")
        print(dist_comparison.to_string(index=False))
        
        # Train and evaluate models
        summary_df, detailed_results = trainer.run_sampling_comparison(
            sampling_results, X_test, y_test, model_name='xgboost'
        )
        
        # Add sample size to results
        summary_df['sample_size'] = sample_size
        all_results.append(summary_df)
        
        # Extract confusion matrices and feature importance
        for strategy, results in detailed_results.items():
            cm_data = {
                'sample_size': sample_size,
                'sampling_strategy': strategy,
                'model_name': 'xgboost',
                'true_negatives': results['true_negatives'],
                'false_positives': results['false_positives'],
                'false_negatives': results['false_negatives'],
                'true_positives': results['true_positives'],
                'false_negative_rate': results['false_negative_rate'],
                'false_positive_rate': results['false_positive_rate'],
                'fraud_detection_rate': results['fraud_detection_rate'],
                'precision': results['precision'],
                'recall': results['recall']
            }
            all_confusion_matrices.append(cm_data)
            
            # Feature importance
            if 'feature_importance' in results and results['feature_importance']:
                for feature, importance in results['feature_importance'].items():
                    all_feature_importance.append({
                        'sample_size': sample_size,
                        'sampling_strategy': strategy,
                        'model_name': 'xgboost',
                        'feature': feature,
                        'importance': importance
                    })
        
        # Save detailed results
        with open(f"{RESULTS_PATH}/part1_detailed_{sample_size}.json", 'w') as f:
            # Remove predictions for JSON serialization
            for strategy in detailed_results:
                detailed_results[strategy].pop('predictions', None)
            json.dump(detailed_results, f, indent=2)
    
    # Combine all results
    final_results = pd.concat(all_results, ignore_index=True)
    final_results.to_csv(f"{RESULTS_PATH}/part1_summary.csv", index=False)
    
    # Save confusion matrices
    cm_df = pd.DataFrame(all_confusion_matrices)
    cm_df.to_csv(f"{RESULTS_PATH}/part1_confusion_matrices.csv", index=False)
    
    # Save feature importance
    fi_df = pd.DataFrame(all_feature_importance)
    fi_df.to_csv(f"{RESULTS_PATH}/part1_feature_importance.csv", index=False)
    
    print("\n" + "="*60)
    print("PART 1 RESULTS SUMMARY")
    print("="*60)
    print(final_results.to_string(index=False))
    
    return final_results


def run_part2_experiments():
    """Part 2: Active Learning with Uncertainty Sampling"""
    
    print("\n" + "="*60)
    print("PART 2: ACTIVE LEARNING WITH UNCERTAINTY SAMPLING")
    print("="*60)
    
    # Load data
    print("\nLoading data...")
    df = pd.read_parquet(DATA_PATH)
    
    # Initialize active learner
    learner = ActiveLearner(df)
    
    # Run active learning loop
    results = learner.run_active_learning_loop(
        initial_sample_size=5000,
        samples_per_iteration=2000,
        n_iterations=10,
        test_size=0.2
    )
    
    # Save results
    results.to_csv(f"{RESULTS_PATH}/part2_active_learning.csv", index=False)
    
    # Get uncertainty data for visualization
    uncertainty_data = learner.get_uncertainty_visualization_data()
    uncertainty_data.to_csv(f"{RESULTS_PATH}/part2_uncertainty_data.csv", index=False)
    
    # Get confusion matrices from active learning iterations
    if hasattr(learner, 'confusion_matrix_history'):
        cm_df = pd.DataFrame(learner.confusion_matrix_history)
        cm_df.to_csv(f"{RESULTS_PATH}/part2_confusion_matrices.csv", index=False)
    
    print("\n" + "="*60)
    print("PART 2 RESULTS SUMMARY")
    print("="*60)
    print(results.to_string(index=False))
    
    return results


def run_part3_multimodel_comparison():
    """Part 3: Multi-Model Comparison with 8 Algorithms"""
    
    print("\n" + "="*60)
    print("PART 3: MULTI-MODEL COMPARISON (8 ALGORITHMS)")
    print("="*60)
    
    # Load data
    print("\nLoading data...")
    df = pd.read_parquet(DATA_PATH)
    print(f"Loaded {len(df):,} records")
    
    # Initialize
    sampler = SamplingStrategies(df)
    trainer = ModelTrainer(optimize_for_recall=True)
    
    # Get test set
    X_test, y_test = sampler.get_full_test_set(test_size=0.2)
    print(f"Test set: {len(X_test):,} samples ({y_test.sum():,} fraud cases)")
    
    # Use stratified sampling for best results
    sample_sizes = [50000, 100000]
    
    all_model_results = []
    all_confusion_matrices = []
    all_feature_importance = []
    
    for sample_size in sample_sizes:
        print(f"\n{'='*50}")
        print(f"Testing all models with {sample_size:,} training samples")
        print(f"{'='*50}")
        
        X_train, y_train = sampler.stratified_sampling(sample_size)
        print(f"Training data: {len(X_train):,} samples ({y_train.sum():,} fraud cases)")
        
        # Run all models
        model_results = trainer.run_multi_model_comparison(
            X_train, y_train, X_test, y_test, sample_size
        )
        
        all_model_results.extend(model_results)
        
        # Extract confusion matrices and feature importance for each model
        for result in model_results:
            cm_data = {
                'sample_size': sample_size,
                'model_name': result['model_name'],
                'true_negatives': result['true_negatives'],
                'false_positives': result['false_positives'],
                'false_negatives': result['false_negatives'],
                'true_positives': result['true_positives'],
                'false_negative_rate': result['false_negative_rate'],
                'false_positive_rate': result['false_positive_rate'],
                'fraud_detection_rate': result['fraud_detection_rate'],
                'precision': result['precision'],
                'recall': result['recall'],
                'f1_score': result['f1_score'],
                'roc_auc': result['roc_auc'],
                'threshold_used': result.get('threshold_used', 0.5)
            }
            all_confusion_matrices.append(cm_data)
            
            # Feature importance
            if 'feature_importance' in result and result['feature_importance']:
                for feature, importance in list(result['feature_importance'].items())[:15]:  # Top 15
                    all_feature_importance.append({
                        'sample_size': sample_size,
                        'model_name': result['model_name'],
                        'feature': feature,
                        'importance': importance
                    })
    
    # Save results
    results_df = pd.DataFrame(all_model_results)
    # Remove feature_importance from results_df (it's saved separately)
    if 'feature_importance' in results_df.columns:
        results_df = results_df.drop(columns=['feature_importance'])
    results_df.to_csv(f"{RESULTS_PATH}/part3_model_comparison.csv", index=False)
    
    # Save confusion matrices
    cm_df = pd.DataFrame(all_confusion_matrices)
    cm_df.to_csv(f"{RESULTS_PATH}/part3_confusion_matrices.csv", index=False)
    
    # Save feature importance
    fi_df = pd.DataFrame(all_feature_importance)
    fi_df.to_csv(f"{RESULTS_PATH}/part3_feature_importance.csv", index=False)
    
    # Print best models
    print("\n" + "="*60)
    print("BEST MODELS BY RECALL (Fraud Detection Rate)")
    print("="*60)
    
    best_results = results_df.sort_values('recall', ascending=False).head(5)
    print(best_results[['model_name', 'sample_size', 'recall', 'precision', 'f1_score', 'false_negatives']].to_string(index=False))
    
    print("\n" + "="*60)
    print("BEST MODELS BY F1 SCORE")
    print("="*60)
    
    best_f1 = results_df.sort_values('f1_score', ascending=False).head(5)
    print(best_f1[['model_name', 'sample_size', 'f1_score', 'recall', 'precision', 'false_negatives']].to_string(index=False))
    
    return results_df


if __name__ == "__main__":
    os.makedirs(RESULTS_PATH, exist_ok=True)
    
    # Run Part 1: Sampling Strategy Comparison
    part1_results = run_part1_experiments()
    
    # Run Part 2: Active Learning
    part2_results = run_part2_experiments()
    
    # Run Part 3: Multi-Model Comparison
    part3_results = run_part3_multimodel_comparison()
    
    print("\n" + "="*60)
    print("ALL EXPERIMENTS COMPLETE")
    print(f"Results saved to {RESULTS_PATH}/")
    print("="*60)
    print("\nFiles generated:")
    print("  - part1_summary.csv")
    print("  - part1_confusion_matrices.csv")
    print("  - part1_feature_importance.csv")
    print("  - part2_active_learning.csv")
    print("  - part2_uncertainty_data.csv")
    print("  - part3_model_comparison.csv")
    print("  - part3_confusion_matrices.csv")
    print("  - part3_feature_importance.csv")
