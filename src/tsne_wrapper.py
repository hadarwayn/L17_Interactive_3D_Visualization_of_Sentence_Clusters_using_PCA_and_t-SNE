"""
t-SNE Wrapper Module for L17 Project

Wraps sklearn's t-SNE implementation with timing, metrics tracking,
and robust error handling for library version mismatches.
"""

import time
import numpy as np
from sklearn.manifold import TSNE
from sklearn import __version__ as sklearn_version
from typing import Tuple, Dict, Any, Optional

def tsne_reduce_to_3d(
    vectors: np.ndarray,
    perplexity: float = 30.0,
    learning_rate: float = 100.0,
    n_iter: int = 2500,
    random_state: int = 42
) -> Tuple[np.ndarray, Dict[str, Any]]:
    """
    Reduce high-dimensional vectors to 3D using t-SNE with robust initialization.

    t-SNE (t-distributed Stochastic Neighbor Embedding) is a non-linear
    dimensionality reduction technique that preserves local structure.

    Args:
        vectors: Input data of shape (n_samples, n_features)
        perplexity: Balance between local and global structure (5-50)
        learning_rate: Learning rate for optimization (10-1000)
        n_iter: Number of iterations
        random_state: Random seed for reproducibility

    Returns:
        Tuple of:
        - reduced_vectors: Data in 3D space (n_samples, 3)
        - metrics: Dictionary with execution metrics
    """
    print(f"   -> Running t-SNE (sklearn v{sklearn_version})")
    print(f"      Params: perp={perplexity}, lr={learning_rate}, iter={n_iter}")
    
    start_time = time.time()

    # ---------------------------------------------------------
    # ROBUST INITIALIZATION BLOCK
    # Handles potential API mismatches across sklearn versions
    # ---------------------------------------------------------
    try:
        # Standard modern initialization
        tsne = TSNE(
            n_components=3,
            perplexity=perplexity,
            learning_rate=learning_rate,
            n_iter=n_iter,
            init='pca',  # PCA init is generally more stable
            method='exact',  # More accurate for small datasets
            early_exaggeration=24.0, # Helps create tighter clusters
            random_state=random_state,
            n_jobs=-1,
            verbose=0
        )
        reduced_vectors = tsne.fit_transform(vectors)
        
    except TypeError as e:
        print(f"      ⚠️  Warning: Standard init failed ({e}). Retrying with minimal params...")
        # Fallback: Minimal initialization if specific keywords fail
        tsne = TSNE(
            n_components=3,
            perplexity=perplexity,
            learning_rate=learning_rate,
            random_state=random_state
        )
        reduced_vectors = tsne.fit_transform(vectors)

    execution_time = time.time() - start_time

    # metrics collection
    metrics = {
        'algorithm': 't-SNE (sklearn)',
        'execution_time_sec': round(execution_time, 4),
        'n_iter': getattr(tsne, 'n_iter_', n_iter),  # Handle missing attributes safely
        'kl_divergence': round(float(getattr(tsne, 'kl_divergence_', 0.0)), 4),
        'parameters': {
            'perplexity': perplexity,
            'learning_rate': learning_rate,
            'n_iter_setting': n_iter,
            'random_state': random_state
        }
    }

    print(f"      Done in {execution_time:.2f}s | KL Div: {metrics['kl_divergence']}")

    return reduced_vectors, metrics


def get_default_parameters() -> Dict[str, Any]:
    """
    Get default t-SNE parameters.

    Returns:
        Dictionary of default parameters
    """
    return {
        'perplexity': 30.0,
        'learning_rate': 200.0,
        'n_iter': 1000,
        'random_state': 42
    }


def explain_parameters() -> Dict[str, str]:
    """
    Get human-readable explanations of t-SNE parameters.

    Returns:
        Dictionary mapping parameter name to explanation
    """
    return {
        'perplexity': (
            "Controls the balance between local and global structure. "
            "Low values (5-10) focus on local neighbors, high values (30-50) "
            "consider more distant points. Think of it as 'neighborhood size'."
        ),
        'learning_rate': (
            "Controls how much the points move each iteration. "
            "Too low and convergence is slow, too high and points may 'overshoot'. "
            "Values 100-500 usually work well."
        ),
        'n_iter': (
            "Number of optimization iterations. "
            "More iterations = better optimization but slower. "
            "1000 is usually sufficient for convergence."
        )
    }


class TSNEWrapper:
    """
    Class interface for t-SNE for compatibility with existing code pipelines.
    """

    def __init__(
        self,
        perplexity: float = 30.0,
        learning_rate: float = 200.0,
        n_iter: int = 1000,
        random_state: int = 42
    ):
        self.perplexity = perplexity
        self.learning_rate = learning_rate
        self.n_iter = n_iter
        self.random_state = random_state
        self.embedding_ = None
        self.kl_divergence_ = None
        self.execution_time_ = None

    def fit_transform(self, X: np.ndarray) -> np.ndarray:
        """Fit and transform data using the robust functional implementation."""
        reduced, metrics = tsne_reduce_to_3d(
            X,
            perplexity=self.perplexity,
            learning_rate=self.learning_rate,
            n_iter=self.n_iter,
            random_state=self.random_state
        )

        self.embedding_ = reduced
        self.kl_divergence_ = metrics['kl_divergence']
        self.execution_time_ = metrics['execution_time_sec']

        return reduced