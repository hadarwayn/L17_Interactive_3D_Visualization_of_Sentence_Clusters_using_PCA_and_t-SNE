"""
t-SNE Metrics Module for L17 Project

Calculates t-SNE specific quality metrics and comparisons.
"""

import numpy as np
from typing import Dict, List
from sklearn.metrics import silhouette_score


def calculate_kl_divergence_quality(kl_divergence: float) -> str:
    """
    Assess KL divergence quality.

    Lower KL divergence means better preservation of neighborhood structure.

    Args:
        kl_divergence: The KL divergence value from t-SNE

    Returns:
        Quality assessment string
    """
    if kl_divergence < 0.5:
        return "Excellent - very good neighborhood preservation"
    elif kl_divergence < 1.0:
        return "Good - acceptable neighborhood preservation"
    elif kl_divergence < 2.0:
        return "Fair - some neighborhood distortion"
    else:
        return "Poor - significant neighborhood distortion"


def measure_cluster_separation(
    reduced_coords: np.ndarray,
    labels: List[str]
) -> Dict[str, float]:
    """
    Measure how well clusters are separated in reduced space.

    Args:
        reduced_coords: 3D coordinates from t-SNE
        labels: Labels for each point

    Returns:
        Dictionary with separation metrics
    """
    # Silhouette score
    sil_score = silhouette_score(reduced_coords, labels)

    # Calculate inter-cluster and intra-cluster distances
    unique_labels = list(set(labels))
    cluster_centers = {}
    intra_distances = {}

    for label in unique_labels:
        mask = np.array([l == label for l in labels])
        cluster_points = reduced_coords[mask]
        center = np.mean(cluster_points, axis=0)
        cluster_centers[label] = center

        # Mean distance to center (intra-cluster)
        distances = np.sqrt(np.sum((cluster_points - center) ** 2, axis=1))
        intra_distances[label] = float(np.mean(distances))

    # Inter-cluster distances
    inter_distances = []
    for i, label1 in enumerate(unique_labels):
        for label2 in unique_labels[i + 1:]:
            dist = np.sqrt(np.sum(
                (cluster_centers[label1] - cluster_centers[label2]) ** 2
            ))
            inter_distances.append(dist)

    avg_intra = np.mean(list(intra_distances.values()))
    avg_inter = np.mean(inter_distances) if inter_distances else 0

    # Separation ratio (higher is better)
    separation_ratio = avg_inter / avg_intra if avg_intra > 0 else 0

    return {
        'silhouette_score': round(sil_score, 4),
        'avg_intra_cluster_distance': round(avg_intra, 4),
        'avg_inter_cluster_distance': round(avg_inter, 4),
        'separation_ratio': round(separation_ratio, 4),
        'cluster_compactness': {k: round(v, 4) for k, v in intra_distances.items()}
    }


def compare_to_pca(
    pca_coords: np.ndarray,
    tsne_coords: np.ndarray,
    labels: List[str]
) -> Dict[str, any]:
    """
    Compare t-SNE results to PCA results.

    Args:
        pca_coords: 3D coordinates from PCA
        tsne_coords: 3D coordinates from t-SNE
        labels: Labels for each point

    Returns:
        Dictionary comparing both methods
    """
    pca_separation = measure_cluster_separation(pca_coords, labels)
    tsne_separation = measure_cluster_separation(tsne_coords, labels)

    comparison = {
        'pca': {
            'silhouette': pca_separation['silhouette_score'],
            'separation_ratio': pca_separation['separation_ratio']
        },
        'tsne': {
            'silhouette': tsne_separation['silhouette_score'],
            'separation_ratio': tsne_separation['separation_ratio']
        },
        'winner': {
            'silhouette': 't-SNE' if tsne_separation['silhouette_score'] > pca_separation['silhouette_score'] else 'PCA',
            'separation': 't-SNE' if tsne_separation['separation_ratio'] > pca_separation['separation_ratio'] else 'PCA'
        },
        'analysis': generate_comparison_analysis(pca_separation, tsne_separation)
    }

    return comparison


def generate_comparison_analysis(
    pca_metrics: Dict,
    tsne_metrics: Dict
) -> str:
    """
    Generate human-readable comparison analysis.

    Args:
        pca_metrics: Metrics from PCA
        tsne_metrics: Metrics from t-SNE

    Returns:
        Analysis string
    """
    pca_sil = pca_metrics['silhouette_score']
    tsne_sil = tsne_metrics['silhouette_score']

    lines = []

    if tsne_sil > pca_sil + 0.1:
        lines.append("t-SNE provides significantly better cluster separation.")
        lines.append("This is expected for non-linear data relationships.")
    elif pca_sil > tsne_sil + 0.1:
        lines.append("PCA provides better cluster separation than t-SNE.")
        lines.append("This suggests linear relationships dominate in this data.")
    else:
        lines.append("Both methods provide similar cluster separation.")
        lines.append("PCA is preferred for speed, t-SNE for visualization quality.")

    if tsne_metrics['separation_ratio'] > 2:
        lines.append("t-SNE clusters are well-separated (ratio > 2).")
    elif tsne_metrics['separation_ratio'] < 1:
        lines.append("t-SNE clusters overlap significantly (ratio < 1).")

    return " ".join(lines)


def get_tsne_quality_report(
    kl_divergence: float,
    reduced_coords: np.ndarray,
    labels: List[str]
) -> str:
    """
    Generate a complete t-SNE quality report.

    Args:
        kl_divergence: KL divergence from t-SNE
        reduced_coords: 3D coordinates
        labels: Labels for points

    Returns:
        Formatted report string
    """
    separation = measure_cluster_separation(reduced_coords, labels)
    kl_quality = calculate_kl_divergence_quality(kl_divergence)

    lines = [
        "",
        "t-SNE QUALITY REPORT",
        "=" * 40,
        "",
        f"KL Divergence: {kl_divergence:.4f}",
        f"  Assessment: {kl_quality}",
        "",
        f"Silhouette Score: {separation['silhouette_score']:.4f}",
        f"  (Range: -1 to 1, higher is better)",
        "",
        f"Separation Ratio: {separation['separation_ratio']:.4f}",
        f"  (inter-cluster / intra-cluster distance)",
        f"  Values > 2 indicate well-separated clusters",
        "",
        "Cluster Compactness:",
    ]

    for label, compact in separation['cluster_compactness'].items():
        lines.append(f"  {label}: {compact:.4f}")

    lines.extend(["", "=" * 40])

    return "\n".join(lines)
