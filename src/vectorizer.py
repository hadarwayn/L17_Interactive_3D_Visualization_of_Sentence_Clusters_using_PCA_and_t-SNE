"""
Sentence Vectorization Module for L17 Project

Converts sentences to vectors using TF-IDF with SVD for dimensionality,
or simple word embeddings. No external API calls required.
"""

import numpy as np
from typing import List, Tuple, Optional
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
import time


class SentenceVectorizer:
    """Vectorizes sentences using TF-IDF + SVD for semantic embeddings."""

    def __init__(self, n_dimensions: int = 100):
        """
        Initialize the vectorizer.

        Args:
            n_dimensions: Number of dimensions for output vectors
        """
        self.n_dimensions = n_dimensions
        self.tfidf = TfidfVectorizer(
            max_features=5000,
            ngram_range=(1, 2),
            stop_words='english',
            min_df=1
        )
        self.svd: Optional[TruncatedSVD] = None
        self._fitted = False

    def fit_transform(
        self,
        sentences: List[str]
    ) -> np.ndarray:
        """
        Fit the vectorizer and transform sentences to vectors.

        Args:
            sentences: List of sentences to vectorize

        Returns:
            NumPy array of shape (n_sentences, n_dimensions)
        """
        print(f"Vectorizing {len(sentences)} sentences...")
        start_time = time.time()

        # Apply TF-IDF
        tfidf_matrix = self.tfidf.fit_transform(sentences)

        # Reduce dimensions with SVD
        n_components = min(self.n_dimensions, tfidf_matrix.shape[1] - 1, len(sentences) - 1)
        self.svd = TruncatedSVD(n_components=n_components, random_state=42)
        vectors = self.svd.fit_transform(tfidf_matrix)

        # Normalize vectors
        norms = np.linalg.norm(vectors, axis=1, keepdims=True)
        norms = np.where(norms == 0, 1, norms)  # Avoid division by zero
        vectors = vectors / norms

        self._fitted = True
        elapsed = time.time() - start_time
        print(f"Vectorization completed in {elapsed:.2f}s")
        print(f"Output shape: {vectors.shape}")

        return vectors.astype(np.float32)

    def transform(self, sentences: List[str]) -> np.ndarray:
        """
        Transform new sentences using fitted vectorizer.

        Args:
            sentences: List of sentences to transform

        Returns:
            NumPy array of shape (n_sentences, n_dimensions)
        """
        if not self._fitted:
            raise ValueError("Vectorizer must be fitted before transform")

        tfidf_matrix = self.tfidf.transform(sentences)
        vectors = self.svd.transform(tfidf_matrix)

        # Normalize
        norms = np.linalg.norm(vectors, axis=1, keepdims=True)
        norms = np.where(norms == 0, 1, norms)
        vectors = vectors / norms

        return vectors.astype(np.float32)


def vectorize_sentences(sentences: List[str], n_dims: int = 100) -> np.ndarray:
    """
    Convenience function to vectorize sentences.

    Args:
        sentences: List of sentences to vectorize
        n_dims: Number of output dimensions

    Returns:
        NumPy array of sentence vectors
    """
    vectorizer = SentenceVectorizer(n_dimensions=n_dims)
    return vectorizer.fit_transform(sentences)


def load_or_train_vectorizer(
    sentences: List[str],
    n_dims: int = 100
) -> Tuple[SentenceVectorizer, np.ndarray]:
    """
    Load existing vectorizer or train a new one.

    Args:
        sentences: Training sentences
        n_dims: Number of dimensions

    Returns:
        Tuple of (vectorizer, vectors)
    """
    vectorizer = SentenceVectorizer(n_dimensions=n_dims)
    vectors = vectorizer.fit_transform(sentences)
    return vectorizer, vectors


def validate_vectors(vectors: np.ndarray) -> bool:
    """
    Validate that vectors are properly formed.

    Args:
        vectors: NumPy array of vectors to validate

    Returns:
        True if vectors are valid
    """
    if vectors is None or len(vectors) == 0:
        return False

    # Check for NaN or Inf
    if np.any(np.isnan(vectors)):
        return False
    if np.any(np.isinf(vectors)):
        return False

    # Check dimensionality consistency
    if len(vectors.shape) != 2:
        return False

    # Check that vectors have reasonable magnitudes
    norms = np.linalg.norm(vectors, axis=1)
    if np.any(norms == 0):
        return False

    return True


def sentence_to_vector(
    sentence: str,
    vectorizer: SentenceVectorizer
) -> np.ndarray:
    """
    Convert a single sentence to a vector.

    Args:
        sentence: Single sentence to vectorize
        vectorizer: Fitted vectorizer instance

    Returns:
        1D NumPy array representing the sentence
    """
    vectors = vectorizer.transform([sentence])
    return vectors[0]
