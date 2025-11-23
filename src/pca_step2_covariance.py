"""
PCA Step 2: Covariance Matrix Calculation

Computes the covariance matrix from centered data.
Pure NumPy implementation.
"""

import numpy as np


def calculate_covariance_matrix(centered_data: np.ndarray) -> np.ndarray:
    """
    Calculate the covariance matrix from centered data.

    The covariance matrix captures the relationships between features.
    - Diagonal entries are variances of each feature
    - Off-diagonal entries are covariances between feature pairs

    Formula: Cov = (X^T @ X) / (n - 1)

    Args:
        centered_data: Mean-centered data of shape (n_samples, n_features)

    Returns:
        Covariance matrix of shape (n_features, n_features)

    Example:
        >>> centered = np.array([[1, 2], [-1, -2], [0, 0]])
        >>> cov = calculate_covariance_matrix(centered)
        >>> cov.shape
        (2, 2)
    """
    n_samples = centered_data.shape[0]

    # Calculate covariance matrix using matrix multiplication
    # This is equivalent to: cov[i,j] = sum(x[:,i] * x[:,j]) / (n-1)
    cov_matrix = np.dot(centered_data.T, centered_data) / (n_samples - 1)

    return cov_matrix


def validate_covariance_matrix(cov_matrix: np.ndarray) -> bool:
    """
    Validate that a covariance matrix is properly formed.

    A valid covariance matrix must be:
    1. Square
    2. Symmetric
    3. Have non-negative diagonal (variances)

    Args:
        cov_matrix: Matrix to validate

    Returns:
        True if valid covariance matrix
    """
    # Check square
    if cov_matrix.shape[0] != cov_matrix.shape[1]:
        return False

    # Check symmetric
    if not np.allclose(cov_matrix, cov_matrix.T):
        return False

    # Check non-negative diagonal
    if np.any(np.diag(cov_matrix) < -1e-10):
        return False

    return True


def get_covariance_stats(cov_matrix: np.ndarray) -> dict:
    """
    Get statistics about the covariance matrix.

    Args:
        cov_matrix: Covariance matrix

    Returns:
        Dictionary with statistics
    """
    variances = np.diag(cov_matrix)

    return {
        'shape': cov_matrix.shape,
        'total_variance': float(np.sum(variances)),
        'max_variance': float(np.max(variances)),
        'min_variance': float(np.min(variances)),
        'mean_variance': float(np.mean(variances)),
        'is_symmetric': bool(np.allclose(cov_matrix, cov_matrix.T))
    }
