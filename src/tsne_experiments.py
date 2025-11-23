"""
t-SNE Parameter Experiments Module for L17 Project

Runs t-SNE with multiple perplexity and learning rate values.
"""

import numpy as np
from typing import Dict, List, Any
from src.tsne_wrapper import tsne_reduce_to_3d


def run_perplexity_experiments(
    vectors: np.ndarray,
    perplexities: List[float] = None
) -> Dict[str, Any]:
    """
    Run t-SNE with different perplexity values.

    Args:
        vectors: Input data
        perplexities: List of perplexity values to test

    Returns:
        Dictionary with results for each perplexity
    """
    if perplexities is None:
        perplexities = [5, 30, 100]

    print("\n" + "=" * 50)
    print("PERPLEXITY EXPERIMENTS")
    print("=" * 50)

    results = {}

    for perplexity in perplexities:
        print(f"\n--- Perplexity = {perplexity} ---")
        reduced, metrics = tsne_reduce_to_3d(
            vectors,
            perplexity=perplexity
        )

        results[f"perplexity_{int(perplexity)}"] = {
            'reduced_vectors': reduced,
            'metrics': metrics,
            'perplexity': perplexity
        }

    return results


def run_learning_rate_experiments(
    vectors: np.ndarray,
    learning_rates: List[float] = None
) -> Dict[str, Any]:
    """
    Run t-SNE with different learning rate values.

    Args:
        vectors: Input data
        learning_rates: List of learning rate values to test

    Returns:
        Dictionary with results for each learning rate
    """
    if learning_rates is None:
        learning_rates = [50, 200, 1000]

    print("\n" + "=" * 50)
    print("LEARNING RATE EXPERIMENTS")
    print("=" * 50)

    results = {}

    for lr in learning_rates:
        print(f"\n--- Learning Rate = {lr} ---")
        reduced, metrics = tsne_reduce_to_3d(
            vectors,
            perplexity=30.0,
            learning_rate=lr
        )

        results[f"lr_{int(lr)}"] = {
            'reduced_vectors': reduced,
            'metrics': metrics,
            'learning_rate': lr
        }

    return results


def compare_tsne_results(
    perplexity_results: Dict[str, Any],
    learning_rate_results: Dict[str, Any]
) -> str:
    """
    Generate a comparison report of t-SNE experiments.

    Args:
        perplexity_results: Results from perplexity experiments
        learning_rate_results: Results from learning rate experiments

    Returns:
        Formatted comparison report
    """
    lines = [
        "",
        "=" * 60,
        "t-SNE PARAMETER COMPARISON",
        "=" * 60,
        "",
        "PERPLEXITY COMPARISON",
        "-" * 40,
        "",
        "| Perplexity | KL Divergence | Time (s) | Observations |",
        "|------------|---------------|----------|--------------|",
    ]

    for key, result in perplexity_results.items():
        perp = result['perplexity']
        kl = result['metrics']['kl_divergence']
        time_s = result['metrics']['execution_time_sec']

        if perp <= 10:
            obs = "Very local, fragmented"
        elif perp <= 40:
            obs = "Balanced (recommended)"
        else:
            obs = "Global, merged clusters"

        lines.append(f"| {perp:10.0f} | {kl:13.4f} | {time_s:8.2f} | {obs:12} |")

    lines.extend([
        "",
        "LEARNING RATE COMPARISON",
        "-" * 40,
        "",
        "| Learning Rate | KL Divergence | Time (s) | Observations |",
        "|---------------|---------------|----------|--------------|",
    ])

    for key, result in learning_rate_results.items():
        lr = result['learning_rate']
        kl = result['metrics']['kl_divergence']
        time_s = result['metrics']['execution_time_sec']

        if lr <= 100:
            obs = "Slow, careful"
        elif lr <= 500:
            obs = "Balanced"
        else:
            obs = "Fast, may overshoot"

        lines.append(f"| {lr:13.0f} | {kl:13.4f} | {time_s:8.2f} | {obs:12} |")

    lines.extend([
        "",
        "RECOMMENDATIONS",
        "-" * 40,
        "• Start with perplexity=30, learning_rate=200",
        "• If clusters are too fragmented, increase perplexity",
        "• If clusters overlap too much, decrease perplexity",
        "• Higher learning rate = faster but potentially less stable",
        "",
        "=" * 60,
    ])

    return "\n".join(lines)


def find_best_parameters(
    vectors: np.ndarray,
    labels: List[str]
) -> Dict[str, Any]:
    """
    Find best t-SNE parameters based on cluster separation.

    Args:
        vectors: Input data
        labels: True labels for evaluation

    Returns:
        Dictionary with best parameters and their metrics
    """
    from sklearn.metrics import silhouette_score

    perplexities = [5, 15, 30, 50]
    learning_rates = [100, 200, 500]

    best_score = -1
    best_params = {}
    best_reduced = None

    for perp in perplexities:
        for lr in learning_rates:
            try:
                reduced, metrics = tsne_reduce_to_3d(
                    vectors,
                    perplexity=perp,
                    learning_rate=lr
                )

                score = silhouette_score(reduced, labels)

                if score > best_score:
                    best_score = score
                    best_params = {
                        'perplexity': perp,
                        'learning_rate': lr,
                        'silhouette_score': round(score, 4),
                        'kl_divergence': metrics['kl_divergence']
                    }
                    best_reduced = reduced

            except Exception as e:
                print(f"Failed with perp={perp}, lr={lr}: {e}")

    return {
        'best_params': best_params,
        'best_reduced': best_reduced
    }
