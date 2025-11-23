"""
K-Means Clustering Module for L17 Project

Applies K-Means clustering to sentence vectors and compares with true labels.
"""

import numpy as np
from sklearn.cluster import KMeans
from typing import Tuple, Dict, List
import time


def run_kmeans(
    vectors: np.ndarray,
    k: int = 3,
    random_state: int = 42
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Run K-Means clustering on sentence vectors.

    Args:
        vectors: Input vectors of shape (n_samples, n_features)
        k: Number of clusters
        random_state: Random seed for reproducibility

    Returns:
        Tuple of (cluster_labels, centroids)
    """
    print(f"Running K-Means with k={k}...")
    start_time = time.time()

    kmeans = KMeans(
        n_clusters=k,
        random_state=random_state,
        n_init=10,
        max_iter=300
    )

    labels = kmeans.fit_predict(vectors)
    centroids = kmeans.cluster_centers_

    elapsed = time.time() - start_time
    print(f"K-Means completed in {elapsed:.2f}s")
    print(f"Iterations to convergence: {kmeans.n_iter_}")

    return labels, centroids


def calculate_inertia(
    vectors: np.ndarray,
    centroids: np.ndarray,
    labels: np.ndarray
) -> float:
    """
    Calculate within-cluster sum of squares (inertia).

    Args:
        vectors: Data points
        centroids: Cluster centers
        labels: Cluster assignments

    Returns:
        Total inertia value
    """
    inertia = 0.0
    for i, (vec, label) in enumerate(zip(vectors, labels)):
        centroid = centroids[label]
        inertia += np.sum((vec - centroid) ** 2)
    return float(inertia)


def compare_clusters_to_truth(
    kmeans_labels: np.ndarray,
    true_labels: List[str]
) -> Dict[str, any]:
    """
    Compare K-Means cluster assignments to true labels.

    Args:
        kmeans_labels: Cluster IDs from K-Means
        true_labels: Ground truth category labels

    Returns:
        Dictionary with comparison metrics and mapping
    """
    from sklearn.metrics import (
        adjusted_rand_score,
        homogeneity_score,
        completeness_score,
        v_measure_score
    )

    # Calculate metrics
    ari = adjusted_rand_score(true_labels, kmeans_labels)
    homogeneity = homogeneity_score(true_labels, kmeans_labels)
    completeness = completeness_score(true_labels, kmeans_labels)
    v_measure = v_measure_score(true_labels, kmeans_labels)

    # Create cluster-to-label mapping
    unique_clusters = np.unique(kmeans_labels)
    unique_true = list(set(true_labels))
    cluster_mapping = {}

    for cluster in unique_clusters:
        cluster_mask = kmeans_labels == cluster
        cluster_true_labels = [true_labels[i] for i in range(len(true_labels)) if cluster_mask[i]]

        # Find majority label
        from collections import Counter
        label_counts = Counter(cluster_true_labels)
        majority_label = label_counts.most_common(1)[0][0]
        purity = label_counts[majority_label] / len(cluster_true_labels)

        cluster_mapping[int(cluster)] = {
            'majority_label': majority_label,
            'purity': purity,
            'size': len(cluster_true_labels),
            'distribution': dict(label_counts)
        }

    return {
        'adjusted_rand_index': round(ari, 4),
        'homogeneity': round(homogeneity, 4),
        'completeness': round(completeness, 4),
        'v_measure': round(v_measure, 4),
        'cluster_mapping': cluster_mapping
    }


def get_cluster_predictions(
    kmeans_labels: np.ndarray,
    cluster_mapping: Dict[int, Dict]
) -> List[str]:
    """
    Convert cluster IDs to predicted labels using mapping.

    Args:
        kmeans_labels: Cluster assignments
        cluster_mapping: Mapping from cluster ID to label info

    Returns:
        List of predicted labels
    """
    predictions = []
    for cluster_id in kmeans_labels:
        majority_label = cluster_mapping[int(cluster_id)]['majority_label']
        predictions.append(majority_label)
    return predictions
