"""
KNN Classifier Module for L17 Project

Implements K-Nearest Neighbors with multiple normalization and distance options.
Runs all 18 configurations (3 normalizations × 3 distances × 2 k values).
"""

import numpy as np
from typing import List, Dict, Tuple, Any
from collections import Counter
from src.normalizers import apply_normalization
from src.distance_metrics import calculate_all_distances


def knn_classify(
    test_point: np.ndarray,
    train_data: np.ndarray,
    train_labels: List[str],
    k: int,
    distance_metric: str
) -> Tuple[str, List[Tuple[float, str]]]:
    """
    Classify a single test point using KNN.

    Args:
        test_point: Vector to classify
        train_data: Training vectors
        train_labels: Labels for training data
        k: Number of neighbors
        distance_metric: 'euclidean', 'manhattan', or 'chebyshev'

    Returns:
        Tuple of (predicted_label, list of (distance, label) for k neighbors)
    """
    # Calculate distances to all training points
    distances = calculate_all_distances(test_point, train_data, distance_metric)

    # Get indices of k nearest neighbors
    k_nearest_idx = np.argsort(distances)[:k]

    # Get labels and distances of neighbors
    neighbors = [
        (float(distances[i]), train_labels[i])
        for i in k_nearest_idx
    ]

    # Majority vote
    neighbor_labels = [train_labels[i] for i in k_nearest_idx]
    label_counts = Counter(neighbor_labels)
    predicted_label = label_counts.most_common(1)[0][0]

    return predicted_label, neighbors


def classify_all_test(
    test_data: np.ndarray,
    train_data: np.ndarray,
    train_labels: List[str],
    k: int,
    distance_metric: str,
    normalization: str
) -> Dict[str, Any]:
    """
    Classify all test points with a specific configuration.

    Args:
        test_data: Test vectors
        train_data: Training vectors
        train_labels: Training labels
        k: Number of neighbors
        distance_metric: Distance metric name
        normalization: Normalization method name

    Returns:
        Dictionary with predictions and metadata
    """
    # Apply normalization
    train_norm, test_norm = apply_normalization(train_data, test_data, normalization)

    predictions = []
    neighbor_info = []

    for test_point in test_norm:
        pred, neighbors = knn_classify(
            test_point, train_norm, train_labels, k, distance_metric
        )
        predictions.append(pred)
        neighbor_info.append(neighbors)

    return {
        'predictions': predictions,
        'neighbors': neighbor_info,
        'k': k,
        'distance_metric': distance_metric,
        'normalization': normalization
    }


def run_all_knn_configurations(
    train_vectors: np.ndarray,
    train_labels: List[str],
    test_vectors: np.ndarray,
    test_labels: List[str],
    use_clusters: bool = False,
    cluster_labels: List[int] = None
) -> Dict[str, Any]:
    """
    Run KNN with all 18 configurations.

    Configurations: 3 normalizations × 3 distances × 2 k values

    Args:
        train_vectors: Training data vectors
        train_labels: True labels for training
        test_vectors: Test data vectors
        test_labels: True labels for test (for accuracy)
        use_clusters: If True, also classify against cluster labels
        cluster_labels: K-Means cluster assignments for training

    Returns:
        Dictionary with all results and accuracy metrics
    """
    normalizations = ['zscore', 'minmax', 'iqr']
    distance_metrics = ['euclidean', 'manhattan', 'chebyshev']
    k_values = [3, 5]

    results = {
        'configurations': [],
        'best_config': None,
        'best_accuracy': 0.0
    }

    print("\nRunning KNN with all configurations...")
    print("-" * 50)

    for norm in normalizations:
        for dist in distance_metrics:
            for k in k_values:
                # Classify against true labels
                config_result = classify_all_test(
                    test_vectors, train_vectors, train_labels,
                    k, dist, norm
                )

                # Calculate accuracy
                correct = sum(
                    1 for pred, true in zip(config_result['predictions'], test_labels)
                    if pred == true
                )
                accuracy = correct / len(test_labels)

                config_result['accuracy'] = accuracy
                config_result['correct'] = correct
                config_result['total'] = len(test_labels)
                config_result['config_name'] = f"{norm}_{dist}_k{k}"

                # Also classify against clusters if provided
                if use_clusters and cluster_labels is not None:
                    cluster_result = classify_all_test(
                        test_vectors, train_vectors,
                        [str(c) for c in cluster_labels],
                        k, dist, norm
                    )
                    config_result['cluster_predictions'] = cluster_result['predictions']

                results['configurations'].append(config_result)

                # Track best
                if accuracy > results['best_accuracy']:
                    results['best_accuracy'] = accuracy
                    results['best_config'] = config_result['config_name']

                print(f"  {norm:8} + {dist:10} (k={k}): {accuracy:.1%}")

    print("-" * 50)
    print(f"Best: {results['best_config']} with {results['best_accuracy']:.1%}")

    return results


def classify_against_true_labels(
    test_vectors: np.ndarray,
    train_vectors: np.ndarray,
    train_labels: List[str],
    k: int = 3,
    distance_metric: str = 'euclidean',
    normalization: str = 'zscore'
) -> List[str]:
    """
    Convenience function for classification against true labels.

    Args:
        test_vectors: Test data
        train_vectors: Training data
        train_labels: Training labels
        k: Number of neighbors
        distance_metric: Distance metric
        normalization: Normalization method

    Returns:
        List of predicted labels
    """
    result = classify_all_test(
        test_vectors, train_vectors, train_labels,
        k, distance_metric, normalization
    )
    return result['predictions']


def classify_against_kmeans_clusters(
    test_vectors: np.ndarray,
    train_vectors: np.ndarray,
    cluster_labels: np.ndarray,
    k: int = 3,
    distance_metric: str = 'euclidean',
    normalization: str = 'zscore'
) -> List[int]:
    """
    Classify test points against K-Means cluster labels.

    Args:
        test_vectors: Test data
        train_vectors: Training data
        cluster_labels: K-Means cluster assignments
        k: Number of neighbors
        distance_metric: Distance metric
        normalization: Normalization method

    Returns:
        List of predicted cluster IDs
    """
    str_labels = [str(c) for c in cluster_labels]
    result = classify_all_test(
        test_vectors, train_vectors, str_labels,
        k, distance_metric, normalization
    )
    return [int(p) for p in result['predictions']]
