# Citation

C. S. Hudson, "The catalysis by acids and bases of the mutarotation of glucose", *Journal of the American Chemical Society* 29 (1907), 1571 to 1576. doi:[10.1021/ja01965a004](https://doi.org/10.1021/ja01965a004). A scan is at Zenodo, [record 1428870](https://zenodo.org/records/1428870), read on 2026-12-23.

The book reference is `hudson1907` in `refs/hudson1907.yaml`.

## What was measured

Glucose from the crystal turns polarised light more than glucose that has been in water for some hours. The constant k says how fast a fresh solution comes near its end. It holds for both directions of the change together. Hudson measured it in water and in hydrochloric acid at 24.7 °C. The six solutions with a weak base are from an earlier paper of Osaka at 25 °C, which we did not read.

This is a data set to analyse, and not a recipe.

## Files

`extract/table-2.csv` is Table 2 of page 1574.

| Column | What it holds |
| --- | --- |
| `helper` | `H` for hydrogen ions, `OH` for hydroxide ions, `water` for pure water |
| `concentration_mol_per_L` | the concentration of this ion. For pure water it is that of the hydroxide ions |
| `k_log10_per_min` | the measured constant in 1/min, with logarithms to the base ten. Multiply by 2.3026 for natural logarithms |
| `k_computed_log10_per_min` | the value that the paper computed from its formula |
| `who` | who measured it |

The formula of the paper is k = 0.0096 + 0.258 [H⁺] + 9750 [OH⁻], with [H⁺][OH⁻] = 1.4 × 10⁻¹⁴. Today the product at 25 °C is 1.0 × 10⁻¹⁴, so with modern numbers the constant for hydroxide would come out differently.

## Typing

A program typed the table from the scan and compared it once more with the picture of the page. No person has done this. `fetch.py` computes the column `k_computed_log10_per_min` again. It agrees in 12 rows. For [OH⁻] = 4.4 × 10⁻⁶ the paper prints 0.0486, and its formula gives 0.0525. The printed value belongs to 4.0 × 10⁻⁶, so there is probably a misprint. We keep both numbers as they are printed.

## Uncertainty

The paper gives none in the table. The measured values differ from the formula by about 5 percent, the ones with base by more than the ones with acid.
