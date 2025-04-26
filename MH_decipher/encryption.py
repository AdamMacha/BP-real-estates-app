"""Substitution cipher encryption and decryption module."""

from typing import Dict

_ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ_"


def substitute_encrypt(plaintext: str, key: str) -> str:
    """
    Encrypts the given plaintext using a substitution cipher with the specified key.

    The key must be a permutation of the fixed alphabet "ABCDEFGHIJKLMNOPQRSTUVWXYZ_".
    Each character in the plaintext is replaced by its corresponding character in the key.
    Characters not in the alphabet remain unchanged.

    Args:
        plaintext (str): The text to encrypt.
        key (str): A permutation of the fixed alphabet used as the substitution key.

    Returns:
        str: The encrypted ciphertext.

    Raises:
        ValueError: If the key is not a valid permutation of the alphabet.

    Example:
        >>> substitute_encrypt("HELLO_WORLD", "DEFGHIJKLMNOPQRSTUVWXYZ_ABC")
        'KHOORCZRUOG'
    """
    _validate_key(key)

    mapping = _make_mapping(_ALPHABET, key)
    result = _substitute_characters(plaintext, mapping)

    return result


def substitute_decrypt(ciphertext: str, key: str) -> str:
    """
    Decrypts ciphertext using a substitution cipher and the specified key.

    Validates that the key is a permutation of the fixed alphabet. Substitutes each
    character in the ciphertext according to the reverse mapping defined by the key,
    returning the resulting plaintext.

    Args:
        ciphertext (str): The text to decrypt.
        key (str): A permutation of the fixed alphabet used for decryption.

    Returns:
        str: The decrypted plaintext.

    Raises:
        ValueError: If the key is not a valid permutation of the alphabet.

    Example:
        >>> ciphertext = "EAOCSRBGQLCYHFHUCSUYQLCPDMCYHFHUQLCPDMCEAOCODVNACFDV"
        >>> key = "DEFGHIJKLMNOPQRSTUVWXYZ_ABC"
        >>> plaintext = substitute_decrypt(ciphertext, key)
        >>> print(plaintext)
        BYL_POZDNI_VECER_PRVNI_MAJ_VECERNI_MAJ_BYL_LASKY_CAS
    """
    _validate_key(key)

    mapping = _make_mapping(key, _ALPHABET)
    result = _substitute_characters(ciphertext, mapping)

    return result


def _validate_key(key: str) -> None:
    """
    Checks if the key is a valid permutation of the substitution cipher alphabet.

    Raises:
        ValueError: If the key is not a permutation of the fixed alphabet.
    """
    if sorted(key) != sorted(_ALPHABET):
        raise ValueError("Key must be a permutation of the alphabet.")


def _make_mapping(key: str, value: str) -> Dict[str, str]:
    """
    Creates a dictionary mapping each character in the key to the corresponding character in value.

    Args:
        key (str): Source string whose characters will be used as mapping keys.
        value (str): Target string whose characters will be used as mapping values.

    Returns:
        dict: A dictionary mapping each character in key to the character at the same
             position in value.
    """
    return dict(zip(key, value))


def _substitute_characters(text: str, mapping: Dict[str, str]) -> str:
    """
    Replaces characters in the input text according to the provided mapping.

    Characters not present in the mapping remain unchanged.

    Args:
        text (str): The string whose characters will be substituted.
        mapping (dict): A dictionary mapping characters to their replacements.

    Returns:
        str: The resulting string after character substitution.
    """
    return "".join(mapping.get(char, char) for char in text)
