# ph-solver

The pH of a mix of weak acids, weak bases and strong ions in water, and the concentration of every species, for the chapter "Give a Proton, Take a Proton" of P2 (docs/plan/volumes/P2.md, Chapter 8). Chapters 9, 10 and 13 use it too.

There is one unknown, the pH. An acid that can give n protons has n + 1 forms, and the pH and its pKa values fix the part of each form. Then every ion in the solution has a concentration, and the charges must add up to zero:

    S + [H3O+] - [OH-] + sum over all forms of z [form] = 0

S is the charge of the ions that take no part, such as Na+ (plus) and Cl- (minus). The left side falls when the pH goes up, so it is zero at one pH only. The program halves a range of the pH until no number is left between its ends.

With `-activity` the pH is -log10 of the activity of H3O+, and each equilibrium uses activity coefficients of the form of Debye and Hückel with one size for all ions,

    log10(gamma) = -A z^2 sqrt(I)/(1 + sqrt(I)).

The constant A is 0.512 at 25 °C. The program computes it from the dielectric constant of water, 78.30 (Malmberg and Maryott, J. Res. Natl. Bur. Stand. 56, 1, 1956, doi:10.6028/jres.056.001). The model is good to a few hundredths up to an ionic strength of about 0.1 mol/L.

What the model leaves out: gases that leave the glass, solids that form, a change of the pKa with temperature, and the difference between mol/L and mol/kg.

## Run

```sh
cd sims
go run ./P2/ph-solver -acid ethanoic:0.10:0:4.76
go run ./P2/ph-solver -acid ammonia:0.10:1:9.25
go run ./P2/ph-solver -acid phosphate:0.050:0:2.15,7.198,12.34 -strong 0.075 -activity
go run ./P2/ph-solver -acid ethanoic:0.10:0:4.76 -dilute 1e-9,1,91 -out P2/ph-solver/out/ethanoic
go run ./P2/ph-solver -acid carbonic:0.0010:0:6.37,10.33 -shares 3,13,101 -out P2/ph-solver/out/carbonic
```

`-acid` takes `name:concentration:charge:pKa,pKa`. The concentration counts all the forms together. The charge is that of the form with the most protons: 0 for ethanoic acid, +1 for ammonia, whose acid is the ammonium ion. Give the flag once for each acid or base.

Other flags: `-strong` (S in mol/L), `-salt` (a salt such as NaCl in mol/L, for `-activity`), `-pkw` (14.00), `-activity`, `-dilute` and `-shares` (from, to, count) and `-out` (the output folder).

## Output

The command prints the pH and the concentrations. A file needs `-out`:

- `dilution.csv` (`-dilute`): the concentration of the first acid, the pH, the part of this acid that is split, and the pH from the short formula sqrt(Ka c).
- `shares.csv` (`-shares`): the part of each form at each pH.

The first line of each CSV file is a comment with the command that wrote it.

## Values

| Solution | pH |
| --- | --- |
| 0.10 mol/L ethanoic acid (pKa 4.76) | 2.88 |
| the same with `-activity`, and with 0.1 mol/L of salt as well | 2.88 and 2.88 |
| 0.10 mol/L ammonia | 11.12 |
| 1e-8 mol/L of a strong acid | 6.98 |
| 0.025 mol/L of each of KH2PO4 and Na2HPO4 | 7.20 |
| the same with `-activity` | 6.83 |

For the last mixture, with 0.025 mol of each salt in a litre, Bates and Acree measured 6.860 at 25 °C (J. Res. Natl. Bur. Stand. 34, 373, 1945, Table 8, doi:10.6028/jres.034.020).

## Tests

- The known values of the table.
- One weak acid meets its cubic equation, from pKa 0 to 12 and from 1e-9 to 2 mol/L, and h stays below sqrt(Ka c + Kw).
- For 400 random mixes the charges close to 1e-15 mol/L, the forms of an acid add up, and each pair of forms meets its pKa.
- The phosphate mixture comes to within 0.05 of the measured pH.
- `out/` is what the program writes now, byte for byte, and bad flags give an error.
