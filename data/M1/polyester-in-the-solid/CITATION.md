# Citation

Nejib Kasmi, Mustapha Majdoub, George Z. Papageorgiou, Dimitris S. Achilias and Dimitrios N. Bikiaris, "Solid-State Polymerization of Poly(ethylene furanoate) Biobased Polyester, I: Effect of Catalyst Type on Molecular Weight Increase", *Polymers* 2017, 9(11), 607. doi:[10.3390/polym9110607](https://doi.org/10.3390/polym9110607).

The book reference is `kasmi2017` in `refs/kasmi2017.yaml`.

## What was measured

A polyester of furan-2,5-dicarboxylic acid and ethane-1,2-diol, called PEF, was made with three catalysts and kept hot as a solid under a pump, at 190, 200 and 205 °C. After 0, 1, 2, 3.5 and 5 hours the authors measured the viscosity of a solution. Table 1 gives the number average of the molar mass that they computed from it.

## Files

| File | What it holds |
| --- | --- |
| `extract/molar-mass.csv` | Table 1 of the paper: the catalyst (TIS, TBT and DBTO are the short names of the paper), the temperature in °C, the time in hours, the number average in g/mol, and the number of repeat units as printed. The row with the time 0 has no temperature, because the starting sample is the same for all three |

## Two typings

`extract/` was taken from the table in the web page of the paper by a program. `typed-again/` was typed from the text of the page, by a program that reads text. The two are the same in each number. No person has compared the table with the source yet.

## Uncertainty

- The molar masses are not independent measurements of a mass. They follow from the limiting viscosity number by $M_\mathrm{n} = 3.29\times10^{4}[\eta]^{1.54}$ with $[\eta]$ in dL/g, a formula that the authors took from another work. All 39 numbers are what this formula gives for a viscosity that is rounded to 0.01 dL/g. So the same numbers come back in different columns, and one step of the last digit is 267 g/mol at 5152 and 366 g/mol at 13,103.
- The printed numbers of repeat units have no decimals. All 39 are the molar mass divided by 183 g/mol, with the decimals cut off. The book does not use them. It divides by the mass of one repeat unit from the atomic weights, 182.13 g/mol.
- The paper gives no uncertainty for the molar masses. It has no conversion. It measured the acid ends, but shows them only in a figure.
