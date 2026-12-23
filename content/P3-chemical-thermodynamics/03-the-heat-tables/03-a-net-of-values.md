---
title: A Net of Values
---

Benzoic acid has seven carbon atoms, six hydrogen atoms and two oxygen atoms. The table says that it is made from graphite, hydrogen and oxygen with $\Delta_\mathrm{f}H^\circ = -385$ kJ/mol. Nobody has ever made it that way. If you leave graphite in hydrogen and oxygen, you get many things, and no benzoic acid. So how can the table know?

## A way round {#sec:tab-round}

You know the answer from P2. Hess's law allows any way round (@law:hea-hess). @fig:tab-hard has the way for benzoic acid. The acid burns, and in a second fire the elements burn that are in it. Both fires end at the same place, 7 mol of carbon dioxide and 3 mol of water. The difference of the two heights is the reaction that nobody can run.

::: figure fig:tab-hard {fig=p3-03-hard-to-run width=0.9}
Two fires with one end. The short arrow at the top is the formation of benzoic acid. No flask can do it, and two measured heats give it. In kJ/mol, to scale.
:::

So the small number at the top hangs on the large ones. And the heat of burning graphite serves not only for benzoic acid. It is needed for every substance with carbon in it. The table is not a list, it is a net.

## The net {#sec:tab-net}

@fig:tab-net has a small piece of it. Each line is a measurement that somebody made with a calorimeter. Each knot is a value in the table. The knots have no numbers of their own. They hang from "the elements" by the lines.

::: figure fig:tab-net {fig=p3-03-net-of-values width=1}
A piece of the net. A line is a measured heat in kJ/mol. A dashed box has a value that was found by going round. Values from [@cox1989; @wagman1968; @jessup1942].
:::

Follow one path with a finger. Ammonia burns with oxygen to nitrogen and liquid water. The water hangs on hydrogen. Go along both lines and you have the ammonia, with no ammonia plant.

::: example ex:tab-ammonia-by-burning (Ammonia, found by burning it)
*Inside the border:* ammonia and oxygen in a closed vessel, and then nitrogen and water. *Across it:* heat.

Suppose that a calorimeter gives, after all five steps, for
$$ \ce{NH3(g) + 3/4 O2(g) -> 1/2 N2(g) + 3/2 H2O(l)} \qquad \Delta H^\circ = \qty{-382.8}{kJ/mol}. $$
What is $\Delta_\mathrm{f}H^\circ$ of ammonia? The products are worth $1.5 \times (-285.83) = -428.7$, for nitrogen has zero. So
$$ -382.8 = -428.7 - \Delta_\mathrm{f}H^\circ, \qquad \Delta_\mathrm{f}H^\circ = \qty{-45.9}{kJ/mol}. $$

*How sure is it?* Say that the heat of burning is good to 0.1 percent. That is 0.38 kJ/mol. The water adds $1.5 \times 0.04 = 0.06$. Together the error is 0.39 kJ/mol. In the answer this is 0.8 percent, and not 0.1. The table has $-45.94 \pm 0.35$ [@cox1989].
:::

The heat of 382.8 is computed back from the table for this example. The size of the trouble is real. A small number was found as the difference of two large ones, as with diamond in P2 (@pit:hea-small-difference), and @fig:tab-small shows it as bars. We shall pay for these 0.35 kJ. In Chapter 13 they decide how well we can predict the yield of the ammonia factory.

::: figure fig:tab-small {fig=p3-03-small-difference-of-large width=0.95}
Two large heats and the small one between them. The lower row has the end of the middle bar, forty times larger. The dark band is an error of 0.1 % of this long bar. The short bar gets the same error, and there it counts.
:::

In @fig:tab-loop you can pull on the net yourself.

::: figure fig:tab-loop {fig=p3-03-table-loop width=1 interactive=p3-table-loop}
A loop with three stations. All around, the sum must be zero. In the moving figure you slide the measured heat of burning, and you see how far the formation value moves.
:::

## An error walks along {#sec:tab-error}

What does an error in one knot do to the others? Look at carbon dioxide. Its value is known to 0.13 kJ/mol, and that is one part in three thousand. For benzoic acid you need it *seven times*. If it is wrong by 0.13, all seven are wrong by 0.13 in the same direction, for they are the same number. So the error is $7 \times 0.13 = 0.91$ kJ/mol.

Compare this with step 4 of the last section and with Jessup's own error of 0.32. His work was three times better than the value of carbon dioxide that you have to use with it. @fig:tab-walk shows how the error grows from substance to substance.

::: figure fig:tab-walk {fig=p3-03-error-walks-along width=1}
How sure the values are. Each carbon atom brings the error of carbon dioxide with it, so the error grows in a straight line. The dots are ammonia, carbon monoxide and benzoic acid. Errors from [@cox1989; @jessup1942].
:::

Do not mix this up with seven *separate* measurements. If seven people each measure a different thing, some are too high and some too low, and a part of the errors goes away. Then you add the squares. Here there is only one measurement, used seven times. @exr:tab-sum-error has the proof for both cases.

So one careful measurement of burning graphite is worth a lifetime of others. A better number there makes every line with carbon better at once.

## Where is zero? {#sec:tab-zero}

One thing in the net is chosen and not measured. The elements have the value zero. Has graphite no energy, then? Of course it has. But a heat of reaction is always a difference, and in a difference the zero drops out. It is like the height of a mountain. You count from the sea, somebody else could count from the floor of the valley, and the climb between two huts is the same for both.

::: figure fig:tab-sea {fig=p3-03-element-zero width=0.95}
Heights from the sea and heights from the valley. Each number is different, and the climb from hut to hut is 700 m in both columns.
:::

It works because a reaction does not change one element into another. On both sides of the arrow are the same atoms. If you give carbon a new zero, both sides move by the same amount.

There is one rule, and people do break it. *Never mix two zeros in one sum.* Some tables count from the separate atoms and not from the elements. @fig:tab-zeros does one reaction with both. Each table gives −91.88 kJ/mol. The mixture gives +2161 kJ/mol, which no reaction of this kind has.

::: figure fig:tab-zeros {fig=p3-03-two-tables-two-zeros width=1}
Ammonia from two tables. One counts from the elements, the other from free atoms. Both are right, and a mixture of the two is nonsense. Computed from [@cox1989].
:::

A mistake of 2000 kJ is easy to see. A mistake of 0.2 kJ is not. CODATA has −45.94 for ammonia, the JANAF tables have −45.90 [@janaf1998] and an older American table −46.11 [@wagman1968]. They count from the same zero but rest on different measurements. So take all numbers of one sum from one table, if you can.

::: check chk:tab-loop
1. @fig:tab-check-loop has a loop with one empty place. Fill it.
2. Naphthalene has ten carbon atoms. How large is the error of its value at least, if carbon dioxide is known to 0.13 kJ/mol?
3. Somebody finds a better value for the heat of burning of hydrogen. Which knots of @fig:tab-net move?
4. A table gives graphite the value +5.0 kJ/mol. What must it give diamond, if the heat of the change from diamond to graphite is −1.9 kJ/mol?
:::

::: figure fig:tab-check-loop {fig=p3-03-check-build-a-loop width=0.85}
For @chk:tab-loop. Methanol from carbon monoxide and hydrogen, and two fires. In kJ/mol.
:::

All these values are for 25 °C. The ammonia factory runs at 450 °C. Is there a second net for each temperature?
