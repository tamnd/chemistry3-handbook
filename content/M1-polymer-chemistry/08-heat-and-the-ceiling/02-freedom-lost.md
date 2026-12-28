---
title: Freedom lost
---

If growth always gives off heat, why does it ever stop? Because the monomer pays with something else.

Think of a crowd of monomers in a liquid. Each one drifts about, and each one tumbles over and over. Now one of them joins a chain. It is held at two places, by its neighbour on the left and by its neighbour on the right. It can still tremble, and its side group can still swing. But it cannot leave, and it cannot tumble by itself any more.

::: figure fig:cei-free-and-tied {fig=m1-08-free-and-tied width=1}
Before and after. Left, 40 free molecules, and each can go where it likes. Right, the same 40 as units of one chain. The count is the same, but there are far fewer ways to place them. Not to scale.
:::

## The size of the loss {#sec:cei-size-of-the-loss}

Entropy measures such freedom (P3, Chapter 5), and it can be measured. You cool a substance to near absolute zero, warm it step by step, and add up the heat that each step takes, divided by its temperature. This has been done for liquid monomers and for their polymers.

::: example ex:cei-entropy-from-two-tables (The entropy of growth from two calorimeters)
One mole of liquid styrene has the entropy 237.57 J/K at 25 °C [@nistmonomers2026]. One mole of units in solid polystyrene has 133.7 J/K [@gaur1982styrene, page 323]. So growth from the pure liquid to the solid has
$$ \Delta S = \qty{133.7}{} - \qty{237.6}{} = \qty{-103.9}{}\ \text{J/(mol K)}. $$
A review of 2024 uses $-104$ J/(mol K) for styrene [@lohmann2024]. The two agree. The monomer loses almost half of its entropy.
:::

Is this number special for styrene? Do the same for three more monomers.

| Monomer | liquid, J/(mol K) | polymer, J/(mol K) | difference |
| ------------------------ | ------------ | ------------ | ------------ |
| styrene | 237.6 | 133.7 | −103.9 |
| methyl methacrylate | 266.2 | 146.3 | −119.9 |
| α-methylstyrene | 243.8 | 136.8 | −107.0 |
| isoprene | 229.3 | 130.4 | −98.9 |

The liquids are from the WebBook [@nistmonomers2026], and the polymers from three tables of one series [@gaur1982styrene, page 323] [@gaur1982acrylic, page 1073] [@gaur1983carbon, pages 42 and 58].

::: figure fig:cei-entropy-same {fig=m1-08-entropy-nearly-the-same width=1}
Heat and entropy of growth of four monomers, each drawn as a part of the value for styrene. The heats go from about a half to a little more than one. The entropies stay close together. Entropies measured; heats of the first three measured, and that of isoprene computed from its ceiling, 466 °C, and its entropy.
:::

The four molecules look different, and two of them have a benzene ring. Still, the four losses lie between 99 and 120. Why? Every free molecule has the same kinds of freedom to lose, whatever it looks like. It can move in three directions, and it can turn about three axes. That makes six. What happens *inside* the molecule changes much less when it joins. So the loss has much to do with the six and little to do with the groups.

::: pitfall pit:cei-glass-at-zero (A glass keeps some disorder)
The tables of the polymers start at 0 K with the value zero. For a perfect crystal this is right. Solid polystyrene is a glass, and a glass keeps some of its disorder even in the deepest cold. The true entropy of the polymer is therefore a little larger, and the true loss a little smaller, by a few J/(mol K). We have not added this, and neither do the tables.
:::

## Who wins? {#sec:cei-who-wins}

Now growth has two sides. It gives heat to the surroundings, which speaks for it. It takes freedom from the monomers, which speaks against it. The Gibbs energy puts both on one scale: $\Delta G = \Delta H - T\Delta S$.

::: example ex:cei-gibbs-of-one-step (One step at five temperatures)
Take $\Delta H = -70$ kJ/mol and $\Delta S = -104$ J/(mol K) for styrene, and treat both as fixed. What is $\Delta G$ at 25, 100, 200, 300 and 400 °C?

At 25 °C it is $-70 + 298.15 \times 0.104 = -70 + 31.0 = -39.0$ kJ/mol. The other four come in the same way:

| Temperature, °C | $-T\Delta S$, kJ/mol | $\Delta G$, kJ/mol |
| --- | --- | --- |
| 25 | 31.0 | −39.0 |
| 100 | 38.8 | −31.2 |
| 200 | 49.2 | −20.8 |
| 300 | 59.6 | −10.4 |
| 400 | 70.0 | 0.0 |

The heat stays the same in each row. What grows is the price of the lost freedom, by a little more than 1 kJ/mol for each 10 K. At 400 °C the two are equal.
:::

::: figure fig:cei-two-lines-cross {fig=m1-08-two-lines-cross width=1}
The two sides of growth for the numbers of styrene. The heat that is given off is a flat line. The price of the lost freedom, $T$ times the loss of entropy, climbs. Left of the crossing the chain grows, and right of it the chain opens. Computed from $-70$ kJ/mol and $-104$ J/(mol K).
:::

So warmth does not have to break a single strong bond to turn the tide. It makes freedom worth more. This is the same thing as with water: ice gives way at 0 °C, and not because heat has broken the water molecules, but because at this temperature the freedom of the liquid outweighs the heat that the crystal holds back (@der:why-turning-temperature, Chapter 4).

::: figure fig:cei-check-signs {fig=m1-08-check-sign-of-both width=1}
For the check question 2. Four kinds of change, by the signs of $\Delta H$ and $\Delta S$. The last column is for you.
:::

## More room, more freedom {#sec:cei-more-room}

One thing is missing. The −104 belongs to the *pure liquid*. In it, styrene has a concentration of 8.7 mol/L, because one litre weighs 909 g [@wikipediastyrene2026] and one mole weighs 104.15 g. Dilute it with a solvent, and each molecule has more room. More room is more freedom, so there is more to lose.

For a molecule that is spread thinly you know how much: with the gas constant $R$, 8.314 J/(mol K), the entropy goes up by $R\ln 2$ for each doubling of the room (P3, Chapter 5). If we use this rule all the way from the pure liquid, the entropy of growth at the concentration $[\mathrm{M}]$ is
$$ \Delta S_{[\mathrm{M}]} = \Delta S + R\,\ln\frac{[\mathrm{M}]}{c_\mathrm{pure}}. $$ {#eq:cei-entropy-and-room}
Here $\Delta S$ is the value for the pure liquid and $c_\mathrm{pure}$ is its concentration. For styrene at 1 mol/L the second term is $-8.314 \times \ln 8.7 = -18.0$. So the loss is 122 J/(mol K) in place of 104.

::: pitfall pit:cei-which-concentration (An entropy without its concentration)
Our source gives −104 J/(mol K) for styrene and puts it into a formula for 1 mol/L [@lohmann2024]. The two calorimeters of @ex:cei-entropy-from-two-tables say that this number belongs to the pure liquid. If you take it for 1 mol/L, the ceiling of styrene at 1 mol/L comes out 100 K too high, and that of the pure liquid 140 K. When you find an entropy of growth in a paper, look for the words "pure", "bulk" or "1 mol/L" beside it. If there are none, be careful.

This happens in print. A review of 2023 has 205 °C for methyl methacrylate at 1.0 mol/L and 296 °C for the pure liquid [@deng2023]. Our two calorimeters lead to 181 °C for the pure liquid (@ex:cei-three-ceilings), and a table has 198 °C. The 205 looks like a value for the pure liquid that got the wrong label. This is our guess from the numbers, for the review does not show its sum.
:::

@eq:cei-entropy-and-room is an estimate. It treats the monomers in a crowded liquid as if they did not notice each other. For a thin solution this is good. For a liquid with half monomer and half solvent it can be off by some J/(mol K), and it does not ask which solvent you took.

::: check chk:freedom-lost
1. Which freedom does a monomer lose when it joins a chain, and which does it keep?
2. In @fig:cei-check-signs, which row is the growth of polystyrene? Which row can go at no temperature?
3. Why does a benzene ring on the monomer change the entropy of growth so little?
4. You dilute a monomer from 1 to 0.1 mol/L. By how much does its entropy of growth change?
:::
