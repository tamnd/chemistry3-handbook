---
title: Acid lets go
---

A muscle that works hard needs more oxygen than one that rests. It also makes more carbon dioxide and acid. In Copenhagen in 1904 Christian Bohr, Karl Hasselbalch and August Krogh put blood under gases with much and with little carbon dioxide. With much of it the blood held *less* oxygen [@wikipediabohreffect2026]. It is as if the waste called for the goods. How can a proton do this?

## The curve moves {#sec:hbn-curve-moves}

::: definition def:hbn-bohr-effect (Bohr effect) {lean="none: a definition, with nothing to prove"}
In the **Bohr effect** acid and carbon dioxide lower the hold of haemoglobin on oxygen. The half pressure rises, and the binding curve moves to the right.
:::

The effect has a number. Many measurements together say that the logarithm of the half pressure falls by 0.48 when the pH rises by one [@boning2023]:

$$\lg p_{50}(\mathrm{pH}) = \lg p_{50}(\qty{7.4}{}) - \qty{0.48}{}\,(\mathrm{pH} - \qty{7.4}{}) . $$ {#eq:hbn-bohr}

::: figure fig:hbn-acid {fig=b1-06-acid-moves-the-curve width=1}
The curve of blood at three pH values, computed with @eq:hbn-bohr and a Hill number of 2.7. At the pressure of the lung the three nearly meet. Lower down they part.
:::

::: example ex:hbn-acid (A little acid)
The pH in a muscle falls from 7.4 to 7.2. How far does the half pressure move? What does this change at 5.3 kPa, and what in the lung at 13.3 kPa?

*Solution.* $\lg p_{50}$ rises by $0.48 \times 0.2 = 0.096$, so $p_{50}$ rises by the factor $10^{0.096} = 1.25$, from 3.55 to *4.43 kPa* (26.6 to 33.2 mmHg). At 5.3 kPa the saturation falls from 0.75 to *0.62*. At 13.3 kPa it falls from 0.97 to only 0.95.

*Check.* The muscle gets 13 more of 100 seats, and the lung loses 2. The effect acts where it is useful, because the curve is steep in the one place and flat in the other. No sensor and no nerve is needed.
:::

## Where the proton sits {#sec:hbn-where-proton}

Why does a proton act on oxygen? They do not fight for the same seat. The proton sits far from the iron, at the end of the β chain, and it acts through the shape.

The last residue of the β chain is a histidine, His 146. In the T shape its ring lies 2.6 Å from the negative side chain of Asp 94 in the same chain. A histidine with an extra proton has a positive charge, and next to a negative neighbour it is held better. In the R shape the end of the chain has moved, and the same two atoms are 12.3 Å apart. There the proton has no such partner (@fig:hbn-protons).

::: figure fig:hbn-protons {fig=b1-06-where-protons-sit width=1}
The end of a β chain in the two shapes. On the left the histidine with its proton lies beside a negative side chain. On the right the partner is too far away, and the proton leaves at pH 7.4. The distances are those of 2DN2 and 2DN1.
:::

A free histidine side chain has $\mathrm{p}K_\mathrm{a} = 6.5$, so at pH 7.4 only one of nine has the proton. The negative neighbour raises this value, for the proton is held better. In the T shape many of these histidines have a proton, and in the R shape most have none. So the change from R to T *takes up* protons. Turn it round: many protons push the molecule towards T, and T holds oxygen loosely.

::: remark rem:hbn-which-way (Which way does the curve move?)
Ask one question. *In which shape is the other guest held better?* What sits better in T moves the curve to the right, and the blood gives more. What sits better in R moves it to the left. You need no new rule for this. It is the shift of an equilibrium, as in @sec:push-the-balance.
:::

## Two more guests {#sec:hbn-more-guests}

*Carbon dioxide* acts in two ways. Most of it reacts with water to hydrogencarbonate and a proton, and an enzyme in the red cell makes this quick. That proton does what you have just seen. A smaller part binds to the chain itself. The sources do not agree on its size, and the numbers go from a tenth to a quarter of what is carried away [@wikipediahemoglobin2026]. It joins the amino group at the beginning of a chain, a place where no oxygen sits. Its product has a negative charge, and it fits better in the T shape. Both ways lead to the right.

*A small molecule in the gap.* Red cells contain about 5 mmol/L of a small molecule with one acid group and two phosphate groups, all of them negative at the pH of blood. Its name is 2,3-bisphosphoglycerate, and we write *BPG*. It is about 9 Å wide. In the T shape the gap between the β chains has room for it, and lysine and histidine side chains with positive charges stand around it. In the R shape the gap is too narrow [@wikipediabpg2026]. So BPG holds the T shape together, one molecule for four seats. Without it the hold on oxygen would be firmer, and blood would deliver less.

The same gap explains how a child gets oxygen before birth. The blood of the mother and that of the child do not mix. They flow past each other, and the oxygen crosses a thin wall. So the child needs a carrier with a firmer hold. In its haemoglobin the β chains are replaced by γ chains, and a histidine in the gap is replaced by a serine. A positive charge is missing there, BPG is held less, and the half pressure is lower: about 2.5 kPa in the place of 3.6 [@wikipediafetalhb2026].

Warmth also moves the curve to the right, for binding gives off heat. For each degree $\lg p_{50}$ rises by 0.024 [@boning2023].

::: check chk:hbn-warm-muscle
@fig:hbn-warm-muscle has the curve of blood at 37 °C and at 40 °C.

1. Which curve is which?
2. How much more does the warm muscle get at 5.3 kPa?
3. In the lung the blood is at 37 °C again. Does the warm muscle cost anything in the lung?
4. A guest sits better in the R shape than in the T shape. Which way does it move the curve?
:::

::: figure fig:hbn-warm-muscle {fig=b1-06-check-warm-muscle width=1}
For @chk:hbn-warm-muscle. Computed with the coefficient 0.024 for each degree.
:::
