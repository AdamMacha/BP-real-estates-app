(Před odevzdáním přesunout do MH_decipher jako dokumentaci)

# Substituční šifra s Metropolis-Hastings algoritmem - Semestrální práce - Tým 6

Implementace klasické substituční šifry a automatická kryptoanalýza pomocí algoritmu Metropolis-Hastings v Pythonu

## Struktura
- MH_decipher/ - Python knihovna s funkcemi + dokumentace
- jupyter_apl/ - Jupyter notebook s demonstrací a vizualizací projektu
- export/ - výstup dešifrovaných textů a klíčů
- report/ - závěrečný report

## Obsah knihovny

### encryption.py
- substitute_encrypt(plaintext, key, alphabet)
    - Zašifruje text podle zadaného klíče
- substitute_decrypt(plaintext,key, alphabet)
    - Dešifruje text podle zadaného klíče

### bigrams.py
- get_bigrams(text)
    - Vrací seznam bigramů z textu
- transition_matrix(bigrams)
    - Vytvoří přechodovou (bigramovou) matici

### plausibility.py
- plausibility(text, TM_ref)
    - Vypočítá věrohodnost/vhodnost klíče

### mh.py
- prolom_substitute(text, TM_ref, iter, start_key)
    - Spustí M-H algoritmus a vrací nejlepší nalezený klíč a dešifrovaný text