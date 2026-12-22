# shells

What does an electron of an atom feel, and what does it cost to take it out? The program is for Chapter 8 of P1 (docs/plan/volumes/P1.md, 5.8). It computes the clouds of the electrons of one atom, from hydrogen to krypton, with no measured number except the constants of nature. The moving figure `way-out` runs the model in the page.

Each electron moves in the pull of the nucleus and in the push of the mean cloud of all the electrons. The program starts with a rough guess of the push, solves the equation of Schrödinger for each orbital, makes the push of the new clouds, and goes on until the push does not change. This is the picture of the chapter, "one steady average", taken seriously. The equations are those of Kohn and Sham:

    u'' = [l(l+1)/r² + 2(V(r) - e)] u,   V(r) = -Z/r + push of all the clouds + V_xc

The last part stands for the electrons that keep out of each other's way. It takes at each place the value of an even gas of electrons: the formula of Dirac for exchange, and the fit of Vosko, Wilk and Nusair (1980) for correlation. With `-spin=false` the gas has as many electrons of one spin as of the other at each place, so electrons with equal spins in open shells get no help from it.

The price of an electron is the difference of two energies, that of the ion and that of the atom, each with its own settled clouds. So the neighbours that sink deeper are in it.

What it leaves out: the clouds of an open shell are made round, the great speed of the inner electrons in heavy atoms does not count, and one electron pushes itself a little, which nature does not do. This last error makes hydrogen cost 13.03 eV and not 13.61. The ions lose the electrons with the largest n first.

## Run

```sh
cd sims
go run ./P1/shells
go run ./P1/shells -atom Mg -take 12
go run ./P1/shells -atom Na -charge 1
go run ./P1/shells -first 18
go run ./P1/shells -first 18 -spin=false
go run ./P1/shells -atom Cl -out /tmp/cl
```

Flags: `-atom` (the element, H to Kr), `-charge` (how many electrons are gone, for the table of the orbitals), `-take` (the prices of so many electrons, one after the other), `-first` (only the first price, for all elements up to this number of protons), `-spin` and `-out` (the output folder).

The table has, for each orbital, the radius of the ball that holds half of its cloud, and the charge that is left: the protons less all the other electrons that are nearer to the nucleus, as the mean over the cloud. This is not the Z_eff of Slater's rules or of the price. Each of the three has its own method, and the section says why they differ.

With `-out` the program writes `clouds.csv`, for each orbital the chance per pm and the charge that is left from 0 to 600 pm, or `first.csv`, the first prices.

The numerical error of an energy is about 0.00004 eV. The error of the model is much larger: the first prices from hydrogen to calcium are within 5 percent of the measured ones.

## Tests

- The total energy, its four parts and all levels of eighteen atoms and ions from He to Kr against the reference values of NIST (Atomic Reference Data for Electronic Structure Calculations, SRD 141), to 2 millionths of a hartree.
- One electron in the bare pull of 1, 11 and 36 protons: the levels -Z²/2n² and the mean distances.
- The number of electrons in the clouds, the charge that is left at the nucleus and far away, and the work against it for one and for two electrons.
- Half the step of the grid changes nothing that is printed.
- The first prices from H to Ca against the measured ones, to 5 percent. The step down from nitrogen to oxygen is there with spin and is gone without it. The one from beryllium to boron is there in both.
