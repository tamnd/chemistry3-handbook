---
title: What never changes
---

An enzyme takes a molecule, changes it, lets it go and takes the next one. While this runs, four concentrations go up and down at once. A friend has measured them and shows you a column of numbers. Can you tell, without knowing anything about the speeds, that one of the numbers must be wrong?

## Reactions as a table {#sec:bal-reaction-table}

Until now one column was one reaction, and we looked for it. Now we know the reactions, and there are several. Write their columns side by side, and you have a new table, with a row for each substance and a column for each reaction. We call it $N$.

The enzyme E takes the molecule S, which is called the substrate. Together they are ES. This can fall apart again into E and S, or it lets go a changed molecule, the product P:

$$ \mathrm{E} + \mathrm{S} \rightleftharpoons \mathrm{ES}, \qquad \mathrm{ES} \longrightarrow \mathrm{E} + \mathrm{P}. $$

| | 1: E takes S | 2: ES gives P |
| --- | --- | --- |
| E | −1 | +1 |
| S | −1 | 0 |
| ES | +1 | −1 |
| P | 0 | +1 |

The way back of the first reaction needs no column of its own. It is the first column with all signs turned, so it counts as the first reaction run a negative number of times.

Look at @fig:bal-enzyme-loop. The enzyme goes round in a circle. The substrate goes in at one place, and the product comes out at another.

::: figure fig:bal-enzyme-loop {fig=f1-03-enzyme-loop width=1}
One round of the enzyme. The enzyme E is free or it is in ES, and there is no third place for it. The molecule goes through once: it is S, then it is in ES, and then it is P.
:::

## Sums that no reaction can change {#sec:bal-sums}

Count the enzyme. It is free, or it is in ES. When reaction 1 runs once, E goes down by one and ES goes up by one. So the sum E + ES does not move. When reaction 2 runs once, E goes up and ES goes down, and again the sum does not move. There are only these two reactions. So the sum stays what it was at the start, for all time.

In the table you see this at a glance. Add the row of E and the row of ES, column by column: $-1 + 1 = 0$ and $1 - 1 = 0$. The sum of the two rows is a row of zeros.

::: definition def:bal-conserved (Conserved quantity) {lean="none: a definition, with nothing to prove"}
A **conserved quantity** of a set of reactions is a sum of amounts, each multiplied by a fixed number, that none of the reactions changes. You find it from the table $N$: the rows, multiplied by the same numbers and added, give a row of zeros.
:::

Is there a second one? We can guess it from the picture: the molecule is S, or it is in ES, or it is P. But we have a method, so why guess?

::: derivation der:bal-enzyme (The two sums of the enzyme)
Give each substance an unknown factor, $w_\mathrm{E}$, $w_\mathrm{S}$, $w_\mathrm{ES}$ and $w_\mathrm{P}$. Each reaction must leave the sum as it is. This is one equation for each column of $N$:
$$ -w_\mathrm{E} - w_\mathrm{S} + w_\mathrm{ES} = 0, \qquad w_\mathrm{E} - w_\mathrm{ES} + w_\mathrm{P} = 0. $$
The first says $w_\mathrm{ES} = w_\mathrm{E} + w_\mathrm{S}$. Put it into the second: $w_\mathrm{P} = w_\mathrm{ES} - w_\mathrm{E} = w_\mathrm{S}$. So $w_\mathrm{E}$ and $w_\mathrm{S}$ are free, and there are two sums.

With $w_\mathrm{E} = 1$ and $w_\mathrm{S} = 0$ the factors are $1, 0, 1, 0$:
$$ [\mathrm{E}] + [\mathrm{ES}] = \text{constant}. $$ {#eq:bal-enzyme-total}
With $w_\mathrm{E} = 0$ and $w_\mathrm{S} = 1$ they are $0, 1, 1, 1$:
$$ [\mathrm{S}] + [\mathrm{ES}] + [\mathrm{P}] = \text{constant}. $$ {#eq:bal-substrate-total}
Every other conserved sum is a mixture of these two.
:::

The first is the total enzyme. The second is the total of the molecule that is changed. Nobody has said how fast the reactions are, and the two lines hold at every moment (@fig:bal-enzyme-totals).

::: lean der:bal-enzyme
**A computer checked this.** Lean let the two reactions run with any speeds, also with speeds that change from moment to moment. It checked that both sums have at each later time the value of the start, and that each other sum that neither reaction can change is a mixture of the two. Two things went in as they are: the volume does not change, and there are only these two reactions. If ES falls apart in a third way, the statement says nothing.
:::

::: figure fig:bal-enzyme-totals {fig=f1-03-enzyme-totals width=1}
Four concentrations that change, computed with speeds that we have made up. The dashed lines are the two sums. They are flat from the first moment to the last. The unit is the total enzyme.
:::

::: example ex:bal-enzyme-check (Which number is wrong?)
At the start the glass holds \qty{1.00}{\micro mol/L} of enzyme and \qty{5.00}{\micro mol/L} of substrate, and nothing else. Later the friend reports, in the same unit, E = 0.40, S = 2.10, ES = 0.60 and P = 2.90.

The enzyme: $0.40 + 0.60 = 1.00$. That fits. The molecule: $2.10 + 0.60 + 2.90 = 5.60$. That is more than the 5.00 that went in. One of the three is wrong, or the glass had something in it at the start. If S and ES are right, the product is $5.00 - 2.10 - 0.60 = \qty{2.30}{\micro mol/L}$. We needed no speed and no model, only the table (@fig:bal-friends-column).
:::

::: figure fig:bal-friends-column {fig=f1-03-friends-column width=1}
The four numbers of the friend, put end to end. The enzyme ends at what was there at the start. The molecule ends past it.
:::

There is also a use on the good days. Four concentrations and two sums: so you need to measure only two of the four, and the other two follow. In volume P2 you did the same with a weak acid, when you wrote that the acid and its base together are what you weighed in.

## A chain, and a leak {#sec:bal-chain}

::: example ex:bal-chain (A turns into B, and B into C)
Each molecule of A turns into one of B, and each B into one of C. The columns are $(-1, 1, 0)$ and $(0, -1, 1)$. Each adds up to zero, so $n_\mathrm{A} + n_\mathrm{B} + n_\mathrm{C}$ does not change. Start with \qty{1.000}{mol} of A. After some time \qty{0.368}{mol} of A is left and \qty{0.264}{mol} of C is there. How much B is there?
$$ \qty{1.000}{} - \qty{0.368}{} - \qty{0.264}{} = \qty{0.368}{mol}. $$
The substance in the middle is often the one that is hard to catch. The total gives it to you (@fig:bal-chain-total).
:::

::: figure fig:bal-chain-total {fig=f1-03-chain-total width=0.95}
A chain of two steps. The three layers always fill the same height. At the marked time A and B are equal, and C is what is missing to the total.
:::

What if the three layers do not fill the height? Then the list of reactions is not complete. Something escapes as a gas, sticks to the glass, or turns into a substance D that nobody has thought of. A total that sinks is one of the best alarms that a chemist has. It does not say where the leak is. It says that there is one (@fig:bal-leak).

::: figure fig:bal-leak {fig=f1-03-leak width=1}
The same chain with a leak, computed with a speed that we have made up. A part of B turns into something that nobody measures. A, B and C do not fill the height any more.
:::

::: pitfall pit:bal-totals (When a total is not constant)
The sum is constant for *amounts*, in moles. If you add water during the experiment, or if a gas takes more room, then all concentrations fall and the sum of concentrations falls with them. No molecule has vanished. Multiply by the volume before you look for a leak.
:::

## One number for the whole chapter {#sec:bal-one-number}

Here is the last step, and it closes the circle to the violet flask.

The atoms are conserved quantities too. For the propane flame the row of carbon says: three times the propane plus the $\ce{CO2}$ does not change. Its factors 3, 0, 1, 0 are the row of the atom table. So the four substances of the flame have three conserved sums, C, H and O, and one reaction. Three plus one is four. The enzyme has four substances, two sums and two reactions. Two plus two is four. It is always so:

$$ \text{substances} = \text{independent reactions} + \text{independent conserved sums}. $$ {#eq:bal-count}

It is the count of @eq:bal-free, read from the other side (@fig:bal-count-rule). A sum that is conserved is a row that says something new.

::: figure fig:bal-count-rule {fig=f1-03-count-rule width=1}
One box for each substance. Blue boxes are independent reactions, green boxes are sums that stay. The last two rows are the same flask, and the paragraphs below say what the red box is.
:::

Now count the violet flask. There are seven substances and five sums, K, Mn, S, H and O. So the atoms allow two reactions. But in the flask only one happens. By @eq:bal-count there must be a sixth sum that does not change. Can you see it in the numbers $(-2, -5, -3, 1, 2, 5, 8)$? Five $\ce{H2O2}$ go and five $\ce{O2}$ come:

$$ n(\ce{H2O2}) + n(\ce{O2}) = \text{constant}. $$ {#eq:bal-sixth}

There it is. It says that the two oxygen atoms of a peroxide stay together, as peroxide or as gas. No atom table can hold this row, because it is not about atoms. It is about a pair of atoms and the bond between them (@fig:bal-pairs-stay). That is what the four colleagues did not write down, and it is what the experiment has to tell. So the third vote of the opening was right. All four equations are balanced, and paper cannot choose. One more sum, from the laboratory, does it.

::: figure fig:bal-pairs-stay {fig=f1-03-pairs-stay width=1}
The violet flask while the third equation runs. Each pair of oxygen atoms from the peroxide stays a pair, first with two hydrogens and then without them. There are ten pairs at each moment. The water, the acid and the permanganate are not drawn.
:::

::: check chk:bal-carbonate
Carbon dioxide in water takes part in three steps: $\ce{CO2 + H2O -> H2CO3}$, then $\ce{H2CO3 -> HCO3- + H+}$, then $\ce{HCO3- -> CO3^2- + H+}$. Which sum of four concentrations do these steps leave as it is? A glass of soda stands open for a day, and the sum has become smaller. Is the table wrong?
:::
