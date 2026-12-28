# Citation

A. A. Griffith, "The phenomena of rupture and flow in solids", *Philosophical Transactions of the Royal Society of London A* 221, 163 (1921). doi:[10.1098/rsta.1921.0006](https://doi.org/10.1098/rsta.1921.0006).

We did not read this paper itself. The table was read in J. I. Katz, "Atomistics of tensile failure in fused silica: weakest link models revisited", arXiv:[cond-mat/0008388](https://arxiv.org/abs/cond-mat/0008388) (2000), Table 1. The book references are `griffith1921` and `katz2000`.

## What was measured

Griffith pulled short pieces of glass, one rod of about a millimetre and nineteen fibres, in the air of a room until they broke. For each he gave the diameter and the stress at which it broke.

## Files

| File | Column | What it holds |
| --- | --- | --- |
| `fibres.csv` | `diameter_mil` | the diameter in 0.001 inch, as printed |
| | `stress_psi` | the breaking stress in pounds for each square inch, as printed |

The table in `extract/` was typed. The one in `typed-again/` was not typed: `fetch.py FILE.txt` read it out of the text of the paper on 2026-12-28. Both hold the same twenty pairs.

## Uncertainty

- The table gives one number for each diameter. How many pieces stand behind it and how much they scatter is not said by Katz.
- **The smooth rise is a result of its time.** Katz says that we would expect a fibre to be without damage and strong, or damaged and weak, and not stronger step by step with the thickness. He adds that Griffith tested aged samples.
- The length of a crack that we compute from a strength uses a fracture toughness of 0.75 MPa m^(1/2), a value for window glass and not for Griffith's glass, and a shape factor of 1. It is an order of magnitude.
