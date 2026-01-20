# Type stubs for xgboost
from typing import Any, Optional, Dict, List, Union
import numpy as np

class XGBClassifier:
    def __init__(
        self,
        n_estimators: int = 100,
        max_depth: int = 6,
        learning_rate: float = 0.3,
        objective: str = 'binary:logistic',
        use_label_encoder: bool = False,
        eval_metric: str = 'logloss',
        scale_pos_weight: float = 1.0,
        random_state: Optional[int] = None,
        n_jobs: int = -1,
        **kwargs: Any
    ) -> None: ...
    
    def fit(
        self,
        X: Any,
        y: Any,
        sample_weight: Optional[Any] = None,
        **kwargs: Any
    ) -> 'XGBClassifier': ...
    
    def predict(self, X: Any) -> np.ndarray: ...
    def predict_proba(self, X: Any) -> np.ndarray: ...
    
    @property
    def feature_importances_(self) -> np.ndarray: ...
    
    @property
    def classes_(self) -> np.ndarray: ...
