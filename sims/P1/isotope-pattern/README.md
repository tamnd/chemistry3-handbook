# isotope-pattern

The mass spectrum of a whole molecule, from its formula and the isotopes of its elements (P1, Chapter 4, Section 4.5). It is computed, not measured.

Each atom of a molecule is one isotope of its element, taken at random, and the atoms do not know of each other. So the chances multiply and the masses add. The program starts with a molecule of no atoms and adds the elements one after the other. When it joins two parts, each peak of the first meets each peak of the second. This is a convolution. It is exact, and no chance is thrown.

The table in `model/isotopes.go` has 23 elements: H, Li, B, C, N, O, F, Na, Mg, Al, Si, P, S, Cl, K, Ca, Fe, Cu, Zn, Br, Ag, Sn and I. The shares are from the CIAAW table "Isotopic Compositions of the Elements 2024", and the masses are those of the Atomic Mass Data Center from 2026, as the CIAAW lists them.

## The error

- The arithmetic is good to 1e-12, also for molecules of thousands of atoms.
- The shares of the isotopes are not the same in each sample. Where the CIAAW gives an interval, the program takes the middle. For chlorine that is 75.8 percent of Cl-35. A share that is 0.1 percent off moves the peaks of Cl2 by about 0.15 percent.

## What is left out

- Molecules with the same mass number go to one peak, at their mean mass. A very good instrument can see that such a peak has parts.
- Only whole molecules are there. A real instrument also breaks some of them, and the pieces give peaks of their own.
- The mass is that of the neutral molecule. An ion with charge +1 is lighter by one electron, 0.00055 u.

## Run

```sh
cd sims
go run ./P1/isotope-pattern -formula Cl2 -out P1/isotope-pattern/out/cl2
go run ./P1/isotope-pattern -formula Br2 -out P1/isotope-pattern/out/br2
go run ./P1/isotope-pattern -formula BrCl -out P1/isotope-pattern/out/brcl
go run ./P1/isotope-pattern -formula CHCl3 -out P1/isotope-pattern/out/chcl3
go run ./P1/isotope-pattern -formula Cl2 -mix Cl=50,50 -out /tmp/half
```

Flags: `-formula` (such as `C6H12O6` or `Ca(OH)2`; Cl2), `-mix` (other shares for one element, in percent, in the order of the mass), `-least` (leave out peaks with less than this many percent of all molecules; 0.01) and `-out` (the output folder).

Change the formula to Br2, and three peaks stand as 1 : 2 : 1, because the two isotopes of bromine are nearly equally common. Then change the mix of an element, and find the one that gives Cl2 the same shape.

## Output

- `pattern.csv`: the mass number, the mean mass in u, the percent of all molecules and the percent of the highest peak.
- `summary.json`: the formula, the number of peaks with and without the small ones, the percent in the small ones, the highest peak and the mean mass.

`out/` has the output of the first four commands above.

## Tests

- Cl2 has 57.5, 36.7 and 5.9 percent at 70, 72 and 74.
- The mean mass of each of the 23 elements is the standard atomic weight within its uncertainty. The weights were not used to make the table.
- The shares add up to 1, and the mean mass is the sum over the atoms, to 1e-12, also for a molecule of 777 atoms and for C1000H1000.
- For five molecules the pattern is that of a list of every choice of isotopes, one by one.
- Formulas with brackets are read, and 12 wrong ones give an error.
- Equal parts of both isotopes give Cl2 25, 50 and 25 percent.
- `out/` is what the program writes now, and bad flags give an error.
