"""
Validation utilities for L17 project.
"""

from typing import Tuple, Optional, Any
import numpy as np


def validate_positive_int(value: Any, name: str = "value") -> Tuple[bool, Optional[str]]:
    """Validate that value is a positive integer."""
    if not isinstance(value, int):
        return False, f"{name} must be an integer"
    if value <= 0:
        return False, f"{name} must be positive"
    return True, None


def validate_range(
    value: float,
    min_val: float,
    max_val: float,
    name: str = "value"
) -> Tuple[bool, Optional[str]]:
    """Validate that value is within range."""
    if value < min_val or value > max_val:
        return False, f"{name} must be between {min_val} and {max_val}"
    return True, None


def validate_array_shape(
    arr: np.ndarray,
    expected_dims: int,
    name: str = "array"
) -> Tuple[bool, Optional[str]]:
    """Validate array dimensionality."""
    if len(arr.shape) != expected_dims:
        return False, f"{name} must have {expected_dims} dimensions"
    return True, None


def validate_no_nan(arr: np.ndarray, name: str = "array") -> Tuple[bool, Optional[str]]:
    """Validate array has no NaN values."""
    if np.any(np.isnan(arr)):
        return False, f"{name} contains NaN values"
    return True, None


def validate_no_inf(arr: np.ndarray, name: str = "array") -> Tuple[bool, Optional[str]]:
    """Validate array has no infinite values."""
    if np.any(np.isinf(arr)):
        return False, f"{name} contains infinite values"
    return True, None
