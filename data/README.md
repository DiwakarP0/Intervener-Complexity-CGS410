# Data Directory

This directory holds the **input** treebanks for the project.

## How to populate

The treebanks are **not** committed to this repository (they are large and have their own licenses). To download them, run from the repository root:

```bash
python src/download_data.py
```

This will create `data/UD/<Language>.conllu` for each of the ten languages listed below.

## Treebanks used

All ten files are **Parallel Universal Dependencies (PUD)** test treebanks. PUD treebanks contain the same 1,000 parallel sentences in each language, allowing fair cross-linguistic comparison.

| Language | ISO | Family | Source repository |
|---|---|---|---|
| English  | en | Germanic     | [`UD_English-PUD`](https://github.com/UniversalDependencies/UD_English-PUD) |
| German   | de | Germanic     | [`UD_German-PUD`](https://github.com/UniversalDependencies/UD_German-PUD) |
| French   | fr | Romance      | [`UD_French-PUD`](https://github.com/UniversalDependencies/UD_French-PUD) |
| Spanish  | es | Romance      | [`UD_Spanish-PUD`](https://github.com/UniversalDependencies/UD_Spanish-PUD) |
| Russian  | ru | Slavic       | [`UD_Russian-PUD`](https://github.com/UniversalDependencies/UD_Russian-PUD) |
| Hindi    | hi | Indo-Aryan   | [`UD_Hindi-PUD`](https://github.com/UniversalDependencies/UD_Hindi-PUD) |
| Arabic   | ar | Semitic      | [`UD_Arabic-PUD`](https://github.com/UniversalDependencies/UD_Arabic-PUD) |
| Turkish  | tr | Turkic       | [`UD_Turkish-PUD`](https://github.com/UniversalDependencies/UD_Turkish-PUD) |
| Chinese  | zh | Sino-Tibetan | [`UD_Chinese-PUD`](https://github.com/UniversalDependencies/UD_Chinese-PUD) |
| Japanese | ja | Japonic      | [`UD_Japanese-PUD`](https://github.com/UniversalDependencies/UD_Japanese-PUD) |

## File format (CoNLL-U)

Each `.conllu` file is plain UTF-8 text with one token per line and blank lines separating sentences. Columns:

```
ID  FORM  LEMMA  UPOS  XPOS  FEATS  HEAD  DEPREL  DEPS  MISC
```

For details, see [universaldependencies.org/format.html](https://universaldependencies.org/format.html).

## License

The treebanks retain their original licenses (CC BY-SA 3.0 / CC BY-NC-SA 4.0, depending on the language). See each treebank's `README.md` on its respective GitHub page.
