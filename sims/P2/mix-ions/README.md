# mix-ions

Two clear salt solutions in one glass, for the chapter on solutions of P2 (docs/plan/volumes/P2.md, Chapter 2). The program says which solid falls out, how much of it, and which ions stay in the water.

How it works:

- Each salt gives its ions. The two volumes add up.
- Each pair of ions that can make a solid of the table reacts fully, until one of the two ions is at zero. That gives the solid of the count that you do by hand.
- Then a little of the solid goes back into the water, until the product of the concentrations is the solubility product. The program finds this small rest by bisection. The rest is never a difference of two large numbers, so it is exact also when it is a million times smaller than what fell.
- When the product is below the solubility product with everything in the water, there is no solid.

The table has four solids: AgCl, BaSO4, CaCO3 (calcite) and Mg(OH)2. Their solubility products at 25 °C are computed from the Gibbs energies in `thermo/nbs270.yaml`.

What it leaves out:

- The ions are ideal. In a solution of 0.1 mol/L they pull at each other, so more stays in the water than the program says, for ions with two charges several times more.
- Carbonate takes a proton from water and becomes hydrogen carbonate, and some ions stay together as pairs. Both also keep more in the water.
- There is no time in it. A real solution can stay clear for minutes or hours above its solubility product, and the first solid can be another one than calcite.
- The table has no magnesium carbonate, because the solid that falls out of water is a hydrate and the tables of the handbook have no value for it.

So trust the grams, and read the traces as an estimate of the size only.

## Run

```sh
cd sims
go run ./P2/mix-ions -out P2/mix-ions/out
go run ./P2/mix-ions -a AgNO3 -va 10 -ca 0.02 -b NaCl -vb 50 -cb 0.1
go run ./P2/mix-ions -solid CaCO3 -ksp 1e-3
```

Flags: `-a`, `-va`, `-ca` (the first salt, its volume in mL and its concentration in mol/L), `-b`, `-vb`, `-cb` (the second), `-solid` and `-ksp` (another solubility product for one solid), `-out` (the output folder).

The salts are CaCl2, BaCl2, NaCl, KCl, AgNO3, NaNO3, Na2CO3, K2CO3, MgSO4, Na2SO4, NaOH and Ba(OH)2.

## Output

- `mixtures.json`: the mixtures of the chapter, with the ions before and after in mmol.
- `split.csv`: 75 mL in all, of calcium chloride and sodium carbonate with 0.1 mol/L each, for each split of the 75 mL. It has the grams of chalk and the two ions that are left.

## Tests

- The example of the chapter: 0.250 g of chalk from 50 mL and 25 mL, and the ions that are left.
- Silver chloride against the root of the quadratic equation, and two solids at once against the square root and the cube root.
- 2000 random mixtures: the atoms of each element and the charge are the same before and after to 1 part in 10^12, and the product at the end is the solubility product.
- Mixtures that stay clear, and inputs that the program must refuse.
- The table against `thermo/nbs270.yaml`, and the files in `out/` against the program.
