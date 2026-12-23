# Citation

Gibbs energies of formation: *Selected Values of Chemical Thermodynamic Properties*, National Bureau of Standards Technical Note 270, Washington, D.C.:

- Part 3, D. D. Wagman, W. H. Evans, V. B. Parker, I. Halow, S. M. Bailey and R. H. Schumm, January 1968. doi:[10.6028/NBS.TN.270-3](https://doi.org/10.6028/NBS.TN.270-3)
- Part 4, the same authors, May 1969. doi:[10.6028/NBS.TN.270-4](https://doi.org/10.6028/NBS.TN.270-4)
- Part 8, D. D. Wagman, W. H. Evans, V. B. Parker, R. H. Schumm and R. L. Nuttall, May 1981, for the list of revised values on pages 109 to 113. doi:[10.6028/NBS.TN.270-8](https://doi.org/10.6028/NBS.TN.270-8)

The book references are `wagman1968` and `wagman1982` in `refs/`.

## What it is

The numbers behind Chapter 3 of volume I1. From them `fetch.py` computes 14 Latimer lines and 19 Frost maps of twelve elements at 25 °C, at pH 0 ("acid") and at pH 14 ("base").

## Files

| File | What it holds |
| --- | --- |
| `extract/gibbs.csv` | For 65 species: the element, the oxidation number, the atoms, the part and the printed page, the first value, the page of the revision if there is one, and the value that is used, in kcal/mol as printed |

The column `where` says if a species belongs to the map in acid, to the one in base, to both, or to neither (`water`).

## How a height is made

The species is made from the element, water, hydrogen ions and electrons, for one atom of the element. The Gibbs energy of this step, divided by the Faraday constant, is the height in volts. In base the water and the hydroxide ion do the work of the hydrogen ion. A potential between two species is the difference of their heights, divided by the difference of their oxidation numbers.

## The list of revised values

Part 3 of 1968 and the edition of 1982 differ by several kJ/mol for the ions of chlorate, bromate and nitrite and for nitrous acid. The reason is in part 8: its last pages have a list of values that were changed after the first parts were printed. There the perbromate and the periodate ion have their values too. This folder uses the list.

## The edition of 1982

The chapter cites single values from the later edition: D. D. Wagman and others, *The NBS Tables of Chemical Thermodynamic Properties*, Journal of Physical and Chemical Reference Data, volume 11, supplement 2. Its tables have a copyright notice, so no table of it is here. `fetch.py --check` compares its values with the ones of the Technical Note. They agree within 0.45 kJ/mol. Only the nitrate ion differs by more, by 2.6 kJ/mol, and this moves the first potential of the line of nitrogen from 0.914 to 0.928 V. The other potentials agree within 0.002 V.

## Uncertainty

- The source says that in general the uncertainty of a value is between 2 and 20 units of its last figure. For the hypochlorite ion, -8.8 kcal/mol, that is between 0.8 and 8 kJ/mol, or between 0.01 and 0.09 V in a potential of one electron.
- The values hold for the standard state: one mole per kilogram of water for a dissolved species, as if it met only water. In a real solution the ions feel each other, and a measured potential can differ by some hundredths of a volt.
- The Technical Note counts a gas at 1 atm, the edition of 1982 at 1 bar. For one mole of gas this changes a Gibbs energy by 0.03 kJ/mol.

## Who has read the numbers

- One reader read every number on the image of its page in the three parts, and the values of 1982 on the images of that edition.
- The reader was a program. No person has compared the table with the pages yet.
