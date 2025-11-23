"""
PCA Step 3: Eigenvalue Decomposition

Computes eigenvalues and eigenvectors of the covariance matrix.
Uses NumPy's linear algebra functions.
"""

import numpy as np
from typing import Tuple


def compute_eigen(cov_matrix: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    """
    Compute eigenvalues and eigenvectors of the covariance matrix.

    Eigenvalues represent the amount of variance along each eigenvector.
    Eigenvectors represent the principal directions of variance.

    Args:
        cov_matrix: Covariance matrix of shape (n_features, n_features)

    Returns:
        Tuple of:
        - eigenvalues: 1D array of eigenvalues
        - eigenvectors: 2D array where each column is an eigenvector

    Note:
        Uses np.linalg.eigh which is optimized for symmetric matrices
        and guarantees real eigenvalues.
    """
    # Use eigh for symmetric matrices (covariance matrices are symmetric)
    # This is more numerically stable and faster than eig
    eigenvalues, eigenvectors = np.linalg.eigh(cov_matrix)

    return eigenvalues, eigenvectors


def sort_eigen_desc(
    eigenvalues: np.ndarray,
    eigenvectors: np.ndarray
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Sort eigenvalues and eigenvectors in descending order.

    PCA requires components ordered by explained variance (eigenvalue).

    Args:
        eigenvalues: 1D array of eigenvalues
        eigenvectors: 2D array of eigenvectors (columns)

    Returns:
        Tuple of sorted (eigenvalues, eigenvectors)
    """
    # Get indices that would sort eigenvalues in descending order
    sorted_indices = np.argsort(eigenvalues)[::-1]

    # Reorder both arrays
    sorted_eigenvalues = eigenvalues[sorted_indices]
    sorted_eigenvectors = eigenvectors[:, sorted_indices]

    return sorted_eigenvalues, sorted_eigenvectors


def validate_eigenvectors(eigenvectors: np.ndarray, tolerance: float = 1e-6) -> bool:
    """
    Validate that eigenvectors are orthonormal.

    Orthonormal means:
    1. Each vector has unit length (norm = 1)
    2. Vectors are orthogonal (dot product = 0)

    Args:
        eigenvectors: Matrix of eigenvectors (columns)
        tolerance: Maximum deviation allowed

    Returns:
        True if eigenvectors are orthonormal
    """
    n = eigenvectors.shape[1]

    # Check each vector has unit length
    for i in range(n):
        norm = np.linalg.norm(eigenvectors[:, i])
        if abs(norm - 1.0) > tolerance:
            return False

    # Check orthogonality (V^T @ V should be identity)
    product = np.dot(eigenvectors.T, eigenvectors)
    identity = np.eye(n)

    return np.allclose(product, identity, atol=tolerance)


def get_eigen_stats(eigenvalues: np.ndarray) -> dict:
    """
    Get statistics about eigenvalues.

    Args:
        eigenvalues: Array of eigenvalues (sorted descending)

    Returns:
        Dictionary with eigenvalue statistics
    """
    total = np.sum(eigenvalues)
    explained_ratio = eigenvalues / total if total > 0 else np.zeros_like(eigenvalues)
    cumulative_ratio = np.cumsum(explained_ratio)

    return {
        'n_components': len(eigenvalues),
        'total_variance': float(total),
        'top_3_eigenvalues': eigenvalues[:3].tolist(),
        'top_3_explained': explained_ratio[:3].tolist(),
        'cumulative_top_3': float(cumulative_ratio[2]) if len(cumulative_ratio) > 2 else None
    }
