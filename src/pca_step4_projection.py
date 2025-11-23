"""
PCA Step 4: Component Selection and Projection

Selects top components and projects data onto reduced space.
"""

import numpy as np
from typing import Tuple, List


def select_components(
    eigenvectors: np.ndarray,
    n_components: int = 3
) -> np.ndarray:
    """
    Select the top N principal components.

    Args:
        eigenvectors: Sorted eigenvectors (columns), descending by eigenvalue
        n_components: Number of components to keep

    Returns:
        Selected components of shape (n_features, n_components)

    Raises:
        ValueError: If n_components exceeds available dimensions
    """
    n_features = eigenvectors.shape[1]

    if n_components > n_features:
        raise ValueError(
            f"Cannot select {n_components} components from {n_features} features"
        )

    # Select first n_components columns (already sorted by importance)
    return eigenvectors[:, :n_components]


def project_data(
    centered_data: np.ndarray,
    components: np.ndarray
) -> np.ndarray:
    """
    Project centered data onto principal components.

    This is the final transformation that reduces dimensionality.
    Formula: X_reduced = X_centered @ components

    Args:
        centered_data: Mean-centered data of shape (n_samples, n_features)
        components: Principal components of shape (n_features, n_components)

    Returns:
        Projected data of shape (n_samples, n_components)
    """
    return np.dot(centered_data, components)


def calculate_explained_variance(
    eigenvalues: np.ndarray,
    n_components: int
) -> Tuple[List[float], float]:
    """
    Calculate explained variance ratio for selected components.

    Args:
        eigenvalues: All eigenvalues (sorted descending)
        n_components: Number of components selected

    Returns:
        Tuple of:
        - List of explained variance ratios per component
        - Total explained variance ratio
    """
    total_variance = np.sum(eigenvalues)

    if total_variance == 0:
        return [0.0] * n_components, 0.0

    selected_eigenvalues = eigenvalues[:n_components]
    explained_ratios = (selected_eigenvalues / total_variance).tolist()
    total_explained = sum(explained_ratios)

    return explained_ratios, total_explained


def inverse_transform(
    reduced_data: np.ndarray,
    components: np.ndarray,
    mean_vector: np.ndarray
) -> np.ndarray:
    """
    Transform reduced data back to original space (lossy).

    Useful for understanding reconstruction error.

    Args:
        reduced_data: Data in reduced space (n_samples, n_components)
        components: Principal components (n_features, n_components)
        mean_vector: Original data mean (n_features,)

    Returns:
        Reconstructed data in original space (n_samples, n_features)
    """
    # Project back to original space and add mean
    return np.dot(reduced_data, components.T) + mean_vector


def calculate_reconstruction_error(
    original_data: np.ndarray,
    reconstructed_data: np.ndarray
) -> float:
    """
    Calculate mean squared reconstruction error.

    Args:
        original_data: Original data
        reconstructed_data: Reconstructed data

    Returns:
        Mean squared error
    """
    return float(np.mean((original_data - reconstructed_data) ** 2))
