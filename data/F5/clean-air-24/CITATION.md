# Citation

1. S. M. Saunders, M. E. Jenkin, R. G. Derwent and M. J. Pilling, "Protocol for the development of the Master Chemical Mechanism, MCM v3 (Part A): tropospheric degradation of non-aromatic volatile organic compounds", *Atmospheric Chemistry and Physics* **3**, 161-180 (2003). doi:[10.5194/acp-3-161-2003](https://doi.org/10.5194/acp-3-161-2003). Book reference `saunders2003`.
2. R. Atkinson, D. L. Baulch, R. A. Cox, J. N. Crowley, R. F. Hampson, R. G. Hynes, M. E. Jenkin, M. J. Rossi and J. Troe, "Evaluated kinetic and photochemical data for atmospheric chemistry: Volume I - gas phase reactions of Ox, HOx, NOx and SOx species", *Atmospheric Chemistry and Physics* **4**, 1461-1738 (2004). doi:[10.5194/acp-4-1461-2004](https://doi.org/10.5194/acp-4-1461-2004). Book reference `atkinson2004`.
3. The same authors, "Evaluated kinetic and photochemical data for atmospheric chemistry: Volume II - gas phase reactions of organic species", *Atmospheric Chemistry and Physics* **6**, 3625-4055 (2006). doi:[10.5194/acp-6-3625-2006](https://doi.org/10.5194/acp-6-3625-2006). Book reference `atkinson2006`.

## What it is

A list of 24 steps for a computation on what sunlight does to the traces in clean air. We chose the steps for F5, Chapter 8. The list is made for learning. It is not the mechanism of the first paper, which has thousands of steps.

The rate constants are recommended values. Two groups of authors compared all published measurements of each reaction and chose one number. The five steps with light come from the first paper, which computed them for a clear sky, 0.5 km above the ground, on 1 July at 45 degrees north, and gave a formula with three numbers for each.

## What we left out

- Every trace with sulfur or chlorine, all larger molecules with carbon, and nitrate at night.
- The loss of ozone with HO and with light to an ordinary oxygen atom, and the loss of HO with HO2 and with H2O2.
- Oxygen as the third partner of H + O2 and of the two reactions with a fall-off.
- Rain, wind, the ground and all that comes from it.

So nobody should use this list for the real air.

## Units and symbols

- Concentrations are in particles per cubic centimetre, and time is in seconds. A step with two partners has its constant in cm³ per particle and second, and one with three partners in cm⁶ per particle squared and second.
- All constants stand for 298 K and 1 bar, which is 2.43 × 10¹⁹ particles in a cubic centimetre.
- `sun l m n` stands for l xᵐ exp(-n/x) per second. Here x is the cosine of the angle between the sun and the point overhead.
- O* is O(1D), an oxygen atom with extra energy. O is the ordinary one, O(3P).

## Files

| File | What it holds |
| --- | --- |
| `extract/steps.txt` | The list, in the form that the program of the chapter reads |
| `extract/sources.csv` | For each step the paper, the row of its table, the page, the numbers there and the number that we use |

Four constants are not in the tables as they stand, because they depend on the pressure: HO + CO, HO2 + HO2, CH3 + O2 and HO + NO2. `fetch.py` computes them from the numbers of the tables. For the last two it takes the formula of the second paper, pages 1468 and 1469.

## Uncertainty

- `dlog10k` is the uncertainty of the logarithm (base 10) of the constant at 298 K, as the tables give it. The second paper calls it an expanded uncertainty for about 95 percent confidence (page 1471). A value of 0.1 means a factor of 1.26 up or down. For the two reactions with a fall-off we wrote the larger one of the two that the tables give.
- The largest one is 0.3, a factor of two.
- The first paper gives no uncertainty for the five steps with light in its table.
- We rounded each computed constant to two digits.
