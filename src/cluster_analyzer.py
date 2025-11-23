"""
Cluster Analysis Module for L17 Project

Analyzes clustering results and explains why K-Means succeeded or failed.
"""

import numpy as np
from typing import List, Dict, Tuple
from collections import Counter


def analyze_cluster_quality(
    kmeans_labels: np.ndarray,
    true_labels: List[str],
    silhouette: float
) -> str:
    """
    Analyze and explain the overall quality of clustering.

    Args:
        kmeans_labels: Cluster assignments from K-Means
        true_labels: Ground truth labels
        silhouette: Silhouette score

    Returns:
        Human-readable analysis string
    """
    lines = ["CLUSTER QUALITY ANALYSIS", "=" * 40, ""]

    # Analyze silhouette score
    if silhouette > 0.5:
        lines.append("EXCELLENT SEPARATION DETECTED")
        lines.append(f"Silhouette score of {silhouette:.3f} indicates well-defined clusters.")
        lines.append("K-Means successfully found natural groupings in your data.")
    elif silhouette > 0.3:
        lines.append("GOOD SEPARATION DETECTED")
        lines.append(f"Silhouette score of {silhouette:.3f} indicates reasonably defined clusters.")
        lines.append("K-Means performed well, though some overlap exists.")
    elif silhouette > 0:
        lines.append("MODERATE SEPARATION DETECTED")
        lines.append(f"Silhouette score of {silhouette:.3f} indicates some cluster structure.")
        lines.append("Clusters have significant overlap - consider different features.")
    else:
        lines.append("POOR SEPARATION DETECTED")
        lines.append(f"Silhouette score of {silhouette:.3f} indicates overlapping clusters.")
        lines.append("The data may not have clear natural groupings.")

    lines.append("")

    # Analyze cluster-to-label correspondence
    n_clusters = len(np.unique(kmeans_labels))
    n_true_groups = len(set(true_labels))

    if n_clusters == n_true_groups:
        lines.append(f"K-Means found {n_clusters} clusters, matching the {n_true_groups} true groups.")
    else:
        lines.append(f"Note: K-Means found {n_clusters} clusters for {n_true_groups} true groups.")

    # Calculate overall accuracy
    correct = 0
    cluster_majority = {}
    for cluster in np.unique(kmeans_labels):
        mask = kmeans_labels == cluster
        cluster_labels = [true_labels[i] for i, m in enumerate(mask) if m]
        majority = Counter(cluster_labels).most_common(1)[0][0]
        cluster_majority[cluster] = majority

    for i, (cluster, true) in enumerate(zip(kmeans_labels, true_labels)):
        if cluster_majority[cluster] == true:
            correct += 1

    accuracy = correct / len(true_labels) * 100
    lines.append(f"Cluster-to-label agreement: {accuracy:.1f}%")
    lines.append("")

    return "\n".join(lines)


def identify_misclassified_sentences(
    sentences: List[str],
    kmeans_labels: np.ndarray,
    true_labels: List[str],
    cluster_mapping: Dict[int, Dict]
) -> List[Tuple[str, str, str]]:
    """
    Identify sentences that were placed in the "wrong" cluster.

    Args:
        sentences: Original sentence texts
        kmeans_labels: Cluster assignments
        true_labels: Ground truth labels
        cluster_mapping: Mapping from cluster to majority label

    Returns:
        List of (sentence, true_label, predicted_label) tuples for misclassified
    """
    misclassified = []

    for i, (sentence, cluster, true_label) in enumerate(
        zip(sentences, kmeans_labels, true_labels)
    ):
        predicted = cluster_mapping[int(cluster)]['majority_label']
        if predicted != true_label:
            # Truncate long sentences
            display_sentence = sentence[:60] + "..." if len(sentence) > 60 else sentence
            misclassified.append((display_sentence, true_label, predicted))

    return misclassified


def explain_clustering_result(
    domain: str,
    groups: List[str],
    silhouette: float,
    metrics: Dict[str, float],
    n_misclassified: int,
    total: int
) -> str:
    """
    Generate a layman-friendly explanation of clustering results.

    Args:
        domain: The domain name (e.g., "Sentiment")
        groups: Group names in the domain
        silhouette: Silhouette score
        metrics: All clustering metrics
        n_misclassified: Number of misclassified sentences
        total: Total number of sentences

    Returns:
        Plain-English explanation
    """
    lines = [
        "",
        "WHAT DOES THIS MEAN?",
        "=" * 40,
        "",
        f"You generated sentences about {domain} with groups: {', '.join(groups)}.",
        "",
    ]

    # Explain what happened
    if silhouette > 0.5:
        lines.extend([
            "K-Means did a GREAT job!",
            "",
            "Think of it like sorting colored balls into bins without knowing the colors.",
            "K-Means managed to put most same-colored balls together, just by looking",
            "at their positions in space (the sentence meanings).",
            "",
        ])
    elif silhouette > 0.3:
        lines.extend([
            "K-Means did a GOOD job!",
            "",
            "Imagine sorting music into genres without knowing the labels.",
            "K-Means grouped similar-sounding songs together, though some were",
            "hard to categorize (like a jazz-rock fusion).",
            "",
        ])
    else:
        lines.extend([
            "K-Means had DIFFICULTY with this data.",
            "",
            "This is like trying to separate mixed paint colors - some combinations",
            "are too similar to tell apart just by looking.",
            "",
            "This might happen because:",
            f"  - The {groups[0]} and {groups[1]} groups share similar words",
            "  - The sentences are semantically close to each other",
            "  - The embedding model doesn't capture the differences well",
            "",
        ])

    # Add accuracy info
    accuracy = (total - n_misclassified) / total * 100
    lines.append(f"Overall, {accuracy:.1f}% of sentences ended up in the 'right' cluster.")
    lines.append(f"({n_misclassified} out of {total} sentences were in a different cluster")
    lines.append("than most sentences with the same true label)")
    lines.append("")

    # Add actionable insight
    lines.extend([
        "TRY THIS:",
        "-" * 20,
    ])

    if silhouette < 0.3:
        lines.extend([
            "1. Choose a domain with more distinct groups (e.g., Sentiment)",
            "2. Generate more sentences to give K-Means more data",
            "3. The Nature or Technology domains often cluster better",
        ])
    else:
        lines.extend([
            "1. Try visualizing with t-SNE to see the clusters in 3D",
            "2. Adjust t-SNE perplexity to see different cluster structures",
            "3. Compare PCA vs t-SNE to see which shows better separation",
        ])

    lines.append("")
    return "\n".join(lines)
