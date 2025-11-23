
"""
Scikit-learn based t-SNE Implementation

This module provides a wrapper for the Scikit-learn t-SNE implementation,
allowing for easy integration and parameter tuning within the project.
"""

import numpy as np
from sklearn.manifold import TSNE
from typing import Tuple, Dict, Any
import time

def tsne_with_sklearn(
    X: np.ndarray,
    n_components: int = 3,
    perplexity: float = 30.0,
    learning_rate: Any = 'auto',
    random_state: int = 42
) -> Tuple[np.ndarray, Dict[str, Any]]:
    """
    Performs t-SNE on a dataset using Scikit-learn's implementation.

    This function is a configurable wrapper around `sklearn.manifold.TSNE` to
    reduce data dimensionality while capturing performance metrics.

    Args:
        X: The input data array of shape (n_samples, n_features).
        n_components: The dimensionality of the embedded space (should be 3 for this project).
        perplexity: The perplexity is related to the number of nearest neighbors
                    that is taken into account for each point.
        learning_rate: The learning rate for t-SNE. Can be 'auto' or a float.
        random_state: Seed for the random number generator for reproducibility.

    Returns:
        A tuple containing:
        - np.ndarray: The t-SNE embedded data of shape (n_samples, n_components).
        - dict: A dictionary containing performance and model metrics:
                - 'execution_time_sec': Time taken for the t-SNE calculation.
                - 'n_iter': The number of iterations run.
                - 'kl_divergence': The final Kullback-Leibler divergence.
                - 'parameters': The parameters used for the run.
    """
    print(f"⚙️ Running t-SNE with perplexity={perplexity}, learning_rate='{learning_rate}'...")
    start_time = time.time()

    # Initialize and run t-SNE
    # We use 'random_state' to ensure that our results are the same every
    # time we run the model with the same parameters.
    tsne = TSNE(
        n_components=n_components,
        perplexity=perplexity,
        learning_rate=learning_rate,
        random_state=random_state,
        n_jobs=-1  # Use all available CPU cores
    )

    X_reduced = tsne.fit_transform(X)

    end_time = time.time()
    execution_time = end_time - start_time

    # Collect and return metrics
    metrics = {
        'execution_time_sec': round(execution_time, 4),
        'n_iter': tsne.n_iter_,
        'kl_divergence': tsne.kl_divergence_,
        'parameters': {
            'n_components': n_components,
            'perplexity': perplexity,
            'learning_rate': learning_rate,
            'random_state': random_state
        }
    }

    print(f"✅ t-SNE completed in {metrics['execution_time_sec']} seconds after {tsne.n_iter_} iterations.")

    return X_reduced, metrics
