import random
import math
import numpy as np
from typing import Optional, Tuple


def get_bigrams(text: str) -> list[str]:
    return [text[i : i + 2] for i in range(len(text) - 1)]


def transition_matrix(bigrams: list[str], alphabet: list[str]) -> np.ndarray:
    size = len(alphabet)
    TM = np.zeros((size, size), dtype=int)
    idx = {char: i for i, char in enumerate(alphabet)}

    for bigram in bigrams:
        if bigram[0] in idx and bigram[1] in idx:
            i, j = idx[bigram[0]], idx[bigram[1]]
            TM[i][j] += 1

    # Zamezíme log(0) tím, že nuly nahradíme jedničkami
    TM[TM == 0] = 1

    return TM


def substitute_decrypt(ciphertext: str, key: list[str], alphabet: list[str]) -> str:
    reverse_mapping = {k: a for k, a in zip(key, alphabet)}
    return "".join(reverse_mapping.get(c, c) for c in ciphertext)


def plausibility(text: str, TM_ref: np.ndarray, alphabet: list[str]) -> float:
    bigrams = get_bigrams(text)
    TM_obs = transition_matrix(bigrams, alphabet)
    # Výpočet pravděpodobnosti: log pravděpodobnosti z referenční matice × výskyty v pozorované
    log_TM_ref = np.log(TM_ref)
    likelihood = np.sum(log_TM_ref * TM_obs)
    return float(likelihood)


def prolom_substitute(
    text: str,
    TM_ref: np.ndarray,
    iterations: int,
    alphabet: list[str],
    start_key: Optional[list[str]] = None,
) -> Tuple[list[str], str, float]:
    if start_key is None:
        current_key = random.sample(alphabet, len(alphabet))
    else:
        current_key = start_key[:]

    decrypted = substitute_decrypt(text, current_key, alphabet)
    p_current = plausibility(decrypted, TM_ref, alphabet)

    for i in range(iterations):
        candidate_key = current_key[:]
        i1, i2 = random.sample(range(len(alphabet)), 2)
        candidate_key[i1], candidate_key[i2] = candidate_key[i2], candidate_key[i1]

        decrypted_candidate = substitute_decrypt(text, candidate_key, alphabet)
        p_candidate = plausibility(decrypted_candidate, TM_ref, alphabet)

        q = p_candidate / p_current

        if q > 1 or random.random() < 0.01:
            current_key = candidate_key
            p_current = p_candidate

        if (i + 1) % 50 == 0:
            print(f"Iterace {i + 1}, log pravděpodobnost: {p_current:.2f}")

    best_decrypted = substitute_decrypt(text, current_key, alphabet)
    return current_key, best_decrypted, p_current
