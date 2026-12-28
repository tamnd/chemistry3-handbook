---
title: Two powders side by side
---

There is an old sentence in Latin: *corpora non agunt nisi fluida*. Substances do not act unless they are liquid. It was accepted until the end of the 19th century [@mehrer2009]. And it fits what you see. Salt and sugar can stand in one jar for years. Sand and chalk lie in one desert, and each stays what it is.

There are two ways to explain such a silence. Either the solids gain nothing by a reaction. Or they would gain, and something is in the way. The two cases look the same from outside. To tell them apart you need no experiment, only a table.

## Is it allowed? {#sec:mks-allowed}

Magnesium oxide, MgO, is a white powder. So is aluminium oxide, $\ce{Al2O3}$. Together they can give a third white solid, the mineral *spinel*. It is clear when it is pure. With a little chromium it is red, and red spinels sit in crowns and were called rubies for centuries [@wikipediaspinelgem2026].
$$ \ce{MgO(s) + Al2O3(s) -> MgAl2O4(s)} $$ {#eq:mks-spinel}

::: example ex:mks-spinel-heat (The balance of spinel)
*Inside the border:* one mole of each oxide at 25 °C. *Across it:* heat.

Take the enthalpies and the Gibbs energies of formation, in kJ/mol [@robie1995].

| Solid | $\Delta_\mathrm{f}H$ | $\Delta_\mathrm{f}G$ |
| --- | ---: | ---: |
| MgO | −601.6 | −569.3 |
| $\ce{Al2O3}$, corundum | −1675.7 | −1582.3 |
| $\ce{MgAl2O4}$, spinel | −2299.1 | −2176.6 |

$$ \Delta H = -\qty{2299.1}{} - (\qty{-601.6}{} - \qty{1675.7}{}) = \qty{-21.8}{kJ/mol} $$
$$ \Delta G = -\qty{2176.6}{} - (\qty{-569.3}{} - \qty{1582.3}{}) = \qty{-25.0}{kJ/mol} $$

*Look back.* The uncertainty of $\Delta G$ is about 3 kJ/mol, so the sign is safe. The reaction is allowed at room temperature. One gram of spinel would even give off 153 J, enough to warm a gram of water by 37 °C.

The two numbers are close to each other, and this is no accident. All three are solids, so the order changes little, and $T\Delta S$ is only 3 kJ/mol. For a reaction in which nothing but solids take part, the heat already gives a good first answer.
:::

So the two white powders do want to. A mole of them could lose 25 kJ, and they sit there. The words for this are *allowed, but slow*. You know another case, a diamond at the pressure of the air (@sec:ice-diamond).

::: figure fig:mks-allowed {fig=m2-12-allowed-but-slow width=1}
Allowed and still not running. The step down is real. In this chapter you will see that the wall is not one hill in one molecule. It is a long way with thousands of small hills.
:::

Not each pair is allowed. Calcium carbonate and quartz lie side by side in many rocks. They could give the silicate $\ce{CaSiO3}$ and carbon dioxide. With the same tables $\Delta G$ is $+41.4$ kJ/mol at 25 °C. Here the silence has the other reason: there is nothing to gain. In the heat this changes, for one product is a gas, and a gas has much entropy.

::: definition def:mks-solid-state-reaction (Reaction between solids) {lean="none: a definition, with nothing to prove"}
In a **reaction between solids** the partners are solid, and so is at least one product. Atoms or ions have to move through a crystal or along its borders before they can meet.
:::

## Where grains touch {#sec:mks-touch}

Look at the two powders through a microscope that we only think of. Each grain is a small crystal. A grain of 10 µm is as wide as a tenth of a hair, and you cannot feel it between your fingers. For an ion it is a country.

::: example ex:mks-cells-in-a-grain (How wide is a fine grain?)
A mole of MgO takes 11.25 cm³ [@robie1995], and its cell has four units of the formula. So the cell has the volume
$$ \frac{4 \times \qty{11.25e-6}{m^3}}{\qty{6.022e23}{}} = \qty{7.47e-29}{m^3} , $$
and the edge is the third root of it, 421 pm. A grain of 10 µm is
$$ \frac{\qty{10e-6}{m}}{\qty{421e-12}{m}} = 24{,}000 $$
cells wide.

*Look back.* An ion in the middle has twelve thousand cells to go before it sees the outside. If each cell were a house of 10 m, this would be 120 km of houses in a row.
:::

::: figure fig:mks-cells {fig=m2-12-cells-across-a-grain width=1}
From a grain to a cell. Each picture is a small part of the one before it, and the lines show which part.
:::

And the outside is mostly air. Two hard grains touch at a few points (@fig:mks-touch). An ion that has reached the surface has not reached a partner. It has to wander along the surface to one of these points.

::: figure fig:mks-touch {fig=m2-12-where-grains-touch width=1}
Two powders, well mixed. Red marks show where a grain of one kind touches a grain of the other kind. Everywhere else there is air.
:::

In a laboratory people make more of these points. They grind the powders, mix them and press them to a tablet. (This is no work for a kitchen. Fine dust, and dust of quartz above all, harms the lungs, and nobody grinds a stone at home.) All this helps. But there is a wall that it does not take away, and it is built by the reaction itself.

## The first layer {#sec:mks-first-layer}

Suppose that at one point a magnesium oxide grain and an aluminium oxide grain do react. Now there is spinel at this point. It is one cell thick, then two, then ten. Where is it? It lies *between* the partners.

Think of two people who shake hands, and at each shake somebody lays a sheet of cardboard between the hands. After a hundred sheets they do not touch any more. What the two have made is now what parts them.

In a flask this does not happen, for a stirred liquid carries its product away. A solid product stays where it was born. This is the heart of the chapter: *in a reaction between solids the product is the wall.*

::: figure fig:mks-check-allowed {fig=m2-12-check-allowed width=1}
Three pairs of solids, with their Gibbs energies of formation at 25 °C. The value of $\ce{Al2SiO5}$ is the one of the mineral kyanite. Data: [@robie1995].
:::

::: check chk:mks-allowed
1. Compute $\Delta G$ for the three reactions of @fig:mks-check-allowed. Which are allowed at 25 °C?
2. For one of them the answer is less sure than for the others. Which one, and why?
3. A friend says: "Sand and magnesia stand on my shelf for ten years, so their reaction is not allowed." What do you say?
4. A mixture of two powders is allowed to react, and it stands there for a year. You press it to a tablet. Does $\Delta G$ change? What does change?
:::
