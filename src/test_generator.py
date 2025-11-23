"""
Test Sentence Generator for L17 Project

Generates test sentences for KNN classification using the same domain as training.
"""

import numpy as np
from typing import List, Tuple
from src.data_generator import get_domain_templates
from src.vectorizer import SentenceVectorizer
import random


def generate_test_sentences(
    n_test: int,
    domain: str,
    groups: List[str],
    exclude_sentences: List[str] = None
) -> Tuple[List[str], List[str]]:
    """
    Generate test sentences from the same domain as training data.

    Args:
        n_test: Number of test sentences to generate
        domain: Domain name (e.g., "Sentiment")
        groups: List of group names
        exclude_sentences: Training sentences to avoid duplicating

    Returns:
        Tuple of (test_sentences, test_labels)
    """
    templates = get_domain_templates()
    exclude_set = set(exclude_sentences) if exclude_sentences else set()

    if domain not in templates:
        raise ValueError(f"Unknown domain: {domain}")

    domain_templates = templates[domain]
    test_sentences = []
    test_labels = []

    per_group = n_test // 3
    remaining = n_test % 3

    # Different modifiers for test sentences
    test_modifiers = [
        " for sure", " without doubt", " I believe",
        " in my opinion", " clearly", " obviously",
        " definitely", " undoubtedly"
    ]

    for i, group in enumerate(groups):
        if group not in domain_templates:
            continue

        group_templates = domain_templates[group]
        count = per_group + (1 if i < remaining else 0)
        generated = 0
        attempts = 0
        max_attempts = count * 10

        while generated < count and attempts < max_attempts:
            attempts += 1
            template_idx = (generated + len(groups)) % len(group_templates)
            base = group_templates[template_idx]

            # Create variant
            modifier = random.choice(test_modifiers)
            sentence = base + modifier

            # Ensure unique and not in training
            if sentence not in exclude_set and sentence not in test_sentences:
                test_sentences.append(sentence)
                test_labels.append(group)
                generated += 1

    # Shuffle
    combined = list(zip(test_sentences, test_labels))
    random.shuffle(combined)
    if combined:
        test_sentences, test_labels = zip(*combined)
        return list(test_sentences), list(test_labels)

    return [], []


def vectorize_test_sentences(
    test_sentences: List[str],
    vectorizer: SentenceVectorizer
) -> np.ndarray:
    """
    Vectorize test sentences using the fitted training vectorizer.

    Args:
        test_sentences: List of test sentences
        vectorizer: Fitted vectorizer from training

    Returns:
        NumPy array of test vectors
    """
    print(f"Vectorizing {len(test_sentences)} test sentences...")
    return vectorizer.transform(test_sentences)


def split_train_test(
    sentences: List[str],
    labels: List[str],
    vectors: np.ndarray,
    test_ratio: float = 0.2
) -> Tuple[List, List, np.ndarray, List, List, np.ndarray]:
    """
    Split existing data into train and test sets.

    Args:
        sentences: All sentences
        labels: All labels
        vectors: All vectors
        test_ratio: Proportion for test set

    Returns:
        Tuple of (train_sentences, train_labels, train_vectors,
                  test_sentences, test_labels, test_vectors)
    """
    n = len(sentences)
    indices = list(range(n))
    random.shuffle(indices)

    split_idx = int(n * (1 - test_ratio))

    train_idx = indices[:split_idx]
    test_idx = indices[split_idx:]

    train_sentences = [sentences[i] for i in train_idx]
    train_labels = [labels[i] for i in train_idx]
    train_vectors = vectors[train_idx]

    test_sentences = [sentences[i] for i in test_idx]
    test_labels = [labels[i] for i in test_idx]
    test_vectors = vectors[test_idx]

    return (train_sentences, train_labels, train_vectors,
            test_sentences, test_labels, test_vectors)
