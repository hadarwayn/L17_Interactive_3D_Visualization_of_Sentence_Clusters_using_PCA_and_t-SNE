
"""
NumPy-based PCA Implementation from Scratch

This module provides a from-scratch implementation of Principal Component Analysis (PCA)
using only the NumPy library, as required by the project guidelines.
"""

import numpy as np
from typing import Tuple
import time

def pca_from_scratch(X: np.ndarray, n_components: int) -> Tuple[np.ndarray, dict]:
    """
    Performs PCA on a dataset from scratch using NumPy.

    This function follows the standard procedure for PCA:
    1. Standardizes the data (mean-centering).
    2. Computes the covariance matrix.
    3. Calculates eigenvalues and eigenvectors of the covariance matrix.
    4. Sorts eigenvectors by their corresponding eigenvalues.
    5. Projects the original data onto the top 'n_components' eigenvectors.

    Args:
        X: The input data array of shape (n_samples, n_features).
        n_components: The number of principal components to keep.

    Returns:
        A tuple containing:
        - np.ndarray: The transformed data projected onto the principal components,
                      of shape (n_samples, n_components).
        - dict: A dictionary containing performance and model metrics:
                - 'execution_time_sec': Time taken for the PCA calculation.
                - 'explained_variance_ratio': The proportion of variance explained
                                              by each of the selected components.
    """
    print(f"⚙️ Running PCA from scratch for {n_components} components...")
    start_time = time.time()

    # Step 1: Standardize the data (mean-centering)
    # For sentence embeddings, which are often normalized, this is a key step.
    X_meaned = X - np.mean(X, axis=0)

    # Step 2: Compute the covariance matrix
    # The shape will be (n_features, n_features).
    # rowvar=False because our data is structured as (n_samples, n_features).
    cov_matrix = np.cov(X_meaned, rowvar=False)

    # Step 3: Calculate eigenvalues and eigenvectors
    # 'eigenvalues' will be a 1D array, 'eigenvectors' a 2D array where each
    # column is an eigenvector.
    eigenvalues, eigenvectors = np.linalg.eigh(cov_matrix)

    # Step 4: Sort eigenvectors by descending eigenvalues
    # We sort in descending order to prioritize components with the most variance.
    sorted_indices = np.argsort(eigenvalues)[::-1]
    sorted_eigenvalues = eigenvalues[sorted_indices]
    sorted_eigenvectors = eigenvectors[:, sorted_indices]

    # Step 5: Select the top 'n_components' eigenvectors
    # This forms our new feature space.
    eigenvector_subset = sorted_eigenvectors[:, 0:n_components]

    # Step 6: Project the data onto the new subspace
    X_reduced = np.dot(eigenvector_subset.T, X_meaned.T).T

    # --- Calculate Metrics ---
    # Calculate the explained variance ratio for the selected components.
    total_variance = np.sum(eigenvalues)
    explained_variance = sorted_eigenvalues[0:n_components]
    explained_variance_ratio = explained_variance / total_variance

    end_time = time.time()
    execution_time = end_time - start_time

    metrics = {
        'execution_time_sec': round(execution_time, 4),
        'explained_variance_ratio': explained_variance_ratio.tolist()
    }

    print(f"✅ PCA completed in {metrics['execution_time_sec']} seconds.")
    print(f"   - Explained variance by components: {np.round(explained_variance_ratio, 3)}")

    return X_reduced, metrics
