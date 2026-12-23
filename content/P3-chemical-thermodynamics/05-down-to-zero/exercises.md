---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture, or numbers from somebody else. Three stars can take an evening, and each of them has a hint in the solutions. A pencil and a pocket calculator are enough for all of them. No problem asks you to cool or to heat anything.

These values serve for the whole page. $R = 8.314$ J/(mol K). $S^\circ$ at 25 °C in J/(mol K): $\ce{N2(g)}$ 191.61, $\ce{H2(g)}$ 130.68, $\ce{O2(g)}$ 205.15, $\ce{CO(g)}$ 197.66, $\ce{CO2(g)}$ 213.79, $\ce{H2O(l)}$ 69.95, $\ce{H2O(g)}$ 188.84, graphite 5.74.

## First steps

::: exercise exr:low-ammonia-boils {level=1 kind=computation}
Liquid ammonia boils at 239.8 K under the pressure of the air and takes 23.33 kJ/mol.

1. How large is the jump of its entropy?
2. What would the rule of Trouton give, with 85 J/(mol K), for the heat?
3. Which property of the molecule do you see in the difference?
:::

::: exercise exr:low-rank {level=1 kind=context}
Put these five into a row by their entropy for one mole at 25 °C, without a table. They are a diamond, the helium of a balloon, liquid water, the sugar of a sugar bowl, and the carbon dioxide that you breathe out. Give one reason for each neighbour in your row. Look at @fig:low-entropy-table and @fig:low-size if you get stuck.
:::

::: exercise exr:low-two-solids {level=1 kind=data views=true}
@fig:low-problem-solids has $C_p/T$ of two solids, with squares.

1. Which one has the larger entropy at 200 K? Decide with your eyes first.
2. Count the squares for both and give the two entropies.
3. Draw by hand how $S$ grows with $T$ for both solids, in one picture. Where do the two curves have the same slope?
:::

::: figure fig:low-problem-solids {fig=p3-05-problem-two-solids width=0.9}
For @exr:low-two-solids. Two invented solids. One square is 20 K wide and 0.1 J/(mol K²) high.
:::

## Two ideas

::: exercise exr:low-ice-strips {level=2 kind=data}
Here is the heat capacity of ice in J/(mol K), from the formula of [@feistel2006].

| $T$, K | $C_p$ | $T$, K | $C_p$ | $T$, K | $C_p$ |
| --- | --- | --- | --- | --- | --- |
| 10 | 0.267 | 100 | 15.75 | 200 | 28.25 |
| 20 | 2.007 | 120 | 18.40 | 220 | 30.81 |
| 40 | 6.087 | 140 | 20.88 | 240 | 33.40 |
| 60 | 9.594 | 160 | 23.30 | 260 | 36.03 |
| 80 | 12.817 | 180 | 25.75 | 273 | 37.75 |

1. Use the rule of one third up to 10 K. Then take strips of 20 K with the values at 20 K, 40 K and so on in their middles, up to 270 K. Add a last strip up to 273.15 K. How large is the entropy of ice there?
2. Melting takes 6007 J/mol. Warming the water to 25 °C adds 6.60 J/(mol K). Where do you arrive?
3. The table has 69.95 for water. What is the gap, and whose is it?
:::

::: exercise exr:low-power {level=2 kind=derivation}
Near zero a crystal of flat layers can have $C_p = aT^2$, and the electrons of a metal give $C_p = \gamma T$. Let $C_p = aT^n$ with any $n$ larger than zero. How large is the entropy as a part of $C_p$? Check your answer with $n = 3$. What goes wrong at $n = 0$, and which old rule for solids is that?
:::

::: exercise exr:low-three-reactions {level=2 kind=computation}
First guess the sign of $\Delta S^\circ$ at 25 °C, and only then compute it.

1. $\ce{2CO(g) + O2(g) -> 2CO2(g)}$
2. $\ce{C(s) + O2(g) -> CO2(g)}$, with graphite
3. $\ce{H2O(l) -> H2O(g)}$

For which reaction is $\Delta G$ nearly the same at all temperatures?
:::

::: exercise exr:low-coins {level=2 kind=estimation}
Someone empties a jar with 1000 coins on the floor. Each coin shows one of its two sides.

1. How large is $k_\mathrm{B}\ln W$ for the pattern of the sides?
2. A grain of sugar of 0.1 mg has an entropy of about $\qty{1e-4}{J/K}$. How many coins would you need for the same number?
3. When does a crystal of molecules with two ends have more entropy than your floor, and why?
:::

::: exercise exr:low-sulfur {level=2 kind=context}
Sulfur has two crystals. The rhombic one is stable below 95.2 °C, the monoclinic one above it. If you cool the monoclinic one fast, it stays as it is, even near 0 K. At the change, 368.3 K, one mole takes 401 J.

A table has for 368.3 K the sums from zero: rhombic 37.01 J/(mol K), monoclinic 38.10 J/(mol K) [@robie1995].

1. Draw the round trip for sulfur, as in @fig:low-round-trip, with the change at 368.3 K. Does it close?
2. Somebody suggests another test: warm the rhombic crystal from zero to 25 °C, burn it, and do the same with the monoclinic one. What does this test, the first law or the third?
3. Why is it lucky for this test that the monoclinic crystal is slow?
:::

::: exercise exr:low-co-judge {level=2 kind=context}
A pupil writes: "Solid carbon monoxide keeps 4.6 J/(mol K) at zero. A free choice of two ways would give 5.76. So the measurement is wrong by 20 percent, or the third law is only 80 percent true."

Write a reply with three points: what the 4.6 says, why it may be smaller than 5.76, and what one would find for carbon monoxide if it were *larger* than 5.76.
:::

::: exercise exr:low-glass-of-water {level=2 kind=context}
A glass holds 300 mL of water at 25 °C, with a density of 0.997 g/mL.

1. How large is its entropy?
2. By how much does it grow if the water gets 1 K warmer?
3. Someone puts the glass into a refrigerator, and its entropy falls. Does this break the second law?
4. How much of the entropy in 1 is the rest of the ice?
:::

## Three stars

::: exercise exr:low-metal {level=3 kind=derivation}
A metal has $C_p = \gamma T + aT^3$ near zero.

1. Derive its entropy.
2. Copper has 0.743 mJ/(mol K) at 1 K and 1.77 mJ/(mol K) at 2 K [@nsrds1968]. Find $\gamma$ and $a$.
3. Which heat capacity do you expect at 4 K? The table has 5.82 mJ/(mol K).
4. Below which temperature do the electrons have more than half of the *heat capacity*, and below which one more than half of the *entropy*?
:::

::: exercise exr:low-one-percent {level=3 kind=data}
How sure is the 167.59 of benzoic acid? Look at three errors. Use the values of $S$ from @fig:low-strips where you need them.

1. All heat capacities are one percent too large, because the heater was read wrong.
2. Only the values below 45 K are one percent too large.
3. The thermometer shows 0.1 K too much, everywhere. Then every heat is right and every division is wrong. Show that the sum loses about $\delta \int C_p/T^2\,\mathrm{d}T$ with $\delta = 0.1$ K, and estimate it. Divide the area of each strip of @fig:low-strips, from the second one on, by the temperature in its middle. For the part from 15 K to 30 K take 8.9 J/(mol K) at 22 K, and leave out the part below 15 K.

Which of the three is the worst? In which part of the temperature do you have to be careful for each of them?
:::

::: exercise exr:low-hot-end {level=3 kind=derivation views=true}
@fig:low-problem-back has the entropy of an invented substance against the temperature.

1. How do you get $C_p$ from this curve? Write the formula.
2. Read $C_p$ at 100 K and at 250 K with a ruler as the tangent.
3. Draw by hand how $C_p$ goes with $T$ over the whole range. What do you do at 200 K?
4. Can you see on this curve whether the substance keeps a rest at zero?
:::

::: figure fig:low-problem-back {fig=p3-05-problem-hot-end width=0.9}
For @exr:low-hot-end. The entropy of one mole. Two tangents are drawn to help you.
:::

::: exercise exr:low-steps {level=3 kind=derivation}
Each pair of steps in @fig:low-steps halves the temperature. Start at 1 K.

1. Which temperature do you have after $n$ pairs? How many pairs do you need to get below one millionth of a kelvin?
2. Suppose that each pair needs one hour. When do you reach 0 K?
3. Now suppose that a pair needs only half as long as the one before. Then all pairs together need two hours. Have you reached 0 K now? What must happen to the heat that leaves the salt in each step?
4. Draw the two curves so that the law is broken, with the curve in the strong field lower at 0 K. Show in the drawing how you would get to zero.
:::

::: exercise exr:low-gibbs-slope {level=3 kind=computation}
For $\ce{CO(g) + H2O(g) -> CO2(g) + H2(g)}$ the Gibbs energy is −13.07 kJ/mol at 700 K, −6.25 kJ/mol at 900 K, and 0.11 kJ/mol at 1100 K [@janaf1998].

1. Find $\Delta S$ in the middle of each step.
2. Compute $\Delta S^\circ$ at 25 °C from the table on this page. Compare.
3. For ammonia the entropy change went from −198 to −227 between 25 °C and 413 °C. Here it changes much less, over a longer way. Which rule about the number of molecules do you see?
:::

::: exercise exr:low-glass-law {level=3 kind=derivation}
@fig:low-problem-glass has the heat capacity of one invented substance, once as a crystal and liquid and once as a glass. The crystal melts at 200 K and takes 8.00 kJ/mol. The liquid can be cooled below 200 K without freezing. Between 140 K and 200 K its heat capacity is 60 J/(mol K) larger than the one of the crystal. At 140 K it gets stiff, and below that the glass has the same heat capacity as the crystal.

1. How much more entropy than the crystal does the liquid have at 200 K, at 140 K, and as a glass at 0 K?
2. Why does this not break the third law?
3. Suppose that the liquid did not get stiff at 140 K. At which temperature would it have the same entropy as the crystal? Why is that odd?
:::

::: figure fig:low-problem-glass {fig=p3-05-problem-glass width=0.9}
For @exr:low-glass-law. The heat capacity of an invented substance. Full line: crystal, then liquid. Dashed: the liquid that was cooled too fast.
:::
