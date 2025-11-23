"""
Metrics Aggregator for L17 Project

Collects and organizes all timing, quality, and accuracy metrics.
"""

import json
import time
from pathlib import Path
from typing import Dict, Any, List
from datetime import datetime


def create_metrics_structure() -> Dict[str, Any]:
    """
    Create the base metrics structure.

    Returns:
        Empty metrics dictionary with all sections
    """
    return {
        'timestamp': datetime.now().isoformat(),
        'dataset': {},
        'pca': {},
        'tsne': {},
        'kmeans': {},
        'knn': {},
        'pipeline': {}
    }


def add_dataset_metrics(
    metrics: Dict[str, Any],
    n_sentences: int,
    n_dimensions: int,
    domain: str,
    groups: List[str],
    n_test: int
) -> Dict[str, Any]:
    """Add dataset information to metrics."""
    metrics['dataset'] = {
        'n_sentences': n_sentences,
        'n_dimensions': n_dimensions,
        'domain': domain,
        'groups': groups,
        'n_test': n_test,
        'sentences_per_group': n_sentences // len(groups)
    }
    return metrics


def add_pca_metrics(
    metrics: Dict[str, Any],
    execution_time: float,
    explained_variance: List[float],
    n_components: int
) -> Dict[str, Any]:
    """Add PCA metrics."""
    metrics['pca'] = {
        'algorithm': 'PCA (NumPy from scratch)',
        'n_components': n_components,
        'execution_time_sec': round(execution_time, 4),
        'explained_variance_ratio': [round(v, 4) for v in explained_variance],
        'total_explained_variance': round(sum(explained_variance), 4)
    }
    return metrics


def add_tsne_metrics(
    metrics: Dict[str, Any],
    perplexity: float,
    execution_time: float,
    n_iter: int,
    kl_divergence: float
) -> Dict[str, Any]:
    """Add t-SNE metrics for a specific run."""
    if 'tsne' not in metrics:
        metrics['tsne'] = {}

    key = f'perplexity_{int(perplexity)}'
    metrics['tsne'][key] = {
        'perplexity': perplexity,
        'execution_time_sec': round(execution_time, 4),
        'n_iter': n_iter,
        'kl_divergence': round(kl_divergence, 4)
    }
    return metrics


def add_kmeans_metrics(
    metrics: Dict[str, Any],
    silhouette: float,
    inertia: float,
    n_clusters: int,
    comparison: Dict[str, float]
) -> Dict[str, Any]:
    """Add K-Means clustering metrics."""
    metrics['kmeans'] = {
        'n_clusters': n_clusters,
        'silhouette_score': round(silhouette, 4),
        'inertia': round(inertia, 2),
        'adjusted_rand_index': comparison.get('adjusted_rand_index', 0),
        'homogeneity': comparison.get('homogeneity', 0),
        'completeness': comparison.get('completeness', 0),
        'v_measure': comparison.get('v_measure', 0)
    }
    return metrics


def add_knn_metrics(
    metrics: Dict[str, Any],
    best_config: str,
    best_accuracy: float,
    all_accuracies: Dict[str, float]
) -> Dict[str, Any]:
    """Add KNN classification metrics."""
    metrics['knn'] = {
        'best_configuration': best_config,
        'best_accuracy': round(best_accuracy, 4),
        'all_configurations': {
            k: round(v, 4) for k, v in all_accuracies.items()
        }
    }
    return metrics


def add_pipeline_metrics(
    metrics: Dict[str, Any],
    total_time: float,
    stages: Dict[str, float]
) -> Dict[str, Any]:
    """Add overall pipeline metrics."""
    metrics['pipeline'] = {
        'total_time_sec': round(total_time, 2),
        'stage_times': {k: round(v, 2) for k, v in stages.items()}
    }
    return metrics


def save_metrics(metrics: Dict[str, Any], filepath: Path) -> None:
    """Save metrics to JSON file."""
    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)

    with open(filepath, 'w') as f:
        json.dump(metrics, f, indent=2)

    print(f"Metrics saved to {filepath}")


def load_metrics(filepath: Path) -> Dict[str, Any]:
    """Load metrics from JSON file."""
    with open(filepath, 'r') as f:
        return json.load(f)


def generate_metrics_report(metrics: Dict[str, Any]) -> str:
    """
    Generate a human-readable metrics report.

    Args:
        metrics: Complete metrics dictionary

    Returns:
        Formatted report string
    """
    lines = [
        "=" * 60,
        "PERFORMANCE METRICS REPORT",
        f"Generated: {metrics.get('timestamp', 'Unknown')}",
        "=" * 60,
        "",
        "DATASET",
        "-" * 40,
    ]

    ds = metrics.get('dataset', {})
    lines.extend([
        f"  Sentences: {ds.get('n_sentences', 'N/A')}",
        f"  Dimensions: {ds.get('n_dimensions', 'N/A')}",
        f"  Domain: {ds.get('domain', 'N/A')}",
        f"  Groups: {', '.join(ds.get('groups', []))}",
        "",
        "PCA PERFORMANCE",
        "-" * 40,
    ])

    pca = metrics.get('pca', {})
    lines.extend([
        f"  Execution time: {pca.get('execution_time_sec', 'N/A')}s",
        f"  Explained variance: {pca.get('explained_variance_ratio', [])}",
        f"  Total explained: {pca.get('total_explained_variance', 'N/A')}",
        "",
        "t-SNE PERFORMANCE",
        "-" * 40,
    ])

    for key, tsne in metrics.get('tsne', {}).items():
        lines.extend([
            f"  {key}:",
            f"    Time: {tsne.get('execution_time_sec', 'N/A')}s",
            f"    KL Divergence: {tsne.get('kl_divergence', 'N/A')}",
        ])

    lines.extend(["", "K-MEANS CLUSTERING", "-" * 40])
    km = metrics.get('kmeans', {})
    lines.extend([
        f"  Silhouette Score: {km.get('silhouette_score', 'N/A')}",
        f"  Adjusted Rand Index: {km.get('adjusted_rand_index', 'N/A')}",
        "",
        "KNN CLASSIFICATION",
        "-" * 40,
    ])

    knn = metrics.get('knn', {})
    lines.extend([
        f"  Best Config: {knn.get('best_configuration', 'N/A')}",
        f"  Best Accuracy: {knn.get('best_accuracy', 'N/A')}",
        "",
        "PIPELINE TIMING",
        "-" * 40,
    ])

    pipeline = metrics.get('pipeline', {})
    lines.append(f"  Total Time: {pipeline.get('total_time_sec', 'N/A')}s")

    for stage, time_val in pipeline.get('stage_times', {}).items():
        lines.append(f"    {stage}: {time_val}s")

    lines.extend(["", "=" * 60])

    return "\n".join(lines)
