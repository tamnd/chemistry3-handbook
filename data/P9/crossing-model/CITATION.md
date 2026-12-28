# Citation

This is a **model** of Chemistry 3.0, made for P9 Chapter 9. Nobody measured these numbers. The source is the program `fetch.py` in this folder of https://github.com/tamnd/chemistry3-handbook, and `SHA256SUMS` has its checksum.

- `extract/hinge.csv` has the four **chosen** heights of two curves of energy over the angle of a double bond. The lower curve is $E_0/2\,(1+\cos\theta) + B\sin^2\theta$, and the upper one goes with $\cos^2\theta$.
- `extract/crossing.csv` has the chance to keep the character in one pass, for chosen couplings and speeds, **computed** with the formula of Landau and Zener (`wikipedialandauzenerformula2026`). The program also follows the electrons step by step for one row and finds the same chance.

## Uncertainty

The computed columns are as good as the formula. The chosen numbers are near the size of real ones and belong to no molecule.
