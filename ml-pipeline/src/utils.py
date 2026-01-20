"""
Utility functions for ML Pipeline
"""

import pandas as pd
import numpy as np
from typing import Dict, Any
import json
import os


def load_data(path: str) -> pd.DataFrame:
    """Load dataset from parquet file"""
    return pd.read_parquet(path)


def save_json(data: Dict[str, Any], path: str):
    """Save dictionary to JSON file"""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        json.dump(data, f, indent=2)


def load_json(path: str) -> Dict[str, Any]:
    """Load dictionary from JSON file"""
    with open(path, 'r') as f:
        return json.load(f)


def format_metrics(metrics: Dict[str, Any]) -> str:
    """Format metrics dictionary as string"""
    lines = []
    for key, value in metrics.items():
        if isinstance(value, float):
            lines.append(f"  {key}: {value:.4f}")
        elif isinstance(value, (list, dict)):
            continue  # Skip complex types
        else:
            lines.append(f"  {key}: {value}")
    return "\n".join(lines)


def calculate_class_weights(y: pd.Series) -> Dict[int, float]:
    """Calculate class weights for imbalanced data"""
    class_counts = y.value_counts()
    total = len(y)
    weights = {}
    for cls in class_counts.index:
        weights[cls] = total / (len(class_counts) * class_counts[cls])
    return weights


def print_separator(title: str = "", char: str = "=", length: int = 60):
    """Print a separator line with optional title"""
    if title:
        padding = (length - len(title) - 2) // 2
        print(f"{char * padding} {title} {char * padding}")
    else:
        print(char * length)
