
"""
Data Loader for L17 Project

This module handles loading and validating the output data from the L16 project,
which serves as the input for the L17 visualization.
"""

import json
from pathlib import Path
from typing import Dict, List, Any, Tuple
import numpy as np

def load_l16_data(data_path: Path) -> Dict[str, Any]:
    """
    Loads and validates the L16 project output data from a JSON file.

    This function reads the specified JSON file, checks for the presence of
    required keys, and converts the sentence vectors into a NumPy array.

    Args:
        data_path: The path to the 'pipeline_results.json' file.

    Returns:
        A dictionary containing the loaded data:
        - 'sentences': List of original sentence strings.
        - 'sentence_vectors': NumPy array of sentence embeddings.
        - 'true_labels': List of original group labels.
        - 'kmeans_labels': List of K-Means cluster labels.

    Raises:
        FileNotFoundError: If the specified data_path does not exist.
        ValueError: If the JSON file is missing required keys or is malformed.
    """
    if not data_path.exists():
        raise FileNotFoundError(f"❌ Data file not found at: {data_path}")

    try:
        with open(data_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        raise ValueError(f"❌ Error decoding JSON from {data_path}: {e}")

    # Validate required keys
    required_keys = ['sentences', 'sentence_vectors', 'true_labels', 'kmeans_labels']
    for key in required_keys:
        if key not in data:
            raise ValueError(f"❌ Missing required key '{key}' in {data_path}")

    # Convert sentence_vectors to NumPy array and validate consistency
    try:
        data['sentence_vectors'] = np.array(data['sentence_vectors'], dtype=np.float32)
    except Exception as e:
        raise ValueError(f"❌ Could not convert 'sentence_vectors' to a NumPy array: {e}")

    num_sentences = len(data['sentences'])
    if not all(len(lst) == num_sentences for lst in [data['sentence_vectors'], data['true_labels'], data['kmeans_labels']]):
        raise ValueError("❌ Mismatch in the number of items between sentences, vectors, and labels.")

    print(f"✅ Data successfully loaded from {data_path}")
    print(f"   - Found {len(data['sentences'])} sentences.")
    print(f"   - Vector dimensions: {data['sentence_vectors'].shape[1]}")

    return data
