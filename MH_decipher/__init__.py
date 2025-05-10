"""This module provides functions for substitution cipher encryption and decryption."""

# pylint: disable=C0103
from .encryption import substitute_encrypt, substitute_decrypt
from .mh import prolom_substitute

# from .bigrams import get_bigrams, transition_matrix
# from .plausibility import plausibility

__all__ = [
    "substitute_encrypt",
    "substitute_decrypt",
    # "get_bigrams",
    # "transition_matrix",
    "plausibility",
    "prolom_substitute",
]
