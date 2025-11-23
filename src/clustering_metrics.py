"""
Clustering Quality Metrics Module for L17 Project

Calculates and displays comprehensive clustering evaluation metrics.
"""

import numpy as np
from sklearn.metrics import (
    silhouette_score,
    calinski_harabasz_score,
    davies_bouldin_score
)
from typing import Dict, List
import json
from pathlib import Path


def calculate_silhouette_score(
    vectors: np.ndarray,
    labels: np.ndarray
) -> float:
    """
    Calculate silhouette score for clustering quality.

    The silhouette score measures how similar a point is to its own cluster
    compared to other clusters. Range: -1 to 1 (higher is better).

    Args:
        vectors: Data points
        labels: Cluster assignments

    Returns:
        Silhouette score
    """
    if len(np.unique(labels)) < 2:
        return 0.0

    return float(silhouette_score(vectors, labels))


def calculate_all_metrics(
    vectors: np.ndarray,
    labels: np.ndarray,
    true_labels: List[str]
) -> Dict[str, float]:
    """
    Calculate all clustering quality metrics.

    Args:
        vectors: Data points
        labels: K-Means cluster assignments
        true_labels: Ground truth labels

    Returns:
        Dictionary of all metrics
    """
    from sklearn.metrics import (
        adjusted_rand_score,
        normalized_mutual_info_score,
        homogeneity_score,
        completeness_score,
        v_measure_score
    )

    metrics = {}

    # Unsupervised metrics (don't need true labels)
    if len(np.unique(labels)) >= 2:
        metrics['silhouette_score'] = round(
            silhouette_score(vectors, labels), 4
        )
        metrics['calinski_harabasz_score'] = round(
            calinski_harabasz_score(vectors, labels), 4
        )
        metrics['davies_bouldin_score'] = round(
            davies_bouldin_score(vectors, labels), 4
        )

    # Supervised metrics (compare to true labels)
    metrics['adjusted_rand_index'] = round(
        adjusted_rand_score(true_labels, labels), 4
    )
    metrics['normalized_mutual_info'] = round(
        normalized_mutual_info_score(true_labels, labels), 4
    )
    metrics['homogeneity'] = round(
        homogeneity_score(true_labels, labels), 4
    )
    metrics['completeness'] = round(
        completeness_score(true_labels, labels), 4
    )
    metrics['v_measure'] = round(
        v_measure_score(true_labels, labels), 4
    )

    return metrics


def generate_clustering_report(
    metrics: Dict[str, float],
    cluster_info: Dict[int, Dict]
) -> str:
    """
    Generate a human-readable clustering quality report.

    Args:
        metrics: Dictionary of calculated metrics
        cluster_info: Information about each cluster

    Returns:
        Formatted report string
    """
    lines = [
        "=" * 60,
        "CLUSTERING QUALITY REPORT",
        "=" * 60,
        "",
        "UNSUPERVISED METRICS (No ground truth needed)",
        "-" * 40,
    ]

    if 'silhouette_score' in metrics:
        score = metrics['silhouette_score']
        quality = "Excellent" if score > 0.5 else "Good" if score > 0.3 else "Fair" if score > 0 else "Poor"
        lines.append(f"Silhouette Score: {score:.4f} ({quality})")
        lines.append("  Range: -1 to 1, higher is better")
        lines.append("  Measures how well-defined clusters are")
        lines.append("")

    if 'davies_bouldin_score' in metrics:
        score = metrics['davies_bouldin_score']
        quality = "Excellent" if score < 0.5 else "Good" if score < 1 else "Fair" if score < 2 else "Poor"
        lines.append(f"Davies-Bouldin Index: {score:.4f} ({quality})")
        lines.append("  Lower is better (0 = perfect separation)")
        lines.append("")

    if 'calinski_harabasz_score' in metrics:
        lines.append(f"Calinski-Harabasz Index: {metrics['calinski_harabasz_score']:.2f}")
        lines.append("  Higher is better (no upper limit)")
        lines.append("")

    lines.extend([
        "",
        "SUPERVISED METRICS (Compared to true labels)",
        "-" * 40,
    ])

    if 'adjusted_rand_index' in metrics:
        ari = metrics['adjusted_rand_index']
        quality = "Excellent" if ari > 0.8 else "Good" if ari > 0.5 else "Fair" if ari > 0.2 else "Poor"
        lines.append(f"Adjusted Rand Index: {ari:.4f} ({quality})")
        lines.append("  Range: -1 to 1, 1 = perfect match to true labels")
        lines.append("")

    if 'homogeneity' in metrics:
        lines.append(f"Homogeneity: {metrics['homogeneity']:.4f}")
        lines.append("  Each cluster contains only members of a single class")
        lines.append("")

    if 'completeness' in metrics:
        lines.append(f"Completeness: {metrics['completeness']:.4f}")
        lines.append("  All members of a class are in the same cluster")
        lines.append("")

    if 'v_measure' in metrics:
        lines.append(f"V-Measure: {metrics['v_measure']:.4f}")
        lines.append("  Harmonic mean of homogeneity and completeness")
        lines.append("")

    lines.extend([
        "",
        "CLUSTER COMPOSITION",
        "-" * 40,
    ])

    for cluster_id, info in cluster_info.items():
        lines.append(f"Cluster {cluster_id}:")
        lines.append(f"  Size: {info['size']} sentences")
        lines.append(f"  Majority Label: {info['majority_label']}")
        lines.append(f"  Purity: {info['purity']:.1%}")
        lines.append(f"  Distribution: {info['distribution']}")
        lines.append("")

    lines.append("=" * 60)

    return "\n".join(lines)


def save_metrics_json(
    metrics: Dict[str, float],
    filepath: Path
) -> None:
    """Save metrics to JSON file."""
    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)

    with open(filepath, 'w') as f:
        json.dump(metrics, f, indent=2)

    print(f"Metrics saved to {filepath}")


def visualize_cluster_distribution(
    labels: np.ndarray,
    true_labels: List[str]
) -> Dict[str, Dict[str, int]]:
    """
    Create a distribution summary for visualization.

    Args:
        labels: K-Means cluster assignments
        true_labels: Ground truth labels

    Returns:
        Nested dictionary of cluster -> true_label -> count
    """
    from collections import defaultdict

    distribution = defaultdict(lambda: defaultdict(int))

    for cluster, true_label in zip(labels, true_labels):
        distribution[f"Cluster {cluster}"][true_label] += 1

    return {k: dict(v) for k, v in distribution.items()}
