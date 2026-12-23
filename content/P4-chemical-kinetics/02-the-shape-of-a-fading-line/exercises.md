---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. Numbers without a source are made up.

## First steps

::: exercise exr:fad-two-halves {level=1 kind=computation}
Three substances fade. Here are their first two half-lives. What is the order of each? Which one comes to an end?

- *(a)* 12.0 min and 24.0 min.
- *(b)* 30.0 s and 21.2 s.
- *(c)* 5.0 h and 5.1 h, each good to 3 percent.
:::

::: exercise exr:fad-read-the-unit {level=1 kind=derivation}
A table has these four constants, and somebody forgot the rate laws: $\qty{3.1e-4}{1/s}$; 0.52 L/(mol s); 0.20 $\mathrm{L^{1/2}\,mol^{-1/2}\,s^{-1}}$; $\qty{4.0e-6}{mol/(L s)}$. Give the order of each. Then show, from the units alone, that $k\,c_0^{n-1}\,t_{1/2}$ has no unit for any $n$.
:::

::: exercise exr:fad-down-to-one-percent {level=1 kind=computation}
Three substances have a half-life of 10 minutes at the same start, and the orders 0, 1 and 2. When is one percent left of each? Guess first which number is larger, the ratio of the last two or the ratio of the first two.
:::

::: exercise exr:fad-excess-of-eight {level=1 kind=estimation}
A has 0.0025 mol/L and B has 0.020 mol/L. You read $k'$ from the line of $\ln[\ce{A}]$, over the first 75 percent, and divide it by $[\ce{B}]_0$. By how much is your $k$ wrong, and in which direction? Your readings are good to 2 percent. Is this excess enough? What does one line of arithmetic change?
:::

::: exercise exr:fad-half-empty-tank {level=1 kind=context}
A tall tank with a hole at its foot runs empty in 24 minutes. When is half of the height left? When is a quarter left? Someone reads "half" after 7 minutes and says: "So it will be empty in 14." What did this person believe about the order?
:::

## Two ideas at once

::: exercise exr:fad-three-halves {level=2 kind=data views=true}
This much was left in a run.

| Time, min | 0 | 5 | 10 | 15 | 20 | 30 | 40 | 50 | 60 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $c$, mol/L | 0.1000 | 0.0686 | 0.0500 | 0.0380 | 0.0299 | 0.0199 | 0.0142 | 0.0106 | 0.0082 |

Read two half-lives from the table and find the order. Then change the view: draw $c$ and the power of $c$ that your order asks for, one graph under the other. Is the second one straight? Find $k$ with its unit. Last, say in one sentence what the third half-life will be, and test it on the table.
:::

::: exercise exr:fad-full-enzyme {level=2 kind=context}
A busy enzyme takes a substance apart with $r_\mathrm{max}$ = 4 units per hour and $K_\mathrm{M}$ = 4 units. (Invented units, and no real substance.) How long does it take to halve the substance from 40 units, from 20 and from 2? What is the order at each start? Someone knows only the number for 2 units and calls it "the half-life". What goes wrong when the start is 40? Use @fig:fad-problem-high-start.
:::

::: figure fig:fad-problem-high-start {fig=p4-02-problem-high-start width=0.9}
For @exr:fad-full-enzyme. The substance with the same enzyme from three starts.
:::

::: exercise exr:fad-a-foot {level=2 kind=computation}
Little A and much B gave these constants: 0.0042, 0.0074 and 0.0138 1/s at 0.050, 0.100 and 0.200 mol/L of B. Find what A does without B, and find the true constant of the way with B. Which part of A takes each way at 0.050 mol/L of B? Someone had measured only at 0.100 mol/L and divided. How wrong was that?
:::

::: exercise exr:fad-went-home-early {level=2 kind=context}
A report says: "The run was followed to 40 percent. The plot of $\ln c$ is straight, so the order is one. The readings are good to 2 percent." Use the table of @ex:fad-how-far and @fig:fad-how-far-to-follow. Which orders can the report not rule out? The authors still have the flask, but no more time than two half-lives. What would you tell them to read?
:::

::: exercise exr:fad-one-and-a-half {level=2 kind=computation}
A with 0.020 and B with 0.030 mol/L react one for one, with $k$ = 0.50 L/(mol s). When has half of A gone? When have 90 percent gone? Compare with the time that a true excess, $k' = k[\ce{B}]_0$, would need for each. Why is the second one so much worse?
:::

::: exercise exr:fad-four-mixtures {level=2 kind=data}
Four mixtures, four initial rates.

| Mixture | $[\ce{A}]$, mol/L | $[\ce{B}]$, mol/L | $r_0$, mol/(L s) |
| --- | --- | --- | --- |
| 1 | 0.010 | 0.010 | $\qty{2.0e-4}{}$ |
| 2 | 0.020 | 0.010 | $\qty{4.1e-4}{}$ |
| 3 | 0.010 | 0.040 | $\qty{3.9e-4}{}$ |
| 4 | 0.020 | 0.040 | $\qty{8.1e-4}{}$ |

Find both orders, $k$ and its unit. Each rate is good to 5 percent. How sure is each order? Why did somebody choose 0.040 for B and not 0.020? The equation is $\ce{A + B -> P}$. What does this say about the way that the molecules take?
:::

::: exercise exr:fad-water-clock {level=2 kind=derivation}
A straight tank with a hole is 20 cm high and runs empty in 20 minutes. Compute the height every 2 minutes. How far apart are the marks at the top, and how far at the bottom? People once built vessels in which the level falls by the same distance in each minute. Let the vessel have the radius $R$ at the height $h$. Show that $R$ must grow like $h^{1/4}$. Draw the vessel.
:::

## A long evening

::: exercise exr:fad-quarters-and-tenths {level=3 kind=derivation views=true}
You do not have to use halves. Let $t_1$ be the time from 1 to the part $f$, and $t_2$ the time from $f$ to $f^2$. Show that $t_2/t_1 = f^{1-n}$. Test it with $f = \tfrac{1}{2}$. Then draw the ratio against the order for $f = \tfrac{3}{4}$, $\tfrac{1}{2}$ and $\tfrac{1}{10}$ in one graph. Each time is good to 3 percent. Which $f$ gives the best order? Which $f$ would you really use, if your signal cannot be read below 10 percent?
:::

::: exercise exr:fad-order-that-moves {level=3 kind=data}
A gas breaks up on a hot metal. Its rate was measured at six pressures.

| Pressure, kPa | 20 | 10 | 5 | 2.5 | 1.25 | 0.625 |
| --- | --- | --- | --- | --- | --- | --- |
| Rate, kPa/min | 5.00 | 4.29 | 3.33 | 2.31 | 1.43 | 0.81 |

Find the order between each two neighbours. What happens to it? One of your friends takes the six points, lays one line through their logarithms, and reports "order 0.53". Say what is wrong with this. Find a law with two constants that fits, and the constants. (@fig:fad-problem-order-that-moves helps. One over the rate against one over the pressure is a good view.)
:::

::: figure fig:fad-problem-order-that-moves {fig=p4-02-problem-order-that-moves width=0.8}
For @exr:fad-order-that-moves. The six rates on two axes with logarithms, and the single line of the friend.
:::

::: exercise exr:fad-next-cold-run {level=3 kind=context}
At 6 °C the dye of @sec:fad-dye has only two constants: 0.147 per minute at 0.016 mol/L of hydroxide and 0.189 at 0.024 [@salahudeen2020]. Lay a line and a power through the two. Compute what each law says at 0.002, 0.004, 0.008, 0.048 and 0.08 mol/L. You may ask for two more runs. A run is good to 2 percent, a reading comes every 30 seconds, and you want at least five readings in the first half-life. The excess must be large enough for an error under 1 percent. Which two do you choose, and what will you say for each outcome?
:::
