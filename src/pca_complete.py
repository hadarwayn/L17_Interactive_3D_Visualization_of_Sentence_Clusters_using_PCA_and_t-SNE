"""
Complete PCA Pipeline for L17 Project

Integrates all PCA steps into a single pipeline.
Pure NumPy implementation - NO sklearn.decomposition.PCA!
"""

import numpy as np
from typing import Tuple, List, Dict
import time

from src.pca_step1_centering import center_data
from src.pca_step2_covariance import calculate_covariance_matrix
from src.pca_step3_eigendecomp import compute_eigen, sort_eigen_desc
from src.pca_step4_projection import (
    select_components,
    project_data,
    calculate_explained_variance
)


def pca_reduce_to_3d(
    vectors: np.ndarray,
    n_components: int = 3
) -> Tuple[np.ndarray, np.ndarray, List[float], float]:
    """
    Reduce high-dimensional vectors to 3D using PCA.

    This is a from-scratch implementation using only NumPy.
    It follows the standard PCA algorithm:
    1. Center the data (subtract mean)
    2. Calculate covariance matrix
    3. Compute eigenvalues and eigenvectors
    4. Sort by eigenvalue (descending)
    5. Select top components
    6. Project data onto components

    Args:
        vectors: Input data of shape (n_samples, n_features)
        n_components: Number of dimensions to reduce to (default: 3)

    Returns:
        Tuple of:
        - reduced_vectors: Data in reduced space (n_samples, n_components)
        - components: Principal components (n_features, n_components)
        - explained_variance_ratio: Variance explained by each component
        - execution_time: Time taken in seconds
    """
    print(f"Running PCA from scratch (n_components={n_components})...")
    start_time = time.time()

    # Step 1: Center the data
    centered_data, mean_vector = center_data(vectors)
    print(f"  Step 1: Data centered (mean subtracted)")

    # Step 2: Calculate covariance matrix
    cov_matrix = calculate_covariance_matrix(centered_data)
    print(f"  Step 2: Covariance matrix computed ({cov_matrix.shape})")

    # Step 3: Compute eigenvalues and eigenvectors
    eigenvalues, eigenvectors = compute_eigen(cov_matrix)
    print(f"  Step 3: Eigendecomposition complete")

    # Step 4: Sort in descending order
    sorted_eigenvalues, sorted_eigenvectors = sort_eigen_desc(
        eigenvalues, eigenvectors
    )
    print(f"  Step 4: Components sorted by variance")

    # Step 5: Select top components
    components = select_components(sorted_eigenvectors, n_components)
    print(f"  Step 5: Top {n_components} components selected")

    # Step 6: Project data
    reduced_vectors = project_data(centered_data, components)
    print(f"  Step 6: Data projected to {n_components}D")

    # Calculate explained variance
    explained_ratios, total_explained = calculate_explained_variance(
        sorted_eigenvalues, n_components
    )

    execution_time = time.time() - start_time

    print(f"PCA completed in {execution_time:.4f} seconds")
    print(f"Explained variance: {[f'{r:.1%}' for r in explained_ratios]} = {total_explained:.1%} total")

    return reduced_vectors, components, explained_ratios, execution_time


def get_pca_metrics(
    explained_ratios: List[float],
    execution_time: float,
    original_dims: int,
    reduced_dims: int
) -> Dict:
    """
    Compile PCA metrics for reporting.

    Args:
        explained_ratios: Variance explained by each component
        execution_time: Time taken for PCA
        original_dims: Original number of dimensions
        reduced_dims: Number of dimensions after PCA

    Returns:
        Dictionary of metrics
    """
    return {
        'algorithm': 'PCA (from scratch)',
        'original_dimensions': original_dims,
        'reduced_dimensions': reduced_dims,
        'execution_time_sec': round(execution_time, 4),
        'explained_variance_ratio': [round(r, 4) for r in explained_ratios],
        'total_explained_variance': round(sum(explained_ratios), 4),
        'compression_ratio': round(original_dims / reduced_dims, 2)
    }


class PCAFromScratch:
    """
    PCA class interface for compatibility with existing code.

    This wraps the functional implementation in a class interface.
    """

    def __init__(self, n_components: int = 3):
        self.n_components = n_components
        self.components_ = None
        self.mean_ = None
        self.explained_variance_ratio_ = None
        self.execution_time_ = None

    def fit_transform(self, X: np.ndarray) -> np.ndarray:
        """Fit PCA and transform data."""
        reduced, components, ratios, time_taken = pca_reduce_to_3d(
            X, self.n_components
        )

        self.components_ = components.T  # sklearn convention
        self.mean_ = np.mean(X, axis=0)
        self.explained_variance_ratio_ = np.array(ratios)
        self.execution_time_ = time_taken

        return reduced

    def transform(self, X: np.ndarray) -> np.ndarray:
        """Transform new data using fitted components."""
        if self.components_ is None:
            raise ValueError("PCA must be fitted before transform")

        centered = X - self.mean_
        return np.dot(centered, self.components_.T)
