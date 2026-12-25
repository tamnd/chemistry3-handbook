---
title: The ceiling
---

At 400 °C the growth of polystyrene comes to a stop. But "stop" is not the right picture. The living end still takes monomers, many in each second. It loses them again just as fast.

::: figure fig:cei-growth-against-reversal {fig=m1-08-growth-against-reversal width=1 interactive=growth-against-reversal}
One living end and its two streams. Units come in from the monomer around it, and units leave. How wide the arrows are shows which stream is stronger at three temperatures. Computed for $-70$ kJ/mol, $-104$ J/(mol K) and the pure liquid.
:::

## Forward and back {#sec:cei-forward-and-back}

::: derivation der:cei-balance (The monomer in balance with a living end) {lean="none: two rates that are set equal"}
A living chain with $n$ units takes a monomer or loses one:
$$ \mathrm{M}_n^{\bullet} + \mathrm{M} \rightleftharpoons \mathrm{M}_{n+1}^{\bullet}. $$
The step forward has the rate constant $k_\mathrm{p}$ and needs a monomer. So one chain takes $k_\mathrm{p}[\mathrm{M}]$ units in each second. The step back has the constant $k_\mathrm{dp}$ and needs nothing but the chain. One chain loses $k_\mathrm{dp}$ units in each second. The chain keeps its length when both are equal:
$$ k_\mathrm{p}\,[\mathrm{M}]_\mathrm{eq} = k_\mathrm{dp}, \qquad [\mathrm{M}]_\mathrm{eq} = \frac{k_\mathrm{dp}}{k_\mathrm{p}}. $$ {#eq:cei-balance}
The length $n$ is not in this result, and the number of chains is not in it either. Only the monomer counts.

Now the same balance with energies. Growth at the concentration $[\mathrm{M}]$ has $\Delta G = \Delta H - T\Delta S_{[\mathrm{M}]}$, with the entropy of @eq:cei-entropy-and-room. In balance $\Delta G$ is zero, and so
$$ \ln\frac{[\mathrm{M}]_\mathrm{eq}}{c_\mathrm{pure}} = \frac{\Delta H}{\const{R}T} - \frac{\Delta S}{\const{R}}. $$ {#eq:cei-monomer-left}
Two ways lead to the same concentration: one counts events in a second, and the other weighs heat against freedom.
:::

Think of water in a closed jar. Some of it is always in the air above it, and how much depends on the temperature and not on how much water there is. The monomer above a living chain is like this vapour. A little is always left. When it gets warmer, more is left.

::: example ex:cei-styrene-left (How much styrene is left?)
Living chains of polystyrene are in balance with their monomer. How much of it is free at 25, 100, 200, 300 and 395 °C?

At 100 °C, or 373.15 K, @eq:cei-monomer-left gives
$$ \ln\frac{[\mathrm{M}]_\mathrm{eq}}{c_\mathrm{pure}} = \frac{-70000}{8.314 \times 373.15} + \frac{104}{8.314} = -22.56 + 12.51 = -10.05, $$
and $\mathrm{e}^{-10.05} = 4.3 \times 10^{-5}$. Multiply by 8.7 mol/L for the concentration.

| Temperature, °C | part of the pure liquid | mol/L |
| --- | --- | --- |
| 25 | $1.5 \times 10^{-7}$ | $1.3 \times 10^{-6}$ |
| 100 | $4.3 \times 10^{-5}$ | $3.7 \times 10^{-4}$ |
| 200 | 0.0051 | 0.044 |
| 300 | 0.11 | 0.98 |
| 395 | 0.91 | 7.9 |

From the first row to the last the free monomer grows by nearly seven powers of ten.
:::

::: figure fig:cei-monomer-left {fig=m1-08-monomer-left width=1}
The monomer that is left in balance with living chains, for the numbers of styrene. The scale on the left goes in steps of ten. Computed from @eq:cei-monomer-left.
:::

## One temperature for one concentration {#sec:cei-one-temperature}

Read @fig:cei-monomer-left from the side. You have a solution with 1 mol/L of monomer. The line reaches this height at about 300 °C. Below this temperature 1 mol/L is more than the balance allows, so chains grow until enough monomer is used up. Above it 1 mol/L is less than the balance asks for. Then no long chain can grow, and every living chain opens.

::: definition def:cei-ceiling-temperature (Ceiling temperature) {lean="none: a definition, with nothing to prove"}
The **ceiling temperature** $T_\mathrm{c}$ of a monomer at the concentration $[\mathrm{M}]$ is the temperature at which the growth of a long chain and its reversal are in balance. Above it no long chains form from this monomer at this concentration.
:::

::: law law:cei-dainton-ivin (The ceiling temperature) {evidence=lab:cei-line-for-styrene lean="none: the balance of the derivation, solved for the temperature"}
With $\Delta H$ and $\Delta S$ for the growth from the pure liquid, which has the concentration $c_\mathrm{pure}$,
$$ T_\mathrm{c} = \frac{\Delta H}{\Delta S + \const{R}\,\ln([\mathrm{M}]/c_\mathrm{pure})}. $$ {#eq:cei-ceiling}
For the pure liquid the logarithm is zero, and $T_\mathrm{c} = \Delta H/\Delta S$. If the entropy is given for 1 mol/L, then 1 mol/L takes the place of $c_\mathrm{pure}$.
:::

The name is older than the reason. In the 1930s many people tried to join sulfur dioxide with olefins. Snow and Frey saw that this went only in the cold, and that it stopped at once when a certain temperature was reached. They called it the ceiling temperature, and they thought that some substance which stops chains was to blame. In the group of Frederick Dainton in Cambridge the same barrier turned up, whatever started the chains, but it moved with the concentration of the monomer. At a meeting Dainton proposed that growth can run backwards too, and wrote down the rate. In 1948 he and his student Kenneth Ivin printed the law [@lohmann2024]. (We read this story in a review and not in the old papers.)

::: example ex:cei-ceiling-moves (The ceiling comes down in a solvent)
At which temperature does the growth of polystyrene stop, in the pure liquid and at 1, 0.1 and 0.01 mol/L?

For the pure liquid $T_\mathrm{c} = 70000/104 = 673$ K, or 400 °C. For 1 mol/L we have found the entropy already, $-122.0$ J/(mol K). So $T_\mathrm{c} = 70000/122.0 = 574$ K, or 301 °C. Each further factor of ten takes away $8.314 \times 2.303 = 19.1$ J/(mol K) more.

| Concentration, mol/L | entropy, J/(mol K) | ceiling, °C |
| --- | --- | --- |
| 8.7 (pure) | −104.0 | 400 |
| 1 | −122.0 | 301 |
| 0.1 | −141.1 | 223 |
| 0.01 | −160.3 | 164 |

Here is the answer to the question at the beginning of the chapter. The solvent took no part in anything, and the ceiling came down.
:::

::: figure fig:cei-against-concentration {fig=m1-08-ceiling-against-concentration width=1}
The ceiling temperature for the numbers of styrene against the concentration of the monomer. Each step on the lower scale is a factor of ten. Under the line chains can grow, and over it they open. Computed from @eq:cei-ceiling.
:::

So a ceiling temperature without its concentration is half a number. The same review quotes a sharp sentence by Ivin: "one should never speak of the $T_\mathrm{c}$ of a polymer: this has no thermodynamic meaning" [@lohmann2024]. The ceiling belongs to a monomer, at a named concentration, in a named solvent and under a named pressure. In this book, "the ceiling of styrene" with nothing else beside it means the pure liquid.

## A straight line {#sec:cei-a-straight-line}

@eq:cei-monomer-left has the form of a line. Put $1/T$ on the axis below and $\ln([\mathrm{M}]_\mathrm{eq}/c_\mathrm{pure})$ on the axis at the side. The slope is $\Delta H/\const{R}$, and the line meets the side axis at $-\Delta S/\const{R}$. You have seen such a line for equilibrium constants (@der:far-van-t-hoff in P2, Chapter 5).

::: figure fig:cei-line {fig=m1-08-dainton-ivin-line width=1}
The logarithm of the monomer that is left against $1/T$, for the numbers of styrene. It falls when it gets colder, to the right. Where it reaches zero, the pure liquid is at its ceiling. Computed from @eq:cei-monomer-left.
:::

This is how the two numbers are found when no calorimeter is at hand. Keep living chains at five temperatures, measure the free monomer each time, and draw the line.

::: figure fig:cei-heat-until {fig=m1-08-heat-until-it-lets-go width=1 interactive=heat-until-it-lets-go}
Ten units and one living end in the pure liquid at five temperatures, with the numbers of styrene. The open balls are free monomer. The count at 300 and at 350 °C follows the balance, and at 25 °C and at 200 °C not one unit of ten is free. Computed. The size of the drawing is much too small for a real mean.
:::

## When the signs are turned round {#sec:cei-a-floor}

Must growth always have a ceiling? Only if it gives off heat and costs freedom. Turn both signs round, and you get a *floor*: below it nothing grows, and above it chains form.

You have met one. Liquid sulfur is thin and yellow a little above its melting point. It consists of rings with eight atoms. At 159 °C it becomes brown and as stiff as cold honey, since the rings open and join to long chains (@mod:sul-ring-chain in I1, Chapter 10). To open the rings *costs* heat, 16.0 kJ for one mole of them. And a chain bends in more ways than a tight ring, so here the entropy goes up, by 37.0 J/(mol K).

::: figure fig:cei-floor {fig=m1-08-a-floor-in-place-of-a-ceiling width=1}
A ceiling and a floor. Left, the numbers of styrene: $\Delta G$ is negative when it is cold. Right, those of sulfur: $\Delta G$ is negative when it is hot. Below the zero line chains grow. Computed from the two pairs of numbers.
:::

Rings that are neither strained nor crowded can behave like this [@deng2023]. Chapter 12 is about rings that open.

::: check chk:the-ceiling
1. What do the two rate constants of @eq:cei-balance count, and why has only one of them the monomer beside it?
2. Read @fig:cei-check-read. At which temperature do chains in a solution of 0.1 mol/L of this monomer begin to open?
3. A paper says: "The ceiling temperature of this polymer is 90 °C." Name two things that are missing or wrong.
4. A reaction with $\Delta H > 0$ and $\Delta S < 0$: has it a ceiling, a floor or neither?
:::

::: figure fig:cei-check-read {fig=m1-08-check-read-the-ceiling width=0.85}
For the check question 2. An invented monomer: its free concentration in balance with living chains. Computed from an invented heat and entropy.
:::
