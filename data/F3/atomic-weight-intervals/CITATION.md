# Citation

Commission on Isotopic Abundances and Atomic Weights of IUPAC (CIAAW), *Standard Atomic Weights 2024*, <https://www.ciaaw.org/atomic-weights.htm>. The book reference is `ciaaw2026`.

## What the numbers are

The standard atomic weights that the commission gives as an interval, because the mixture of isotopes varies in nature. For each such element the file has the lower and the upper end.

## Files

| File | What it holds |
| --- | --- |
| `extract/intervals.csv` | The atomic number, the symbol, the name, and the two ends of the interval |

## Uncertainty

- An interval holds the atomic weights that are found in normal materials. It is not a mean with an uncertainty, and the commission does not say that all values inside it are equally likely.
- The numbers are a copy of those in `elements.yaml` of this book, which a program read from the page of the commission on 2026-12-22. `fetch.py` compares the two. The checksum of `elements.yaml` is that of the day of the copy, so it no longer agrees when other lines of that file change. No person has compared them with the page.
