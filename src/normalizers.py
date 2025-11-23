"""
Normalization Methods Module for L17 Project

Implements Z-Score, Min-Max, and IQR-based normalization using NumPy vectorization.
All methods learn parameters from training data and apply to test data.
"""

import numpy as np
from typing import Tuple, Dict


def normalize_zscore(
    train_data: np.ndarray,
    test_data: np.ndarray = None
) -> Tuple[np.ndarray, np.ndarray, Dict]:
    """
    Apply Z-Score normalization (standardization).

    Z-Score transforms data to have mean=0 and std=1.
    Formula: z = (x - mean) / std

    Args:
        train_data: Training data to fit and transform
        test_data: Optional test data to transform

    Returns:
        Tuple of (normalized_train, normalized_test, params)
    """
    # Learn parameters from training data only
    mean = np.mean(train_data, axis=0)
    std = np.std(train_data, axis=0)

    # Avoid division by zero
    std = np.where(std == 0, 1, std)

    # Transform training data
    train_normalized = (train_data - mean) / std

    # Transform test data if provided
    test_normalized = None
    if test_data is not None:
        test_normalized = (test_data - mean) / std

    params = {'mean': mean, 'std': std, 'method': 'zscore'}

    return train_normalized, test_normalized, params


def normalize_minmax(
    train_data: np.ndarray,
    test_data: np.ndarray = None,
    feature_range: Tuple[float, float] = (0, 1)
) -> Tuple[np.ndarray, np.ndarray, Dict]:
    """
    Apply Min-Max normalization.

    Scales data to a specified range (default 0-1).
    Formula: x_scaled = (x - min) / (max - min) * (range_max - range_min) + range_min

    Args:
        train_data: Training data to fit and transform
        test_data: Optional test data to transform
        feature_range: Target range for scaling

    Returns:
        Tuple of (normalized_train, normalized_test, params)
    """
    range_min, range_max = feature_range

    # Learn parameters from training data
    data_min = np.min(train_data, axis=0)
    data_max = np.max(train_data, axis=0)

    # Avoid division by zero
    data_range = data_max - data_min
    data_range = np.where(data_range == 0, 1, data_range)

    # Transform training data
    train_normalized = (train_data - data_min) / data_range
    train_normalized = train_normalized * (range_max - range_min) + range_min

    # Transform test data if provided
    test_normalized = None
    if test_data is not None:
        test_normalized = (test_data - data_min) / data_range
        test_normalized = test_normalized * (range_max - range_min) + range_min

    params = {
        'min': data_min,
        'max': data_max,
        'range': feature_range,
        'method': 'minmax'
    }

    return train_normalized, test_normalized, params


def normalize_iqr(
    train_data: np.ndarray,
    test_data: np.ndarray = None
) -> Tuple[np.ndarray, np.ndarray, Dict]:
    """
    Apply IQR-based (Robust) normalization.

    Uses median and interquartile range instead of mean and std.
    More robust to outliers.
    Formula: x_scaled = (x - median) / IQR

    Args:
        train_data: Training data to fit and transform
        test_data: Optional test data to transform

    Returns:
        Tuple of (normalized_train, normalized_test, params)
    """
    # Calculate median and IQR from training data
    median = np.median(train_data, axis=0)
    q1 = np.percentile(train_data, 25, axis=0)
    q3 = np.percentile(train_data, 75, axis=0)
    iqr = q3 - q1

    # Avoid division by zero
    iqr = np.where(iqr == 0, 1, iqr)

    # Transform training data
    train_normalized = (train_data - median) / iqr

    # Transform test data if provided
    test_normalized = None
    if test_data is not None:
        test_normalized = (test_data - median) / iqr

    params = {
        'median': median,
        'q1': q1,
        'q3': q3,
        'iqr': iqr,
        'method': 'iqr'
    }

    return train_normalized, test_normalized, params


def apply_normalization(
    train_data: np.ndarray,
    test_data: np.ndarray,
    method: str
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Apply specified normalization method.

    Args:
        train_data: Training data
        test_data: Test data
        method: One of 'zscore', 'minmax', 'iqr'

    Returns:
        Tuple of (normalized_train, normalized_test)
    """
    if method == 'zscore':
        train_norm, test_norm, _ = normalize_zscore(train_data, test_data)
    elif method == 'minmax':
        train_norm, test_norm, _ = normalize_minmax(train_data, test_data)
    elif method == 'iqr':
        train_norm, test_norm, _ = normalize_iqr(train_data, test_data)
    else:
        raise ValueError(f"Unknown normalization method: {method}")

    return train_norm, test_norm


def get_normalization_methods() -> Dict[str, str]:
    """
    Get available normalization methods with descriptions.

    Returns:
        Dictionary mapping method name to description
    """
    return {
        'zscore': 'Z-Score (mean=0, std=1) - sensitive to outliers',
        'minmax': 'Min-Max (scales to 0-1) - preserves relationships',
        'iqr': 'IQR-based (robust) - handles outliers well'
    }
