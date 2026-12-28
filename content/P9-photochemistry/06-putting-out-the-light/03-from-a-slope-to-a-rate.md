---
title: From a Slope to a Rate
---

Chloride puts out quinine with 100 L/mol. Helium stops acetone at 302 nm with 142 L/mol. Is helium the better thief?

You cannot say it. The slope mixes two things.

## How often, and for how long {#sec:qch-how-often}

By @law:qch-stern-volmer the slope is $K_\mathrm{SV} = k_\mathrm{q}\tau_0$. The first factor says how quickly the partner finds and robs a molecule. The second one says how long the molecule stands there with its purse open.

::: figure fig:qch-product {fig=p9-06-slope-is-a-product width=1}
Three invented pairs with the same slope of 100 L/mol. In the first the molecule lives long and the partner is slow. In the last one the molecule lives for 1 ns only, and the partner would have to be faster than a liquid allows. In each column a factor of ten adds the same piece to a bar.
:::

A molecule that lives ten times as long loses as much light to a partner that is ten times as slow. The glow is the same in all three cases, and the chemistry is not. So the slope by itself says little about the partner. *Measure the lifetime too, and divide.*

$$ k_\mathrm{q} = \frac{K_\mathrm{SV}}{\tau_0} $$ {#eq:qch-rate-from-slope}

For acetone in helium we stop here. The archive that we opened has no lifetime of the excited molecule. So we have the slope and no rate, and we say so.

::: example ex:qch-salt-and-quinine (How many meetings count?)
*The question.* A line for quinine in water with chloride has the slope 100 L/mol. The lifetime without salt is 19.3 ns. How large is $k_\mathrm{q}$? How many of the meetings end with a theft?

*Guess first.* In water two small molecules meet with about $7 \times 10^{9}$ L/(mol s) (@ex:cro-limit-in-water). No collision can be quicker than that. So the answer should be below it.

*Work.* By @eq:qch-rate-from-slope

$$ k_\mathrm{q} = \frac{100\ \mathrm{L/mol}}{\qty{19.3}{} \times 10^{-9}\ \mathrm{s}} = \qty{5.2}{} \times 10^{9}\ \mathrm{L/(mol\,s)} . $$

The limit from @eq:cro-limit is $7.4 \times 10^{9}$ L/(mol s). The ratio is $5.2/7.4 = 0.70$.

*Look back.* If you take the formula at its word, seven of ten meetings end the glow. Chloride is a good thief. It misses three times in ten.
:::

But should we take the formula at its word? It is for two neutral balls of one size. Quinine in strong acid carries two positive charges (@fig:glw-quinine), and chloride carries a negative one. They pull at each other, and so they meet more often than two neutral partners. For ions that touch at 0.5 nm, @law:cro-charge-factor gives a factor of 1.9 for one charge on each side and of 3.0 for two charges against one. Then the limit is $1.4 \times 10^{10}$ or $2.2 \times 10^{10}$, and the share of the meetings that count falls to 0.37 or 0.23. The acid holds other ions too, and they make the pull weaker. So the honest answer is a range. *Between a quarter and seven tenths of the meetings count, and the partner is close to the best that a liquid allows.*

## The walk of a partner {#sec:qch-the-walk}

How can an ion find a molecule within 19 ns? That sounds like no time at all. Let us see how far it comes.

::: example ex:qch-how-far-in-19-ns (How far in 19 nanoseconds?)
*The question.* A small ion in water has a diffusion coefficient of about $D = 2 \times 10^{-9}\ \mathrm{m^2/s}$. (We choose a round number near that of oxygen.) How far does it get in one lifetime of quinine? And how far apart are the ions at 10 mmol/L?

*Work.* A random walk typically ends $\sqrt{6Dt}$ away from its start:

$$ \sqrt{6 \times (2 \times 10^{-9}\ \mathrm{m^2/s})(\qty{19.3}{} \times 10^{-9}\ \mathrm{s})} = \qty{1.5}{} \times 10^{-8}\ \mathrm{m} = 15\ \mathrm{nm} . $$

At 10 mmol/L there are 10 mol in a cubic metre, that is $6.0 \times 10^{24}$ ions. Each one has a cube of $1.66 \times 10^{-25}\ \mathrm{m^3}$ for itself, with an edge of 5.5 nm.

*Look back.* In one lifetime an ion walks about three times as far as the next ion is away. So a meeting is no lucky chance. It is what one should expect, about once in a lifetime.
:::

::: figure fig:qch-walk {fig=p9-06-partner-on-its-way width=1}
One simulated random walk of a partner in 19.3 ns, with $D = 2 \times 10^{-9}\ \mathrm{m^2/s}$. The dashed circle has a radius of 15 nm. The squares stand 5.5 nm apart in the mean, as at 10 mmol/L. A flat picture of a walk in space.
:::

A partner has to come in time. This is why a short life protects. Take a small dye that lives for 2.6 ns, as long as the green protein of @ex:jab-two-proteins. A partner at the limit of water, with 10 mmol/L, would have $K_\mathrm{SV} = 7.4 \times 10^{9} \times 2.6 \times 10^{-9} = 19$ L/mol, and it would take only 16 percent of the light. A molecule that glows for a microsecond would lose 99 percent to the same partner. *Long-lived light is easy to steal.*

This is not only a sum on paper. Pyrene in toluene glows for 332 ns when no air is in the liquid. When air is let in, its yield falls to a seventeenth [@li2025pyrene]. Relatives of pyrene that live for 20 to 40 ns lose only a half or two thirds in the same air. You cannot see oxygen in a liquid. But the glow can.

## The limit as a policeman {#sec:qch-the-limit}

Now put some rates on one line.

::: figure fig:qch-limit {fig=p9-06-under-the-speed-limit width=1}
Rate constants of quenching, where each step is a factor of ten. The bar is the usual range by a maker of instruments [@tonet2024]. The dots are chloride with quinine in water [@gutow2005] and oxygen with pyrene in toluene [@li2025pyrene]. The dashed lines are the limits of @eq:cro-limit for water and hexane at 25 °C, computed.
:::

Most good partners stand between $10^{9}$ and $10^{10}$ L/(mol s). Oxygen with pyrene stands at $3 \times 10^{10}$. This is above the line for hexane, the thinnest liquid in the figure. Is it a mistake? No. The short formula is for balls of one size, and oxygen is a small and quick molecule beside pyrene (@sec:cro-real).

But a factor of ten above the limit is another matter. No swimmer comes that quickly. If your slope and your lifetime give $10^{12}$ L/(mol s), one of three things has happened. A number or a unit is wrong. Or the partner need not swim to the molecule, because it works from a distance. (The next chapter has such partners.) Or the partner *was there already when the light came*.

The last case is the most common one, and it has its own section.

::: check chk:qch-faster-than-allowed
@fig:qch-check-faster shows lines for two invented dyes in water at 25 °C. Dye A has a lifetime of 20 ns, dye B one of 2 ns.

1. Compute $k_\mathrm{q}$ for both.
2. Which of the two numbers cannot come from collisions? Why?
3. The partner is the same in both glasses. Is it therefore the better thief for the dye with the steeper line?
:::

::: figure fig:qch-check-faster {fig=p9-06-check-faster-than-allowed width=0.9}
For @chk:qch-faster-than-allowed. The points are invented.
:::
