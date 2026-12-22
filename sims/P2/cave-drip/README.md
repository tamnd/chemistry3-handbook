# cave-drip

A litre of water takes up carbon dioxide in the soil, dissolves limestone, drips into a cave, and gives the gas and most of the stone back. This is for the chapter "When Does a Stone Dissolve?" of P2 (docs/plan/volumes/P2.md, Chapter 10).

Six substances are dissolved: CO2, HCO3-, CO3--, Ca++, H+ and OH-. The pH and the free CO2 fix all the others through four constants: that of the gas in water, the two steps of carbonic acid, and water itself. The water is full of stone when [Ca++][CO3--] = Ksp. Then only the pH is unknown, and it is where the charges add up to zero:

    2 [Ca++] + 2 [Mg++] + [H+] = [HCO3-] + 2 [CO3--] + [OH-].

The program halves a range of the pH until no number is left between its ends. It does this for three states of the water:

1. In the rock. The water has the soil air above it and stone under it, and is at rest with both. With `-closed` it takes the gas from the soil first and meets the stone later, without any air.
2. In the cave, when the gas has left and no stone has fallen yet. In the program the gas is fast and the crystals are slow.
3. In the cave, at rest with its air and with stone. The difference in calcium is the stone that the litre leaves.

**The constants** come from the database `wateq4f.dat` of the program PHREEQC of the U.S. Geological Survey, as formulas in the temperature. Its formula for calcite is the one of Plummer and Busenberg (Geochim. Cosmochim. Acta 46, 1011, 1982, doi:10.1016/0016-7037(82)90056-4), who measured from 0 to 90 °C. We saw the formula in the abstract and in the database. The paper is not open. At 25 °C the constants are pKsp = 8.480, pK1 = 6.352, pK2 = 10.329, pKw = 14.00, and pKH = 1.468 for mol/(kg atm), which is 1.474 for 1 bar.

## The error

The halving has no error that you can see in the files. The model has three:

- **Ideal ions.** Without `-activity` the ions do not feel each other. Water in air then holds 9 percent less stone than the published value, and water with 0.03 bar of CO2 holds 18 percent less. With `-activity` the program uses the form of Debye and Hückel with one size for all ions, as `ph-solver` does. Then the calcium is 1.2 percent low or better, and the pH is right to 0.01. The constant of this form is that of 25 °C at all temperatures.
- **Pairs.** A part of the calcium goes around as a pair with hydrogencarbonate. The program leaves the pairs out.
- **Rest.** There is no time in the program. Real water can leave the cave before it is at rest, and real drops leave less stone than this.

| CO2, bar | pH, published | pH with `-activity` | pH, ideal | Ca, mg/L, published | Ca with `-activity` | Ca, ideal |
| --- | --- | --- | --- | --- | --- | --- |
| 10^-3.5 | 8.29 | 8.28 | 8.26 | 19.6 | 19.4 | 17.7 |
| 10^-2.5 | 7.63 | 7.63 | 7.60 | 43.3 | 43.0 | 37.8 |
| 10^-1.5 | 6.98 | 6.97 | 6.93 | 99.1 | 98.0 | 81.3 |

The published values are those of PHREEQC 2.6 in Table 3-5 of D. R. Turner, *Software Validation Report for PHREEQC, Version 2.6* (Center for Nuclear Waste Regulatory Analyses, for the U.S. Nuclear Regulatory Commission, ML040780528). They agree within 1 percent with Table 6.3 of D. Langmuir, *Aqueous Environmental Geochemistry* (1997), which the report prints beside them. Both are calculations and not measurements. The air of today has more CO2 than 10^-3.5 bar. With 4.2e-4 bar the program gives pH 8.18 for ideal ions and 8.20 with `-activity`.

## Run

```sh
cd sims
go run ./P2/cave-drip -out P2/cave-drip/out/standard
go run ./P2/cave-drip -t 10 -out P2/cave-drip/out/cold
go run ./P2/cave-drip -activity -out P2/cave-drip/out/real-ions
go run ./P2/cave-drip -closed
```

Flags: `-t` (°C, for the soil and the cave; 25), `-below` (CO2 in the soil, bar; 0.010), `-above` (CO2 in the cave, bar; 4.2e-4), `-closed`, `-magnesium` (Mg++ that came with hydrogencarbonate, mol/L; 0), `-salt` (a salt such as NaCl, mol/L; 0; it counts only with `-activity`), `-activity` and `-out` (the output folder).

Change the CO2 of the soil: with `-below 0.08`, eight times as much, the water takes only twice as much stone. Change the temperature: with `-t 10` the cold water takes more, and each litre leaves 115 mg in place of 90. Put magnesium into the water with `-magnesium 0.001`: its hydrogencarbonate keeps a part of the calcium out. Then try `-closed`: this water dissolves the walls of the cave and leaves nothing.

## Output

- `steps.csv`: the three states of the water: the pH, the pressure of CO2 that would be at rest with it, all concentrations, and Omega, which is 1 when the water is full of stone.
- `calcite.csv`: the pH and the dissolved stone against the pressure of CO2 from 1e-4 to 1 bar, for water that has the gas all the time and for closed water.
- `summary.json`: the parameters, the constants and the stone that each litre leaves.

`out/` has the output of the first three commands above.

## Tests

- The published table: the pH within 0.01 and the calcium within 1.5 percent.
- The formulas give the values that the database prints for 25 °C, within 0.001 (water: 0.005).
- `sims/chem/eq` gives the same calcium and pH to 1 part in 10⁵, for two temperatures and three pressures. That solver moves the five reactions until each quotient is K, and knows no balance of charges.
- 400 random waters: the charges close to 1 part in 10¹² of the hydrogencarbonate, gas and stone are at rest, and closed water gains one carbon with each calcium.
- Eight times the gas gives twice the calcium within 1 percent.
- `out/` is what the program writes now, and bad flags give an error.
