"""
Download the 10 Parallel Universal Dependencies (PUD) test treebanks used in
this project.  Each PUD treebank contains 1,000 parallel sentences.

Run from the repository root::

    python src/download_data.py

It will populate ``data/UD/<Language>.conllu``.
"""
from __future__ import annotations

import os
import sys
import urllib.request
from pathlib import Path

# (Language, ISO code, GitHub raw URL of the test .conllu)
LANGS: dict[str, str] = {
    "English":  "https://raw.githubusercontent.com/UniversalDependencies/UD_English-PUD/master/en_pud-ud-test.conllu",
    "Hindi":    "https://raw.githubusercontent.com/UniversalDependencies/UD_Hindi-PUD/master/hi_pud-ud-test.conllu",
    "German":   "https://raw.githubusercontent.com/UniversalDependencies/UD_German-PUD/master/de_pud-ud-test.conllu",
    "French":   "https://raw.githubusercontent.com/UniversalDependencies/UD_French-PUD/master/fr_pud-ud-test.conllu",
    "Russian":  "https://raw.githubusercontent.com/UniversalDependencies/UD_Russian-PUD/master/ru_pud-ud-test.conllu",
    "Spanish":  "https://raw.githubusercontent.com/UniversalDependencies/UD_Spanish-PUD/master/es_pud-ud-test.conllu",
    "Chinese":  "https://raw.githubusercontent.com/UniversalDependencies/UD_Chinese-PUD/master/zh_pud-ud-test.conllu",
    "Japanese": "https://raw.githubusercontent.com/UniversalDependencies/UD_Japanese-PUD/master/ja_pud-ud-test.conllu",
    "Arabic":   "https://raw.githubusercontent.com/UniversalDependencies/UD_Arabic-PUD/master/ar_pud-ud-test.conllu",
    "Turkish":  "https://raw.githubusercontent.com/UniversalDependencies/UD_Turkish-PUD/master/tr_pud-ud-test.conllu",
}


def main(target_dir: str = "data/UD") -> None:
    out = Path(target_dir)
    out.mkdir(parents=True, exist_ok=True)

    for lang, url in LANGS.items():
        dst = out / f"{lang}.conllu"
        if dst.exists() and dst.stat().st_size > 0:
            print(f"  [skip]   {lang}  (already exists, "
                  f"{dst.stat().st_size:,} bytes)")
            continue
        print(f"  [fetch]  {lang}  ← {url}")
        try:
            urllib.request.urlretrieve(url, dst)
            print(f"           ✓ {dst.stat().st_size:,} bytes")
        except Exception as e:
            print(f"           ✗ FAILED: {e}", file=sys.stderr)


if __name__ == "__main__":
    main()
