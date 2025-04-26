"""Test module for the substitution cipher encryption and decryption."""

import pytest
from .encryption import substitute_encrypt, substitute_decrypt


class TestEncryption:
    """Test the encryption functionality."""

    def test_substitute_encrypt(self):
        """
        Tests that the substitution cipher encrypts the plaintext correctly using a valid key.
        """
        plaintext = "BYL_POZDNI_VECER_PRVNI_MAJ_VECERNI_MAJ_BYL_LASKY_CAS"
        key = "DEFGHIJKLMNOPQRSTUVWXYZ_ABC"

        result = substitute_encrypt(plaintext, key)

        assert result == "EAOCSRBGQLCYHFHUCSUYQLCPDMCYHFHUQLCPDMCEAOCODVNACFDV"

    def test_substitute_encrypt_invalid_key(self):
        """
        Tests that substitute_encrypt raises a ValueError when provided with an invalid key.

        The test verifies that attempting to encrypt with a key that is not a permutation
        of the alphabet results in a ValueError with the expected error message.
        """
        with pytest.raises(
            ValueError, match="Key must be a permutation of the alphabet."
        ):
            plaintext = "HELLO_WORLD"
            key = "INVALID_KEY"

            substitute_encrypt(plaintext, key)

    def test_substitute_encrypt_invalid_characters(self):
        """Test the substitution cipher encryption with invalid characters."""
        plaintext = "HELLO@WORLD"
        key = "DEFGHIJKLMNOPQRSTUVWXYZ_ABC"

        assert substitute_encrypt(plaintext, key) == "KHOOR@ZRUOG"

    def test_substitute_encrypt_empty_string(self):
        """
        Tests that encrypting an empty string with the substitution cipher returns an empty string.
        """
        plaintext = ""
        key = "DEFGHIJKLMNOPQRSTUVWXYZ_ABC"

        assert substitute_encrypt(plaintext, key) == ""


class TestDecryption:
    """Test the decryption functionality."""

    def test_substitute_decrypt(self):
        """
        Tests that the substitution cipher decryption correctly restores the original plaintext
        from a given ciphertext and key.
        """
        ciphertext = "EAOCSRBGQLCYHFHUCSUYQLCPDMCYHFHUQLCPDMCEAOCODVNACFDV"
        key = "DEFGHIJKLMNOPQRSTUVWXYZ_ABC"

        result = substitute_decrypt(ciphertext, key)

        assert result == "BYL_POZDNI_VECER_PRVNI_MAJ_VECERNI_MAJ_BYL_LASKY_CAS"

    def test_substitute_decrypt_invalid_key(self):
        """
        Tests that decryption with an invalid substitution key raises a ValueError.
        """
        with pytest.raises(
            ValueError, match="Key must be a permutation of the alphabet."
        ):
            ciphertext = "EAOCSRBGQLCYHFHUCSUYQLCPDMCYHFHUQLCPDMCEAOCODVNACFDV"
            key = "INVALID_KEY"

            substitute_decrypt(ciphertext, key)

    def test_substitute_decrypt_invalid_characters(self):
        """
        Tests that decryption leaves characters not in the cipher alphabet unchanged.
        """
        ciphertext = "KHOOR@ZRUOG"
        key = "DEFGHIJKLMNOPQRSTUVWXYZ_ABC"

        assert substitute_decrypt(ciphertext, key) == "HELLO@WORLD"

    def test_substitute_decrypt_empty_string(self):
        """
        Tests that decrypting an empty string with the substitution cipher returns an empty string.
        """
        ciphertext = ""
        key = "DEFGHIJKLMNOPQRSTUVWXYZ_ABC"

        assert substitute_decrypt(ciphertext, key) == ""
