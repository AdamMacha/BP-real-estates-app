"""
mh.py – Substitution-cipher breaker based on bigram statistics and
Metropolis-Hastings sampling.

All functions are standalone so the module can be imported or used from a CLI.

"""

from __future__ import annotations

import random
from typing import List, Optional, Tuple

import numpy as np


# --------------------------------------------------------------------------- #
# Helpers                                                                     #
# --------------------------------------------------------------------------- #
def get_bigrams(text: str) -> List[str]:
    """Return overlapping bigrams contained in *text*.

    Args:
        text: Input string.

    Returns:
        List of consecutive bigrams whose length is ``len(text) - 1``.
    """
    return [text[i : i + 2] for i in range(len(text) - 1)]


def transition_matrix(bigrams: List[str], alphabet: List[str]) -> np.ndarray:
    """Count bigram occurrences and return a smoothed transition matrix.

    Args:
        bigrams: Bigrams observed in text.
        alphabet: List of allowed characters. Row and column order matches
            the permutation key.

    Returns:
        A NumPy array of shape ``(len(alphabet), len(alphabet))``. Zero counts
        are replaced by 1 so that ``log()`` is always defined.
    """
    size = len(alphabet)
    tm = np.zeros((size, size), dtype=int)
    idx = {char: i for i, char in enumerate(alphabet)}

    for bi in bigrams:
        if bi[0] in idx and bi[1] in idx:
            i, j = idx[bi[0]], idx[bi[1]]
            tm[i, j] += 1

    tm[tm == 0] = 1
    return tm


def substitute_decrypt(ciphertext: str, key: List[str], alphabet: List[str]) -> str:
    """Decrypt *ciphertext* using a simple mono-alphabetic substitution *key*.

    Args:
        ciphertext: Encrypted text.
        key: A permutation of *alphabet* that defines the substitution mapping.
        alphabet: The original alphabet (plaintext symbols).

    Returns:
        Decrypted plaintext candidate.
    """
    reverse_mapping = dict(zip(key, alphabet))
    return "".join(reverse_mapping.get(c, c) for c in ciphertext)


def plausibility(text: str, tm_ref: np.ndarray, alphabet: List[str]) -> float:
    """Compute log-likelihood of *text* given reference bigram statistics.

    The score is::

        Σ_{i,j}  n_ij · log(p_ij)

    where ``n_ij`` are counts from *text* and ``p_ij`` come from *tm_ref*.

    Args:
        text: Candidate plaintext.
        tm_ref: Reference bigram counts (already smoothed with 1).
        alphabet: Alphabet.

    Returns:
        Log-likelihood value (higher ⇒ more plausible).
    """
    tm_obs = transition_matrix(get_bigrams(text), alphabet)
    log_tm_ref = np.log(tm_ref)
    return float(np.sum(log_tm_ref * tm_obs))


# --------------------------------------------------------------------------- #
# Main algorithm                                                              #
# --------------------------------------------------------------------------- #
def prolom_substitute(  # pylint: disable=too-many-locals
    text: str,
    tm_ref: np.ndarray,
    iterations: int,
    alphabet: List[str],
    start_key: Optional[List[str]] = None,
) -> Tuple[List[str], str, float]:
    """Break a mono-alphabetic substitution cipher with Metropolis-Hastings.

    Args:
        text: Cipher-text to crack.
        tm_ref: Reference transition matrix (smoothed counts).
        iterations: Number of MH steps.
        alphabet: Alphabet to permute.
        start_key: Optional initial key; if *None*, a random permutation
            is used.

    Returns:
        Tuple ``(best_key, decrypted_text, log_likelihood)``.
    """
    current_key = (
        random.sample(alphabet, len(alphabet)) if start_key is None else start_key[:]
    )

    decrypted = substitute_decrypt(text, current_key, alphabet)
    p_current = plausibility(decrypted, tm_ref, alphabet)

    for step in range(iterations):
        candidate_key = current_key[:]
        pos1, pos2 = random.sample(range(len(alphabet)), 2)
        candidate_key[pos1], candidate_key[pos2] = (
            candidate_key[pos2],
            candidate_key[pos1],
        )

        decrypted_candidate = substitute_decrypt(text, candidate_key, alphabet)
        p_candidate = plausibility(decrypted_candidate, tm_ref, alphabet)

        q = p_candidate / p_current

        if q > 1 or random.random() < 0.01:
            current_key = candidate_key
            p_current = p_candidate

        if (step + 1) % 50 == 0:
            print(f"Iteration {step + 1}, log-likelihood: {p_current:.2f}")

    best_decrypted = substitute_decrypt(text, current_key, alphabet)
    return current_key, best_decrypted, p_current
