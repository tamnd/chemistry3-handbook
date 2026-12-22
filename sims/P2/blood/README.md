# blood

The buffer of the blood in two vessels, for the chapter on buffers of P2 (docs/plan/volumes/P2.md, Chapter 9). The same strong acid goes into a bottle with a lid and into blood that breathes. The moving figure `blood-two-doors` runs the model in the page.

Before the acid there are 24 mmol/L of HCO3- and a pressure of CO2 of 40 mmHg, 5.33 kPa. The CO2 in the water is 0.0307 mmol/L for each mmHg, and the pK of CO2 and HCO3- is 6.105. Both numbers are for blood plasma at 37 °C, as Rocktaeschel and others give them (Critical Care 7, R60, 2003, doi:10.1186/cc2333).

The charges in the water must add up to zero:

    S - acid + [H3O+] - [OH-] - [HCO3-] = 0

S is the charge of all the ions that take no part. The start gives it.

- In the bottle all the carbon stays. The pH comes from the solver of `ph-solver`, by halving.
- In the open blood the CO2 in the water stays at its old value s, so [HCO3-] = Ka s/h. The balance is a quadratic equation for h, and the program solves it exactly.

What the model leaves out: the proteins and the haemoglobin, which take up a good part of the acid in real blood, the kidneys, and carbonate (less than 0.2 percent of the hydrogencarbonate at pH 7.4). The lungs of the model keep the pressure exactly. A real person with acid in the blood breathes more, and the pressure falls. So the pH of the model is not a forecast for a person.

## Run

```sh
cd sims
go run ./P2/blood
go run ./P2/blood -acid 20 -pressure 2.67
go run ./P2/blood -base 8 -pressure 1.77 -to 20 -out /tmp/blood
```

Flags: `-base` (mmol/L), `-pressure` (kPa), `-acid` (mmol/L), `-to` (the last amount of acid in the file) and `-out` (the output folder).

The command prints the pH, HCO3-, CO2 and the buffer capacity in mmol/L of both vessels, before and after the acid. With `-out` it writes `curve.csv`: 301 amounts of acid with the pH and the partners in both vessels.

## Values

| | closed | open |
| --- | --- | --- |
| pH with 10 mmol/L of acid | 6.20 | 7.16 |
| capacity at the start, mmol/L | 2.7 | 55 |

## Tests

- The numbers of Section 9.5: 7.40, 7.22, 7.87, 5.97, the two capacities and their ratio of 20.5.
- The short formulas of the text within 0.001 up to 18 mmol/L of acid. Up to 23 mmol/L the one for the bottle is right within 0.01, because there the H3O+ itself starts to count.
- The charges close to 1e-10 mmol/L, the partners meet their constant, and the bottle keeps its carbon, for five kinds of blood and acid up to 500 mmol/L.
- The capacity from the formula is the slope of the curve, to 1 part in 10^4.
- With more acid than base both vessels have the pH of the acid that is left over.
