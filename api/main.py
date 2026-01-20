"""
FastAPI Backend for ML Visualization Dashboard
Enhanced with Multi-Model Comparison, Confusion Matrices, and Feature Importance
"""

from fastapi import FastAPI, HTTPException  # type: ignore
from fastapi.middleware.cors import CORSMiddleware  # type: ignore
from fastapi.responses import JSONResponse  # type: ignore
import pandas as pd
import numpy as np
import json
import os
from typing import Optional
from pydantic import BaseModel  # type: ignore


def sanitize_for_json(df: pd.DataFrame) -> list:
    """Convert DataFrame to JSON-safe list of dicts, handling NaN/Inf values"""
    # Replace inf/-inf with None, then replace NaN with None
    df = df.replace([np.inf, -np.inf], np.nan)
    # Convert to dict and replace NaN with None
    records = df.to_dict(orient="records")
    # Clean each record
    for record in records:
        for key, value in record.items():
            if pd.isna(value):
                record[key] = None
    return records

app = FastAPI(title="ML Visualization API", version="2.0.0")

# CORS for Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Paths
RESULTS_PATH = "/app/results"
DATA_PATH = "/app/data"


@app.get("/")
async def root():
    return {"status": "healthy", "service": "ML Visualization API", "version": "2.0.0"}


@app.get("/api/part1/summary")
async def get_part1_summary():
    """Get Part 1 sampling comparison summary"""
    try:
        df = pd.read_csv(f"{RESULTS_PATH}/part1_summary.csv")
        return sanitize_for_json(df)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Part 1 results not found. Run experiments first.")


@app.get("/api/part1/confusion-matrices")
async def get_part1_confusion_matrices():
    """Get Part 1 confusion matrices for all sampling strategies"""
    try:
        df = pd.read_csv(f"{RESULTS_PATH}/part1_confusion_matrices.csv")
        return sanitize_for_json(df)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Part 1 confusion matrices not found.")


@app.get("/api/part1/feature-importance")
async def get_part1_feature_importance():
    """Get Part 1 feature importance data"""
    try:
        df = pd.read_csv(f"{RESULTS_PATH}/part1_feature_importance.csv")
        return sanitize_for_json(df)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Part 1 feature importance not found.")


@app.get("/api/part1/detailed/{sample_size}")
async def get_part1_detailed(sample_size: int):
    """Get detailed Part 1 results for specific sample size"""
    try:
        with open(f"{RESULTS_PATH}/part1_detailed_{sample_size}.json", 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail=f"Results for sample size {sample_size} not found.")


@app.get("/api/part2/results")
async def get_part2_results():
    """Get Part 2 active learning results"""
    try:
        df = pd.read_csv(f"{RESULTS_PATH}/part2_active_learning.csv")
        return sanitize_for_json(df)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Part 2 results not found. Run experiments first.")


@app.get("/api/part2/confusion-matrices")
async def get_part2_confusion_matrices():
    """Get Part 2 confusion matrices for each iteration"""
    try:
        df = pd.read_csv(f"{RESULTS_PATH}/part2_confusion_matrices.csv")
        return sanitize_for_json(df)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Part 2 confusion matrices not found.")


@app.get("/api/part2/uncertainty")
async def get_uncertainty_data(iteration: Optional[int] = None):
    """Get uncertainty visualization data"""
    try:
        df = pd.read_csv(f"{RESULTS_PATH}/part2_uncertainty_data.csv")
        
        if iteration is not None:
            df = df[df['iteration'] == iteration]
        
        # Sample if too large
        if len(df) > 5000:
            df = df.sample(n=5000, random_state=42)
        
        return sanitize_for_json(df)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Uncertainty data not found.")


# ============ PART 3: Multi-Model Comparison Endpoints ============

@app.get("/api/part3/model-comparison")
async def get_model_comparison():
    """Get Part 3 multi-model comparison results"""
    try:
        df = pd.read_csv(f"{RESULTS_PATH}/part3_model_comparison.csv")
        return sanitize_for_json(df)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Part 3 results not found. Run experiments first.")


@app.get("/api/part3/confusion-matrices")
async def get_part3_confusion_matrices():
    """Get Part 3 confusion matrices for all models"""
    try:
        df = pd.read_csv(f"{RESULTS_PATH}/part3_confusion_matrices.csv")
        return sanitize_for_json(df)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Part 3 confusion matrices not found.")


@app.get("/api/part3/feature-importance")
async def get_part3_feature_importance():
    """Get Part 3 feature importance data for all models"""
    try:
        df = pd.read_csv(f"{RESULTS_PATH}/part3_feature_importance.csv")
        return sanitize_for_json(df)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Part 3 feature importance not found.")


@app.get("/api/part3/best-models")
async def get_best_models():
    """Get best performing models ranked by different metrics"""
    try:
        df = pd.read_csv(f"{RESULTS_PATH}/part3_model_comparison.csv")
        
        # Best by recall (catching fraud)
        best_recall_row = df.nlargest(1, 'recall').iloc[0]
        
        # Best by F1 Score
        best_f1_row = df.nlargest(1, 'f1_score').iloc[0]
        
        # Lowest false negatives
        lowest_fn_row = df.nsmallest(1, 'false_negatives').iloc[0]
        
        return {
            "best_recall": {
                "model": best_recall_row['model_name'],
                "value": float(best_recall_row['recall'])
            },
            "best_f1": {
                "model": best_f1_row['model_name'],
                "value": float(best_f1_row['f1_score'])
            },
            "lowest_false_negatives": {
                "model": lowest_fn_row['model_name'],
                "value": int(lowest_fn_row['false_negatives'])
            }
        }
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Model comparison data not found.")


# ============ Data Stats Endpoints ============

@app.get("/api/data/stats")
async def get_data_stats():
    """Get dataset statistics"""
    try:
        df = pd.read_parquet(f"{DATA_PATH}/transactions.parquet")
        
        stats = {
            "total_records": len(df),
            "features": len(df.columns),
            "class_distribution": {str(k): int(v) for k, v in df['is_laundered'].value_counts().to_dict().items()},
            "fraud_rate": round(df['is_laundered'].mean() * 100, 2),
            "fraud_count": int(df['is_laundered'].sum()),
            "legitimate_count": int((~df['is_laundered'].astype(bool)).sum()),
            "amount_stats": {
                "mean": round(float(df['amount'].mean()), 2),
                "median": round(float(df['amount'].median()), 2),
                "max": round(float(df['amount'].max()), 2),
                "min": round(float(df['amount'].min()), 2)
            },
            "date_range": {
                "start": str(df['timestamp'].min()),
                "end": str(df['timestamp'].max())
            }
        }
        
        return stats
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Dataset not found. Generate data first.")


@app.get("/api/data/sample")
async def get_data_sample(n: int = 100):
    """Get sample of transactions"""
    try:
        df = pd.read_parquet(f"{DATA_PATH}/transactions.parquet")
        sample = df.sample(n=min(n, len(df)), random_state=42)
        
        # Convert timestamp to string for JSON
        sample['timestamp'] = sample['timestamp'].astype(str)
        
        return sanitize_for_json(sample)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Dataset not found.")
