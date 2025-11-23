"""
Data Validation and Storage Module for L17 Project

Validates generated data and saves/loads to standardized formats.
"""

import json
import pickle
import numpy as np
from pathlib import Path
from typing import Dict, List, Any, Optional


def validate_dataset(data: Dict[str, Any]) -> bool:
    """
    Validate that a dataset has the correct structure and content.

    Args:
        data: Dictionary containing dataset components

    Returns:
        True if dataset is valid

    Raises:
        ValueError: If validation fails with specific reason
    """
    required_keys = ['sentences', 'sentence_vectors', 'true_labels']

    for key in required_keys:
        if key not in data:
            raise ValueError(f"Missing required key: {key}")

    sentences = data['sentences']
    vectors = data['sentence_vectors']
    labels = data['true_labels']

    # Check types
    if not isinstance(sentences, list):
        raise ValueError("'sentences' must be a list")

    if not isinstance(vectors, np.ndarray):
        raise ValueError("'sentence_vectors' must be a NumPy array")

    if not isinstance(labels, list):
        raise ValueError("'true_labels' must be a list")

    # Check lengths match
    n_samples = len(sentences)
    if len(vectors) != n_samples:
        raise ValueError(
            f"Vector count ({len(vectors)}) doesn't match sentence count ({n_samples})"
        )
    if len(labels) != n_samples:
        raise ValueError(
            f"Label count ({len(labels)}) doesn't match sentence count ({n_samples})"
        )

    # Validate vectors
    if np.any(np.isnan(vectors)):
        raise ValueError("Vectors contain NaN values")
    if np.any(np.isinf(vectors)):
        raise ValueError("Vectors contain infinite values")

    # Validate sentences
    for i, sentence in enumerate(sentences):
        if not isinstance(sentence, str):
            raise ValueError(f"Sentence at index {i} is not a string")
        if not sentence.strip():
            raise ValueError(f"Sentence at index {i} is empty")

    # Validate labels
    unique_labels = set(labels)
    if len(unique_labels) < 2:
        raise ValueError("Must have at least 2 unique labels")

    return True


def save_dataset(
    data: Dict[str, Any],
    filepath: Path,
    format: str = 'json'
) -> None:
    """
    Save dataset to file in specified format.

    Args:
        data: Dataset dictionary to save
        filepath: Path to save file
        format: 'json' or 'pickle'
    """
    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)

    if format == 'json':
        # Convert numpy arrays to lists for JSON
        json_data = {}
        for key, value in data.items():
            if isinstance(value, np.ndarray):
                json_data[key] = value.tolist()
            else:
                json_data[key] = value

        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(json_data, f, indent=2)

    elif format == 'pickle':
        with open(filepath, 'wb') as f:
            pickle.dump(data, f)

    else:
        raise ValueError(f"Unsupported format: {format}")

    print(f"Dataset saved to {filepath}")


def load_dataset(filepath: Path) -> Dict[str, Any]:
    """
    Load dataset from file.

    Args:
        filepath: Path to dataset file

    Returns:
        Dataset dictionary with numpy arrays restored
    """
    filepath = Path(filepath)

    if not filepath.exists():
        raise FileNotFoundError(f"Dataset file not found: {filepath}")

    if filepath.suffix == '.json':
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # Convert lists back to numpy arrays
        if 'sentence_vectors' in data:
            data['sentence_vectors'] = np.array(
                data['sentence_vectors'],
                dtype=np.float32
            )
        if 'test_vectors' in data:
            data['test_vectors'] = np.array(
                data['test_vectors'],
                dtype=np.float32
            )

    elif filepath.suffix in ['.pkl', '.pickle']:
        with open(filepath, 'rb') as f:
            data = pickle.load(f)

    else:
        raise ValueError(f"Unsupported file format: {filepath.suffix}")

    print(f"Dataset loaded from {filepath}")
    return data


def create_pipeline_results(
    sentences: List[str],
    vectors: np.ndarray,
    true_labels: List[str],
    domain: str,
    kmeans_labels: Optional[List[int]] = None,
    test_sentences: Optional[List[str]] = None,
    test_vectors: Optional[np.ndarray] = None,
    test_labels: Optional[List[str]] = None
) -> Dict[str, Any]:
    """
    Create a complete pipeline results dictionary.

    Args:
        sentences: Training sentences
        vectors: Sentence vectors
        true_labels: Ground truth labels
        domain: Domain name
        kmeans_labels: Optional K-Means cluster assignments
        test_sentences: Optional test sentences
        test_vectors: Optional test sentence vectors
        test_labels: Optional test labels

    Returns:
        Complete pipeline results dictionary
    """
    results = {
        'sentences': sentences,
        'sentence_vectors': vectors,
        'true_labels': true_labels,
        'domain': domain,
        'n_samples': len(sentences),
        'n_dimensions': vectors.shape[1],
        'unique_labels': list(set(true_labels)),
    }

    if kmeans_labels is not None:
        results['kmeans_labels'] = kmeans_labels

    if test_sentences is not None:
        results['test_sentences'] = test_sentences
        results['test_vectors'] = test_vectors
        results['test_labels'] = test_labels
        results['n_test'] = len(test_sentences)

    return results
