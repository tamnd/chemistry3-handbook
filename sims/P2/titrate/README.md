# titrate

A base runs from a burette into a flask with an acid or a mixture. The program gives the pH and the buffer capacity at each volume, for the chapter "The Mixture That Refuses to Change" of P2 (docs/plan/volumes/P2.md, Chapter 9).

**The curve.** For each volume the program mixes the two solutions, so all concentrations fall as the flask fills. Then `sims/P2/ph-solver` finds the pH where the charges of all ions add up to zero, by halving. No short formula for buffers is used.

**The buffer capacity.** This is the amount of strong base in mol/L that lifts the pH by one unit, if the pH kept rising as it does at this place. For one weak acid of the concentration c it is

    capacity = ln(10) (c Ka h/(Ka + h)^2 + h + Kw/h),    h = [H3O+].

The first part is the buffer. The other two are walls that water alone has at both ends of the scale. For an acid with more protons the first part is c times the variance of the number of protons that a molecule has. The program also reads the capacity from the slope of the titration curve. A volume dv from the burette brings the charge q dv, where q is the charge of a litre from the burette at the pH of the flask. For a strong base of the concentration cb this is q = cb + h - Kw/h. Then

    capacity = q/(volume in the flask) dv/dpH.

**The indicator** changes its colour at one pH. The program needs no search for its volume: at a given pH each litre in the flask lacks a known charge, and each litre from the burette brings a known one. The default is pH 8.7. At this pH there is 5e-6 mol/L of hydroxide, where phenolphthalein turns pink in Section 2.5 of the book.

## The error

The halving goes on until no number is left between its ends. So the numerical error is far below the digits of the files. The slope uses two places that lie 0.002 apart in pH, and it agrees with the formula to 1 part in 10⁴ or better. The error that counts is in the model:

- All ions are ideal. In 0.1 mol/L the activity of an ion is lower than its concentration, and a measured pH can differ by a tenth or more. For phosphate the difference is larger: see the last table in the README of `ph-solver`.
- The temperature is 25 °C, with pKw = 14.00, and mixing does not warm the flask.
- The volumes add up, no carbon dioxide comes in from the air, and the few drops of the indicator take no base.
- A real indicator changes over one or two units of pH, not at one pH.

## Run

```sh
cd sims
go run ./P2/titrate -out P2/titrate/out/ethanoic
go run ./P2/titrate -dilute 100 -out P2/titrate/out/dilute
go run ./P2/titrate -acid phosphoric:0.10:0:2.15,7.21,12.34 -to 80 -points 801 -out P2/titrate/out/phosphoric
go run ./P2/titrate -acid ethanoic:0.20:0:4.76 -strong 0.10 -volume 100 -base -1 -to 1
go run ./P2/titrate -acid ammonia:0.10:1:9.25 -base -0.10
```

`-acid` takes `name:concentration:charge:pKa,pKa`, as in `ph-solver`. Give it once for each acid or weak base in the flask. The charge is that of the form with the most protons: 0 for ethanoic acid, +1 for ammonia.

Other flags: `-strong` (strong ions in the flask as charge, mol/L; 0), `-water` (no acid in the flask), `-volume` (of the flask, mL; 20), `-base` (the strong base in the burette, mol/L; 0.10; a number below 0 is a strong acid), `-weak` (a weak base in the burette, written like `-acid`), `-to` (the last volume, mL; 40), `-points` (401), `-indicator` (a pH; 8.7), `-dilute` (divide all concentrations by this number; 1) and `-out` (the output folder).

Change the acid: with `-acid boric:0.10:0:9.24` the jump is nearly gone, and the indicator changes after 4.48 mL in place of 20. Dilute both solutions with `-dilute 100`: the level part stays where it was, but the jump gets smaller. Take an indicator that changes at pH 4 with `-indicator 4`: you stop after 2.94 mL.

## Output

- `curve.csv`: the volume from the burette, the pH, the capacity from the formula and from the slope.
- `capacity.csv`: the capacity of the solution in the flask against the pH, before anything runs in, and that of water alone.
- `summary.json`: the pH at the start, the volume and the pH at the middle and at the end of each step of the acid, and the volume where the indicator changes. The steps are there when the flask has one acid and the base is strong.

`out/` has the output of the first three commands above.

## Tests

- At half way the pH of a 0.10 mol/L acid is its pKa within 0.01, for pKa from 4 to 9.25.
- 100 mL of a buffer with 0.10 mol/L of each partner falls by log10(11/9) = 0.087 when 1.0 mL of a strong acid of 1.0 mol/L runs in. The same acid brings water to 2.00.
- 300 random mixtures with up to four acids, at ten volumes each: the capacity from the formula and from the slope agree to 1 part in 10⁴, the ion product holds to 1 part in 10¹², and the direct formula gives back the volume.
- Carbonic acid with a strong base has the same pH from `sims/chem/eq`, within 1e-6. That solver moves the reactions until each quotient is K, and knows no balance of charges.
- `out/` is what the program writes now, and bad flags give an error.
