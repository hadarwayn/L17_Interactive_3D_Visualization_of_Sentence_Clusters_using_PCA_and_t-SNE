"""
Distance Metrics Module for L17 Project

Implements Euclidean (L2), Manhattan (L1), and Chebyshev (L∞) distances.
All implementations use NumPy vectorization (no Python loops).
"""

import numpy as np
from typing import Dict


def euclidean_distance(a: np.ndarray, b: np.ndarray) -> float:
    """
    Calculate Euclidean (L2) distance between two vectors.

    Formula: sqrt(sum((a_i - b_i)^2))

    Args:
        a: First vector
        b: Second vector

    Returns:
        Euclidean distance (float)
    """
    return float(np.sqrt(np.sum((a - b) ** 2)))


def manhattan_distance(a: np.ndarray, b: np.ndarray) -> float:
    """
    Calculate Manhattan (L1) distance between two vectors.

    Formula: sum(|a_i - b_i|)

    Args:
        a: First vector
        b: Second vector

    Returns:
        Manhattan distance (float)
    """
    return float(np.sum(np.abs(a - b)))


def chebyshev_distance(a: np.ndarray, b: np.ndarray) -> float:
    """
    Calculate Chebyshev (L∞) distance between two vectors.

    Formula: max(|a_i - b_i|)

    Args:
        a: First vector
        b: Second vector

    Returns:
        Chebyshev distance (float)
    """
    return float(np.max(np.abs(a - b)))


def calculate_all_distances(
    point: np.ndarray,
    dataset: np.ndarray,
    metric: str
) -> np.ndarray:
    """
    Calculate distances from a point to all points in dataset.

    Uses vectorized operations for efficiency.

    Args:
        point: Single point vector
        dataset: Array of points (n_samples, n_features)
        metric: Distance metric ('euclidean', 'manhattan', 'chebyshev')

    Returns:
        Array of distances (n_samples,)
    """
    # Calculate differences (vectorized)
    diff = dataset - point  # Shape: (n_samples, n_features)

    if metric == 'euclidean':
        # L2 norm: sqrt(sum of squares)
        distances = np.sqrt(np.sum(diff ** 2, axis=1))

    elif metric == 'manhattan':
        # L1 norm: sum of absolute differences
        distances = np.sum(np.abs(diff), axis=1)

    elif metric == 'chebyshev':
        # L-infinity norm: max absolute difference
        distances = np.max(np.abs(diff), axis=1)

    else:
        raise ValueError(f"Unknown metric: {metric}")

    return distances


def calculate_pairwise_distances(
    data: np.ndarray,
    metric: str = 'euclidean'
) -> np.ndarray:
    """
    Calculate pairwise distances between all points.

    Args:
        data: Array of points (n_samples, n_features)
        metric: Distance metric

    Returns:
        Distance matrix (n_samples, n_samples)
    """
    n = len(data)
    distances = np.zeros((n, n))

    for i in range(n):
        distances[i] = calculate_all_distances(data[i], data, metric)

    return distances


def get_distance_metrics() -> Dict[str, str]:
    """
    Get available distance metrics with descriptions.

    Returns:
        Dictionary mapping metric name to description
    """
    return {
        'euclidean': 'Euclidean (L2) - straight-line distance',
        'manhattan': 'Manhattan (L1) - city-block distance',
        'chebyshev': 'Chebyshev (L∞) - maximum difference'
    }


def validate_metric(metric: str) -> bool:
    """
    Check if a metric name is valid.

    Args:
        metric: Metric name to validate

    Returns:
        True if valid
    """
    return metric in ['euclidean', 'manhattan', 'chebyshev']
