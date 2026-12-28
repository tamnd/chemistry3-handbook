# Citation

K. Mishra, Z. Wu, C. Erker, K. Müllen and T. Basché, "Suppressing non-radiative relaxation in a NIR single photon emitter: the impact of deuteration and temperature", *Chemical Science* 2025, 16, 90 to 97, https://doi.org/10.1039/d4sc05517a. The book reference is `mishra2024`. The open text was read at Europe PMC (PMC11600331) on 2026-12-28.

## What it is

Dibenzoterrylene is a flat molecule of carbon and hydrogen that glows in the near infrared. The authors measured its yield and its lifetime in three liquids, with ordinary hydrogen and with 18 to 20 of the twenty hydrogen atoms replaced by deuterium. The two rate constants follow from these.

## Files

| File | What it holds |
| --- | --- |
| `extract/dbt.csv` | six rows of Table 1: `H` is the ordinary molecule, `D` the one with deuterium |

We left out the rows for a molecule with twelve deuterium atoms and the rows for a plastic film. `fetch.py` holds the same numbers a second time, typed by columns as whole numbers, and compares the two. Both typings are by one program, so this check is weaker than two separate readers. No person has compared them with the paper yet.

## Uncertainty

- The errors of the wavelength and of the lifetime are in the file. The paper gives an error of the yield only in toluene: 0.16 ± 0.03 and 0.25 ± 0.05.
- The gap in the book is computed from the wavelength of the strongest glow. This is the usual way, and it is a little less than the distance between the lowest rungs.
