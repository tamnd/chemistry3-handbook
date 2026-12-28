---
title: One ion for another
---

So far the crystal lost ions. Now it gets other ones. In a crystal of sodium chloride you put a potassium ion on a sodium place. The charge is the same, so nothing else has to change. Then you do it with the next place, and with the next. Where does this end?

## From salt to another salt {#sec:fex-solid-solution}

Sometimes it does not end at all. @fig:fex-ion-by-ion goes the whole way, from $\ce{NaCl}$ to $\ce{KCl}$, one ion at a time. At each step there is one crystal with one pattern.

::: figure fig:fex-ion-by-ion {fig=m2-10-ion-by-ion width=1 interactive=ion-by-ion}
Potassium takes the places of sodium. In the moving figure you choose how many, and you see the edge of the cell that the straight line predicts.
:::

::: definition def:fex-solid-solution (Solid solution) {lean="none: a definition, with nothing to prove"}
A **solid solution** is one crystal in which two or more kinds of atoms or ions share the places of one kind, without an order. Its composition can be chosen within a range. It is also called a mixed crystal.
:::

The word "solution" is well chosen. In salt water the ions are spread among the molecules, and you cannot say where the salt ends and the water begins. In a solid solution it is the same, ion by ion. A heap of salt grains and potassium chloride grains is no solution. It is a mixture, and each grain has its own cell. In nature you find both. The rock sylvinite holds large separate pieces of the two salts, while a salt sold for people who should eat less sodium can be a true mixed crystal of them [@wikipediasolidsolution2026].

How do you tell them apart? With X-rays. A mixture shows two sets of lines, and a solid solution has one set, at new places in between (@sec:pdr-two-in-one). You met this in @sec:mse-mixed already, where a mixed crystal had one edge in its light.

A green stone is the best-known case. Olivine is $\mathrm{(Mg_{1-x}Fe_x)_2SiO_4}$, and the letter can go all the way from pure magnesium to pure iron [@wikipediasolidsolution2026].

## The edge follows {#sec:fex-vegard-line}

A potassium ion is larger than a sodium ion. The cell has to make room, and with each ion a little more. In 1921 Lars Vegard compared the edges of mixed crystals with their composition [@vegard1921]. The rule that has his name says that the edge moves along a straight line.

::: law law:fex-vegard (Vegard's rule) {evidence=fig:fex-edges lean="none: an experience with exceptions, not a theorem"}
The edge of a solid solution of A and B with the same pattern is close to the mean of the two edges, by composition:
$$ a(x) = (1-x)\,a_\mathrm{A} + x\,a_\mathrm{B} . $$ {#eq:fex-vegard}
Here $x$ is the share of B among the places. This is a rule from experience. Real edges can lie above or below the line.
:::

Turn the formula round, and you have a tool. Measure an edge between two known ends, and get the composition:
$$ x = \frac{a - a_\mathrm{A}}{a_\mathrm{B} - a_\mathrm{A}} . $$ {#eq:fex-read-x}

How good is it? @fig:fex-edges tests it with records of real crystals.

::: figure fig:fex-edges {fig=m2-10-edge-follows-mixture width=1}
Left: edges of mixed crystals of potassium chloride with sodium chloride and with rubidium chloride. Right: how far they lie above the straight line [@walker2004; @cod9003308; @cod9003112; @cod9009741].
:::

::: example ex:fex-vegard (Half and half)
*A mixed crystal of sodium chloride and potassium chloride has an edge of 599.0 pm. What is its composition?*

*The ends.* 564.0 pm for $\ce{NaCl}$ and 628.8 pm for $\ce{KCl}$.

*By the line.* $x = (599.0 - 564.0)/(628.8 - 564.0) = 35.0/64.8 = 0.54$.

*The truth.* The record says 0.50 [@walker2004]. At $x = 0.50$ the line gives 596.4 pm, and the crystal has 2.6 pm more.

*Look back.* The line was wrong by 0.04. The *measurement* of the edge was not to blame, for an error of 0.1 pm would change $x$ by less than 0.002. The error sits in the rule.
:::

With potassium and rubidium the line does better. A crystal with 0.70 rubidium has 649.6 pm [@cod9009741], and the line gives 0.71. The two ions differ by 10 percent in size, while sodium and potassium differ by 35 percent. The more unlike the ions are, the less you should trust the line. When the last digit matters, measure some crystals with known composition first, and draw their curve.

## Three rules for a guest {#sec:fex-three-rules}

When may one ion take the place of another one? For *metals* William Hume-Rothery gave rules in the 1920s. One of them is a number: the sizes should differ by at most 15 percent. Others ask for the same pattern and a similar chemistry [@wikipediahumerothery2026]. For ions we use three questions.

1. *Does the guest fit?* Compare the radii, with the same number of neighbours.
2. *Does the charge fit?* If not, something else must pay: an empty place, or another ion with a new charge.
3. *Do both ends have the same pattern?* If not, somewhere between them one pattern has to stop.

::: figure fig:fex-who {fig=m2-10-who-can-replace-whom width=1}
Six pairs of ions. The sizes are for six neighbours [@wikipediaionicradius2026].
:::

Go through @fig:fex-who line by line. Potassium and rubidium pass all three questions, and so do magnesium and iron in olivine. Sodium and potassium fail the first one, and there is a mixed crystal all the same. So the 15 percent are a warning and not a border. What the bad fit does show is the bent curve in @fig:fex-edges.

The three lower lines are the interesting ones. There the guest has a charge that does not fit. Calcium in salt has nearly the size of sodium, but one charge too many, and a sodium place stays empty (@sec:vac-calcium). Yttrium in zirconium dioxide has one charge too few, and an *oxygen* place stays empty. This is the next section. And lithium in nickel oxide lets a nickel ion go from $+2$ to $+3$. Here the metal pays with its charge, as in wüstite. This makes a green insulator conduct (@sec:mse-nickel-oxide).

The rule behind it is the balance of charge, and there are only a few ways to keep it. *A guest with more charge* empties a place of a positive ion, or it brings one more negative ion, or a neighbour takes up an electron. *A guest with less charge* empties a place of a negative ion, or a neighbour gives up an electron. Which way a crystal takes, no rule tells you for sure. Weigh it.

::: figure fig:fex-check-composition {fig=m2-10-check-composition width=0.75}
An invented pair of salts with the same pattern, and a mixed crystal.
:::

::: check chk:fex-composition
1. Read the composition of the mixed crystal in @fig:fex-check-composition with Vegard's rule.
2. The powder pattern of a sample has the lines of $\ce{NaCl}$ and the lines of $\ce{KCl}$, all at their old places. Is it a solid solution?
3. A little $\ce{MgO}$ goes into $\ce{Al2O3}$, on places of aluminium. Name two ways to keep the balance of charge.
4. Somebody reads $x = 0.540 \pm 0.002$ from an edge between sodium chloride and potassium chloride. What do you say about the $\pm 0.002$?
:::
