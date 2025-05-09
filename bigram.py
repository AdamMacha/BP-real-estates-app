"""
BIGRAMOVÁ MATICE ZNAKŮ PRO ČESKÝ TEXT (KRKATIT – Karel Čapek)
-------------------------------------------------------------
• Stahuje surový wikitext knihy
• Čistí wiki značky & nežádoucí znaky
• Počítá bigramové pravděpodobnosti
• Ukládá do CSV (utf‑8) a vrací DataFrame
"""

import re
import unicodedata
from collections import Counter, defaultdict

import pandas as pd
import requests


def download_wikisource_raw(title: str) -> str:
    """
    Stáhne surový wikitext z cs.wikisource.org
    Param: `title` – název stránky (bez prefixu 'title=')
    """
    url = (
        "https://cs.wikisource.org/w/index.php"
        f"?title={title}"
        "&action=raw&ctype=text/plain"
    )
    r = requests.get(url, timeout=30)
    r.raise_for_status()
    return r.text


def strip_wiki_markup(wikitext: str) -> str:
    """
    Odstraní hrubé wiki značky, šablony a HTML entity.
    Nejde o dokonalý parser, ale na velký korpus bohatě stačí.
    """
    # šablony {{...}}
    text = re.sub(r"\{\{[^{}]*\}\}", " ", wikitext)
    # odkazy [[...]]
    text = re.sub(r"\[\[[^][]*\|?", " ", text)
    text = text.replace("]]", " ")
    # HTML entity &nbsp; apod.
    text = re.sub(r"&[^;\s]+;", " ", text)
    # tagy <ref>...</ref> a jiné HTML
    text = re.sub(r"<[^>]+>", " ", text)
    # nadpisy == ==
    text = re.sub(r"^=+.*=+$", " ", text, flags=re.MULTILINE)
    # vícenásobné mezery, řádky → mezera
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def normalize(text: str) -> str:
    """
    • všechna písmena na lowercase
    • ponechává diakritiku (NFC)
    """
    text = text.lower()
    text = unicodedata.normalize("NFC", text)
    # dovolíme písmena s diakritikou, číslice, interpunkci a mezery
    allowed = re.compile(r"[0-9a-zá-žéýíóůúčďěňřšťž ,.;:!?\"()\-%–—]")
    cleaned = "".join(ch if allowed.match(ch) else " " for ch in text)
    # sjednotíme vícenásobné mezery
    return re.sub(r"\s+", " ", cleaned).strip()


def bigram_matrix(text: str) -> pd.DataFrame:
    """
    Vrátí DataFrame, kde řádek = první znak bigramu,
    sloupec = druhý znak, hodnota = pravděpodobnost P(c2 | c1)
    """
    # počet výskytů všech bigramů
    counts = Counter(zip(text, text[1:]))
    # všechny znaky, které se vůbec objevily
    alphabet = sorted(set(text))
    # předpřipravíme strukturu řádek → celkový součet
    row_totals: defaultdict[str, int] = defaultdict(int)
    for (c1, c2), n in counts.items():
        row_totals[c1] += n

    # vytvoříme DataFrame (rychlejší než dvakrát procházet slovník)
    df = pd.DataFrame(0.0, index=alphabet, columns=alphabet, dtype=float)
    for (c1, c2), n in counts.items():
        df.at[c1, c2] = n / row_totals[c1]  # P(c2 | c1)

    return df


def main():
    """
    Hlavní funkce pro stažení, zpracování a uložení bigramové matice."""
    raw = download_wikisource_raw("Krakatit")
    cleaned = normalize(strip_wiki_markup(raw))
    matrix = bigram_matrix(cleaned)

    # Výsledek uložíme i zobrazíme krátký úryvek
    matrix.to_csv("krakatit_bigram_matrix.csv", encoding="utf-8")
    print("Velikost matice:", matrix.shape)
    print(matrix.iloc[:10, :10])  # horní levý blok 10×10


if __name__ == "__main__":
    main()
