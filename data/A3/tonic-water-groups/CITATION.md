# Citation

A. Harcher, C. Ricard, D. Connolly and others, "Fluorescence Analysis of Quinine in Commercial Tonic Waters", *Methods and Protocols* 8 (1), 5, 2025, Table 1, <https://doi.org/10.3390/mps8010005>. Read on 2026-12-24.

The reference of the book is `harcher2025` in `refs/`.

## What the numbers are

Five groups of students measured the glow of quinine in two bought drinks. The light that went in had 350 nm, and the glow was read at 450 nm. Each drink was diluted 1 to 25. The paper calls the drinks Sample 1 and Sample 2. This folder calls them A and B.

## Uncertainty

The number behind ± in the paper is the scatter of repeated readings of one glow (column `glow_error`). The paper gives no uncertainty for the amount in the drink. The column `drink_mg_per_l` is not always 25 times the rounded column `diluted_mg_per_l`, because the paper has rounded only at the end.

## Files

| File | What it holds |
| --- | --- |
| `extract/groups.csv` | Ten rows: group, drink, glow, its scatter, mg/L in the diluted sample and mg/L in the drink |
| `typed-again/groups.csv` | The same rows, taken a second time by a program from the text file of the article. No person has compared them with the paper |
