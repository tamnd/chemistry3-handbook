# Citation

- Heats, Gibbs energies and entropies of formation: *Selected Values of Chemical Thermodynamic Properties*, National Bureau of Standards Technical Note 270, Washington, D.C. Part 3, D. D. Wagman, W. H. Evans, V. B. Parker, I. Halow, S. M. Bailey and R. H. Schumm, January 1968, doi:[10.6028/NBS.TN.270-3](https://doi.org/10.6028/NBS.TN.270-3). Part 8, D. D. Wagman, W. H. Evans, V. B. Parker, R. H. Schumm and R. L. Nuttall, May 1981, doi:[10.6028/NBS.TN.270-8](https://doi.org/10.6028/NBS.TN.270-8).
- Conductance of sodium in liquid ammonia: C. A. Kraus, *The Properties of Electrically Conducting Systems*, The Chemical Catalog Company, New York, 1922, Tables CL (page 376) and CLI (page 378). <https://archive.org/details/cu31924004548362>
- Lines of the metals: J. E. Sansonetti, W. C. Martin, *Handbook of Basic Atomic Spectroscopic Data*, National Institute of Standards and Technology, tables of strong lines of neutral lithium, sodium, potassium, rubidium and caesium. <https://physics.nist.gov/PhysRefData/Handbook/periodictable.htm>
- Ring and ion: C. M. Choi, J. Heo and N. J. Kim, "Binding selectivity of dibenzo-18-crown-6 for alkali metal cations in aqueous solution: A density functional theory study using a continuum solvation model", *Chemistry Central Journal* 2012, 6, 84, Table 2. doi:[10.1186/1752-153X-6-84](https://doi.org/10.1186/1752-153X-6-84). The measured column of that table comes from its reference 1.
- Ionization energies: the data set `salt-ladders` beside this one.

The book references are `wagman1968`, `wagman1982`, `kraus1922`, `sansonetti2005` and `choi2012` in `refs/`.

## What it is

The numbers behind Chapter 5 of volume I1, for lithium, sodium, potassium, rubidium and caesium.

## Files

| File | What it holds |
| --- | --- |
| `extract/thermo.csv` | 33 species: enthalpy and Gibbs energy of formation in kcal/mol and entropy in cal/(mol K), with the part and the printed page |
| `extract/ammonia.csv` | Conductance of sodium in liquid ammonia near -33.5 °C. `CL`: equivalent conductance for a volume of so many litres for one mole of sodium. `CLI`: specific conductance up to the saturated solution |
| `extract/lines.csv` | The strong lines of the neutral atoms between 580 and 900 nm that the chapter uses, in nm |
| `extract/ring.csv` | Energy of the ring dibenzo-18-crown-6 with each ion, measured in water and computed for the gas, in kcal/mol, with the sign turned: a larger number is a stronger hold |

## How the three steps are made

1. The metal becomes a gas of atoms. This is the enthalpy of formation of the atom in the gas.
2. The atom gives its electron. This is the ionization energy and 5/2 RT, 6.2 kJ/mol, because the free electron is counted as a gas at 25 °C.
3. The ion goes into water and the electron makes hydrogen from a hydrogen ion in water. This is the rest up to the enthalpy of formation of the ion in water. The part of the hydrogen is the same for all five metals.

## Uncertainty

- The source says that in general the uncertainty of a value is between 2 and 20 units of its last figure. The heat of rubidium oxide is printed as -81. kcal/mol, so the numbers for that oxide can be wrong by several kJ/mol or more.
- The Technical Note has no superoxide of lithium and no peroxide of caesium, so these steps are missing here.
- The potentials in `fetch.py` are the ones of the later edition of 1982, which the other chapters use. The one of caesium differs from the Technical Note by 1 mV.
- The constants of the ring in the chapter are computed from energies with two decimals in kcal/mol. One unit of the last figure is 0.007 in the decimal logarithm.

## Who has read the numbers

- One reader read every number of `thermo.csv` and `ammonia.csv` on the image of its page, and `lines.csv` and `ring.csv` on the web page or in the paper.
- The reader was a program. No person has compared the tables with the pages yet.
