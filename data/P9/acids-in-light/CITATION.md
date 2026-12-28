# Citation

Four papers, all read at Europe PMC on 2026-12-28. The book references stand in brackets.

- J. J. M. Hurley, Q. J. Meisner, C. Huang and L. Zhu, "Hydroxyaromatic Fluorophores", *ACS Omega* 2021, 6, 3447 to 3462, https://doi.org/10.1021/acsomega.0c04611 (`hurley2021`): the four dyes.
- M. Sittig, J. C. Tom, J. K. Elter, F. H. Schacher and B. Dietzek, "Quinoline Photobasicity", *Chemistry - A European Journal* 2021, 27, 1072 to 1079, https://doi.org/10.1002/chem.202003815 (`sittig2021`): the quinoline.
- N. Sülzner, G. Jung and P. Nuernberger, "A dual experimental-theoretical perspective on ESPT photoacids and their challenges ahead", *Chemical Science* 2025, 16, 1560 to 1596, https://doi.org/10.1039/d4sc07148d (`sulzner2025`): the photoacid B in five liquids.
- C. Kaiser, T. Halbritter, A. Heckel and J. Wachtveitl, "Proton-Transfer Dynamics of Photoacidic Merocyanines in Aqueous Solution", *Chemistry - A European Journal* 2021, 27, 9160 to 9173, https://doi.org/10.1002/chem.202100168 (`kaiser2021`): HMCH.

## What it is

Wavelengths of strongest absorption and strongest glow for an acid and its base, with the acid constants that the authors give for the dark and for the excited molecule. And the rate constants with which an excited acid loses its proton.

## Files

| File | What it holds |
| --- | --- |
| `extract/four-dyes.csv` | the four wavelengths and the two constants of each dye |
| `extract/photobase.csv` | the four energies of the quinoline and its acid form |
| `extract/time-for-a-proton.csv` | six rate constants |

`fetch.py` holds the same numbers a second time in another form, compares them, and goes round the cycle. Both typings are by one program, so this check is weaker than two separate readers. No person has compared them with the papers yet.

## Uncertainty

- The glow of the acid was measured in methanol for 7-hydroxycoumarin and in ethanol for pyranine, because in water the acid hardly shines. The acid constants belong to water.
- Fluorescein has a second band of the acid at 472 nm. The file has the lower wavelength of the two.
- The mean of the two maxima is an estimate of the energy between the lowest rungs. For 2-naphthol the absorption by itself gives 5.7 and the glow by itself 0.6, and the mean gives 3.1.
- Another review gives 9.6 and 3.3 for 2-naphthol.
