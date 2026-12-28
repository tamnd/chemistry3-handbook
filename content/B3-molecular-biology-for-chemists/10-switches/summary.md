---
title: Summary
---

Who noticed the milk sugar? A few enzymes that were there by chance turned some of it into a relative. The relative filled a pocket in a protein, and the protein let go of the DNA. The rest is shares of time. You can compute them from a list of states, and the same list works for one molecule in a cell or for a thousand.

Take out your prediction. One repressor in a cell of 1 fL is 1.7 nmol/L. With a constant of 1 nmol/L it holds the place for 62 percent of the time. If you wrote 1 percent, you may have thought that one molecule is nearly nothing. In a cell it is a concentration.

::: figure fig:swi-summary {fig=b3-10-summary-switch width=1}
From the states to the weights, and from the weights to the shares. Below, what each change does to a weight.
:::

- *One molecule.* In a cell of 1 fL one molecule is 1.66 nmol/L. The share of the time in which a place is taken is $c/(c + K_\mathrm{R})$ (@eq:swi-taken), and $c$ counts all copies.
- *States and weights.* List the states that exclude each other. Give the empty one the weight 1. The share of a state is its weight divided by the sum (@law:swi-shares-from-weights).
- *The crowd.* The good place stands against millions of poor ones. The weight of $n$ repressors is $(n/N)\,\mathrm{e}^{\Delta\varepsilon/RT}$.
- *Fold change.* A repressor turns a gene down to $1/(1 + w_\mathrm{R})$ (@eq:swi-fold-change). The polymerase falls out when it binds weakly.
- *The sugar.* It does not push. It fits better into the shape that lets go. Two pockets that must both be empty make the curve steeper.
- *More than one switch.* A helper raises the weight of the polymerase. A loop makes the repressor hold better. Two genes that hold each other down can remember.
- *The rest.* Off is never zero, and this repressor could not work if it were.

## What goes wrong, and what helps

| What goes wrong | What helps |
| --- | --- |
| You say "the cell notices" | Name the molecule that binds, and what it lets go of |
| You take one molecule for nothing | Divide by the volume of the cell |
| You take the bound repressor off the concentration | Arrivals count only while the place is free, and then all copies swim |
| You put the polymerase and the repressor into one state | Ask whether both can sit there at the same time |
| You forget the empty state in the sum | Its weight is 1, and it is always on the list |
| You use a constant from a test tube in a cell | The wrong places belong to the constant |
| You say "the sugar turns the repressor on" | It makes the repressor let go |

## Five questions for tomorrow

1. Why can a broken repressor be healed by a second DNA, and a broken place not?
2. A cell doubles its volume and makes no new repressor. What happens to the weight, and what to the free share?
3. Why does the polymerase fall out of the fold change?
4. What would happen to a bacterium whose operon never leaks?
5. Two cells have the same genes and the same food. How can they still differ?
