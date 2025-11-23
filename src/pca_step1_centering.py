"""
PCA Step 1: Data Centering

Centers data by subtracting mean from each feature.
Pure NumPy implementation (no loops).
"""

import numpy as np
from typing import Tuple


def center_data(data: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    """
    Center data by subtracting the mean of each feature.

    This is the first step of PCA. Centering ensures that the first
    principal component represents the direction of maximum variance
    rather than the direction of the mean.

    Args:
        data: Input array of shape (n_samples, n_features)

    Returns:
        Tuple of:
        - centered_data: Data with zero mean (shape: n_samples, n_features)
        - mean_vector: The mean of each feature (shape: n_features,)

    Example:
        >>> data = np.array([[1, 2], [3, 4], [5, 6]])
        >>> centered, means = center_data(data)
        >>> np.allclose(centered.mean(axis=0), 0)
        True
    """
    # Calculate mean of each feature (column) - vectorized
    mean_vector = np.mean(data, axis=0)

    # Subtract mean from each sample - vectorized via broadcasting
    centered_data = data - mean_vector

    return centered_data, mean_vector


def validate_centering(centered_data: np.ndarray, tolerance: float = 1e-10) -> bool:
    """
    Validate that data is properly centered.

    Args:
        centered_data: Data that should have zero mean
        tolerance: Maximum allowed deviation from zero

    Returns:
        True if properly centered
    """
    feature_means = np.mean(centered_data, axis=0)
    return np.all(np.abs(feature_means) < tolerance)
