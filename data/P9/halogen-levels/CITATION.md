# Citation

- The levels: J. E. Sansonetti and W. C. Martin, *Handbook of Basic Atomic Spectroscopic Data*, National Institute of Standards and Technology, the pages "Energy Levels of Neutral Fluorine", "Chlorine", "Bromine" and "Iodine", https://physics.nist.gov/PhysRefData/Handbook/, read on 2026-12-28. The book reference is `nistatomiclevels2026`.
- The lifetimes: C. Demangeat, M. Remond, T. Roisnel, C. Quinton and L. Favereau, *Chemistry - A European Journal* 2024, 30(67), e202401506, https://doi.org/10.1002/chem.202401506, read on 2026-12-28. The book reference is `demangeat2024`.

## What it holds

| File | What it holds |
| --- | --- |
| `extract/levels.csv` | for four halogen atoms the number of protons and the distance of the two lowest levels, in 1/cm |
| `extract/lifetimes.csv` | for three copies of one phthalimide, with hydrogen, fluorine or bromine at the edge, the lifetime of the late light in a frozen solution at 77 K |
| `typed-again/by-columns.csv` | the same numbers, typed by columns and in other units |

`fetch.py --check` compares the two typings and prints the table of the lab. Both typings are by one program, so this check is weaker than two separate readers. No person has compared them with the sources yet.

## Uncertainty

- The pages give no uncertainty for the levels. Two or three decimals are printed, far more than this chapter needs.
- The article gives "about 1.0 s" for hydrogen and for fluorine and 6.3 ms for bromine in its text. We have not opened its supporting information, where the curves are.
