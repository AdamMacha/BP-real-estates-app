"""Unit tests for mh.py – substitution-cipher utilities.

The tests cover:
* get_bigrams – length and contents
* transition_matrix – counting and smoothing
* substitute_decrypt – identity and round-trip check
* plausibility – reference text vs. noise
* prolom_substitute – quick smoke test
"""

from __future__ import annotations

import random

import pytest

from MH_decipher import mh


ALPHABET = list("abcdefghijklmnopqrstuvwxyz")
TEXT_PLAIN = "hellothere"
KEY_SHIFT_1 = ALPHABET[1:] + ALPHABET[:1]  # Caesar +1


# --------------------------------------------------------------------------- #
# get_bigrams                                                                  #
# --------------------------------------------------------------------------- #
def test_get_bigrams_length() -> None:
    """len(get_bigrams(text)) must equal len(text) – 1."""
    assert len(mh.get_bigrams("abc")) == 2


def test_get_bigrams_content() -> None:
    """Concrete bigram output sanity check."""
    assert mh.get_bigrams("abc") == ["ab", "bc"]
    assert mh.get_bigrams("a") == []


# --------------------------------------------------------------------------- #
# transition_matrix                                                            #
# --------------------------------------------------------------------------- #
def test_transition_matrix_counts() -> None:
    """transition_matrix should count occurrences and smooth zeros."""
    bigrams = ["ab", "ab", "bc"]
    tm = mh.transition_matrix(bigrams, ALPHABET)
    idx = {c: i for i, c in enumerate(ALPHABET)}
    assert tm[idx["a"], idx["b"]] == 2
    assert tm[idx["b"], idx["c"]] == 1
    # all entries should be > 0 (zeros replaced by ones)
    assert (tm > 0).all()


# --------------------------------------------------------------------------- #
# substitute_decrypt                                                           #
# --------------------------------------------------------------------------- #
def test_substitute_decrypt_identity() -> None:
    """Key identical to alphabet must return the original text."""
    assert mh.substitute_decrypt(TEXT_PLAIN, ALPHABET, ALPHABET) == TEXT_PLAIN


def test_substitute_decrypt_roundtrip() -> None:
    """Encrypt with a Caesar-shift key and decrypt back – must match original."""
    forward = dict(zip(ALPHABET, KEY_SHIFT_1))
    ciphertext = "".join(forward[c] for c in TEXT_PLAIN)
    decrypted = mh.substitute_decrypt(ciphertext, KEY_SHIFT_1, ALPHABET)
    assert decrypted == TEXT_PLAIN


# --------------------------------------------------------------------------- #
# plausibility                                                                 #
# --------------------------------------------------------------------------- #
def test_plausibility_reference_higher_than_noise() -> None:
    """Reference text should score higher than random noise."""
    tm_ref = mh.transition_matrix(mh.get_bigrams(TEXT_PLAIN), ALPHABET)
    p_same = mh.plausibility(TEXT_PLAIN, tm_ref, ALPHABET)
    p_noise = mh.plausibility("zzzzzzzzzz", tm_ref, ALPHABET)
    assert p_same > p_noise


# --------------------------------------------------------------------------- #
# prolom_substitute – smoke test                                               #
# --------------------------------------------------------------------------- #
@pytest.mark.flaky(reruns=3)  # requires pytest-rerunfailures
def test_prolom_substitute_smoke() -> None:
    """Quick sanity test: lengths and types of MH sampler outputs."""
    random.seed(42)  # deterministic run
    tm_ref = mh.transition_matrix(mh.get_bigrams(TEXT_PLAIN), ALPHABET)
    key, decrypted, score = mh.prolom_substitute(
        TEXT_PLAIN,
        tm_ref,
        iterations=10,
        alphabet=ALPHABET,
        start_key=ALPHABET[:],
    )
    assert len(key) == len(ALPHABET)
    assert len(decrypted) == len(TEXT_PLAIN)
    assert isinstance(score, float)
