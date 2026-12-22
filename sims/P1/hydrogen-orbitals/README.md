# hydrogen-orbitals

One electron round a nucleus: its levels, the radial graph of an orbital, and dots at places where the electron could be found (P1, Chapter 6). You can also change the charge of the nucleus, or put a well with a soft centre in its place. **The dots are drawn by a computer. They are not a photograph.**

## The method

The wave function of the electron is a function of the direction times u(r)/r, where r is the distance from the nucleus. The part u obeys an equation in r alone (atomic units; ℓ is the second quantum number and Z the charge):

    u'' = [ℓ(ℓ + 1)/r² + 2(V − E)] u,   V = −Z/r

1. *The grid.* Near the nucleus u changes fast, and far away slowly. So the points have equal steps in x = ln r. With u = √r y the equation becomes y'' = [(ℓ + 1/2)² + 2r²(V − E)] y.
2. *The steps.* The method of Numerov goes from two points of y to the next one. Its error in the energy falls by a factor of 16 when the grid has twice as many points.
3. *The energy.* For most energies the wave grows without end far away. Only at the levels does it die out. When the energy goes up past a level, y gets one node more. So the program counts the nodes and halves the range of the energy until the place is found.
4. *The wave.* It goes outward from the nucleus and inward from far away. The two parts meet where the electron would turn back in a world without quantum mechanics.
5. *The dots.* The distance of a dot comes from the chance to be closer than r, and its direction from the square of the angle part. With m = 0 the wave has the axis z. With m above 0 it has the factor cos mφ, and with m below 0 sin mφ, as in the usual pictures of p and d orbitals. So for ℓ = 1 the numbers 1, −1 and 0 give px, py and pz.

The nucleus moves too. The program uses the reduced mass of the electron and the proton, and this makes −13.598 eV out of the −13.606 eV of a nucleus that cannot move. All lengths become longer by one part in 1836, so the peak of 1s is at 52.95 pm and not at 52.92.

## The error

With 4000 points the energy is good to 1 part in 10⁶, up to n = 6. The distances are good to 1 part in 10⁵. The dots have the error of chance: of 1000 dots, a part p comes out with an error of √(p(1 − p)/1000), which is 1.5 percent for 32 percent.

## What is left out

- The spin of the electron and the theory of relativity. They split and move the levels of hydrogen by less than 0.001 eV.
- A second electron. With a charge of 2 this is the ion He⁺ and not the atom He.
- The soft well, −Z/√(r² + s²), is no real atom. It shows what a centre without a sharp point does: 2s and 2p are no longer equal.

## Run

```sh
cd sims
go run ./P1/hydrogen-orbitals -out P1/hydrogen-orbitals/out/1s
go run ./P1/hydrogen-orbitals -n 2 -out P1/hydrogen-orbitals/out/2s
go run ./P1/hydrogen-orbitals -n 2 -l 1 -out P1/hydrogen-orbitals/out/2p
go run ./P1/hydrogen-orbitals -n 3 -l 2 -out P1/hydrogen-orbitals/out/3d
go run ./P1/hydrogen-orbitals -charge 2 -mass 7294.29954171 -out P1/hydrogen-orbitals/out/helium
go run ./P1/hydrogen-orbitals -n 2 -soft 30 -out P1/hydrogen-orbitals/out/soft-2s
```

Flags: `-n` (1), `-l` (0) and `-m` (0) for the orbital, `-charge` (1), `-mass` (the mass of the nucleus in masses of the electron; that of the proton; 0 for a nucleus that cannot move), `-soft` (the size s of a soft centre, pm; 0), `-top` (the largest n in the table of levels; 4), `-points` (4000), `-dots` (1000), `-seed` (1926) and `-out` (the output folder).

Change the charge to 2: the level becomes four times as deep, and the peak comes to half the distance. Then take a soft centre of 30 pm: 1s rises from −13.6 to −9.3 eV, but 3d hardly moves. Why does the 3d electron not care about the centre?

## Output

- `levels.csv`: for each n and ℓ the energy, the number of nodes, the most common distance and the mean distance.
- `radial.csv`: u, the chance for each pm of distance (u²), and the chance to be closer than r, out to the sphere that holds all but 1 part in 10,000.
- `dots.csv`: the places of the dots and the sign of the wave there.
- `summary.json`: the parameters, the numbers of the chosen orbital, the part inside the Bohr radius and the spheres that hold 50 and 90 percent.

`out/` has the output of the commands above.

## Sources

The Bohr radius, the Hartree energy and the masses of the proton and the alpha particle in masses of the electron are the CODATA values of 2022 (https://physics.nist.gov/cuu/Constants/Table/allascii.txt, read in 2026).

## Tests

- 1s is at −13.598 eV within 0.001, its peak at 52.9 pm within 0.1, and 32.3 percent within 0.2 is inside the Bohr radius.
- For n up to 6, every ℓ and the charges 1, 2 and 26, the energy is −Z²/(2n²), the mean distance is (3n² − ℓ(ℓ + 1))/(2Z), and the number of nodes is n − ℓ − 1.
- The curves of 1s, 2s and 2p are those of the formulas to 5 decimals.
- Twice as many points make the error of the energy about 16 times smaller.
- A very soft and wide well has the levels of a spring in three dimensions.
- The dots fill ten shells with equal chances equally (chi²), and the mean squares of their directions are the known ones for s, p and d.
- `out/` is what the program writes now, and bad flags give an error.
