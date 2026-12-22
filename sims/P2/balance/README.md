# balance

A chemical equation as a system of linear equations in whole numbers, for the chapter on equations of P2 (docs/plan/volumes/P2.md, Chapter 1). It also does the tables of F1, Chapter 3 (docs/plan/volumes/F1.md), when you type their formulas. Give it the formulas and it says how many numbers are free, and it writes one equation for each of them.

How it works:

- It reads each formula, with round and square brackets and with a charge at the end (`Mn^2+`, `OH-`, `e-`), and makes a table: one column for each substance, one row for each element, and one row for the charge when a substance has one.
- It makes zeros in the table with row operations and keeps whole numbers of any size. Nothing is rounded.
- Each column with no pivot is a free number. The program gives one solution for each, divided by its largest common factor. What goes in has a minus.

It counts atoms and charge only. A line that it balances need not happen in a vessel. With two or more free numbers the equations that it writes are a basis: the others are sums of multiples of them, and none of them has to be a real reaction. For permanganate with hydrogen peroxide it writes a line in which peroxide forms, and that line is balanced and absurd.

A formula has no state in this program, so write `H2O` and not `H2O(l)`. A dot, as in `CuSO4.5H2O`, is not read.

## Run

```sh
cd sims
go run ./P2/balance -out P2/balance/out
go run ./P2/balance C3H8 O2 CO2 H2O
go run ./P2/balance '[Cr(N2H4CO)6]4[Cr(CN)6]3' KMnO4 H2SO4 K2Cr2O7 MnSO4 CO2 KNO3 K2SO4 H2O
```

The quotes keep the shell away from the brackets. The one flag is `-out`, the output folder. With no formulas the program takes the five lists of the chapter.

## Output

`out/equations.json` has for each list the substances, the rows, the number of free numbers, the equations, and the table after each row operation. The figure of the row operations reads its numbers from this file.

## Tests

- 24 known equations, nine of them with ions or electrons, against their coefficients. The last one is the long puzzle of F1 with 1,399 in it.
- 505 flames of substances with carbon, hydrogen and oxygen, against the formula for the oxygen that they need.
- Five lists with two free numbers and one with none. For the first five, known balanced equations lie in the space of the solutions.
- 2000 random tables: the pivots and the free columns add up to all the columns, each solution gives exactly zero, and it has no common factor.
- The reader of formulas, with the lines that it must refuse.
- The file in `out/` is what the program writes.
