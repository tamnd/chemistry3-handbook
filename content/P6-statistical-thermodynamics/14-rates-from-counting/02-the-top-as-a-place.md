---
title: The top as a place
---

P4 drew a map of the energy for three atoms, with a valley, a pass and another valley (@sec:a-map-in-place-of-a-hill). We put a line on this map, across the way, at the top of the pass (@fig:top-map-line). Who crosses the line has reacted. Who has not crossed has not.

::: figure fig:top-map-line {fig=p6-14-map-with-a-line width=0.97}
The map of three hydrogen atoms in a row, from P4. The two distances are the axes, and the lines join places of equal energy. The bold line across the pass divides the start from the end. Computed; from the data of P4, Chapter 8.
:::

## A line is no bottle {#sec:top-no-bottle}

What is at the top? P4 calls it the transition state (@def:pas-pass). The word sounds like a substance, and it is not one. It is a *place on the map*. Molecules pass through it, as people pass a line on the ground (@fig:top-no-bottle).

How many are there at a given moment? Take a gas in which half of the molecules react in one hour. The rate constant is $\ln2/3600$ s $= 1.9\times10^{-4}$ 1/s. Say "at the top" means a strip of 10 pm, and the molecules cross it with 100 m/s. That takes $10^{-13}$ s. So the share at the top is $1.9\times10^{-4}\times10^{-13} = 1.9\times10^{-17}$. Of a whole mole these are about 12 million molecules. A tenth of a picosecond later they are gone, and others are there.

::: figure fig:top-no-bottle {fig=p6-14-a-line-is-no-bottle width=1}
Three moments, a tenth of a picosecond apart. There is always somebody near the line, and it is never the same molecule. A drawing.
:::

Nobody can fill them into a bottle. But one may count the *open states* of this place, and compare them with the open states of the valley. That is all we need.

## Count both sides {#sec:top-count-both}

Begin small, with invented numbers. A molecule sits in a valley with a ladder of levels. Let $q_\mathrm{A} = 20$: twenty states are open. At the top there is a ladder too, because the molecule can shake and turn while it crosses. It has $q^\ddagger = 2$ open states, counted from the lowest one there. This lowest one lies $10\,kT$ above the lowest one of the valley (@fig:top-two-ladders).

How full are the states at the top? In a balance all states belong to one crowd. The lowest state of the valley holds the share $1/20$ of the molecules. The lowest state of the top has the same, times $\mathrm{e}^{-10}$. There are two open states at the top. So

$$ p_0 = \frac{2}{20}\times\mathrm{e}^{-10} = \qty{0.1}{}\times\qty{4.5}{}\times10^{-5} = \qty{4.5}{}\times10^{-6}. $$

Now let the turnstile work: $k_\mathrm{r} = 6.2\times10^{12}\times4.5\times10^{-6} = 2.8\times10^7$ in a second. This is a rate constant, and we have made it by counting.

::: figure fig:top-two-ladders {fig=p6-14-valley-and-top-as-ladders width=1}
The open states in the valley and at the top, for the small example. Both ladders are counted from one floor. The lowest state of the top lies higher by $\Delta E_0^\ddagger$. Invented levels.
:::

One thing must not be counted twice. The top has a special motion: the one that goes over the line. It has no spring, and nothing pulls it back. We have already used it, because it *is* the traffic. So it does not appear in $q^\ddagger$ (@fig:top-missing-motion). For a molecule of $N$ atoms the valley has $3N$ motions, and the sum of the top has $3N - 1$.

::: figure fig:top-missing-motion {fig=p6-14-one-motion-is-missing width=1}
The motions of three atoms at the top. Flying, turning, bending and shaking go into $q^\ddagger$. The one that carries the middle atom over the line does not. It is the traffic.
:::

## Traffic, share, price {#sec:top-three-parts}

::: law law:top-rate (A rate from three counts) {lean="none: the traffic of the last section times the Boltzmann share of the states at the line; the assumptions stand in the law"}
Two molecules A and B of a gas react by going over one top. The states at the top are in balance with those of A and B, and everybody who crosses the line stays on the other side. Then the rate constant for one pair is

$$ k_\mathrm{r} = \frac{kT}{h}\;\frac{q^\ddagger}{q_\mathrm{A}\,q_\mathrm{B}}\;\mathrm{e}^{-\Delta E_0^\ddagger/(RT)}. $$ {#eq:top-rate}

Each $q$ is the sum for one unit of volume. $q^\ddagger$ has no motion over the line. $\Delta E_0^\ddagger$ is the distance between the lowest state of the top and those of A and B, for one mole.
:::

This is the formula of Henry Eyring, whose paper of 1935 P4 told you about [@eyring1935]. We do not derive it again from the map. We ask what each part *counts* (@fig:top-three-counts).

- **The traffic,** $kT/h$. It is one number for all substances. It says how many states pass a line in one second.
- **The share,** $q^\ddagger/(q_\mathrm{A}q_\mathrm{B})$. It says how many states the top has for each state of the valley. All that is *shape* is in it: sizes, masses, turns and shakes. For two partners it is a small volume.
- **The price,** $\mathrm{e}^{-\Delta E_0^\ddagger/(RT)}$. It is the Boltzmann factor of the hill. The hill is in it, and nothing else.

::: figure fig:top-three-counts {fig=p6-14-rate-from-three-counts width=1}
The rate constant as a product of three counts, with the numbers of the small example.
:::

::: example ex:top-recall-h3 (The three parts of H + H₂)
P4 computed the constant of $\ce{H + H2}$ at 300 K, factor by factor (@ex:pas-hydrogen). Sort its factors into our three parts.

| Part | Factors of P4 | Together |
| --- | --- | ---: |
| traffic | $kT/h$ | $6.25\times10^{12}$ 1/s |
| share | two ways 2; flying $1.86\times10^{-24}$ cm³; turning 5.7; shaking 1.03 | $2.2\times10^{-23}$ cm³ |
| price | $\mathrm{e}^{-36.8/2.494}$ | $3.9\times10^{-7}$ |

The product is $5.3\times10^{-17}$ cm³/s, as in P4.

*Look back.* The share is a volume with an edge of 0.28 nm. It is about the size of the three atoms themselves. That is no accident either, as the next section shows.
:::

::: figure fig:top-move-the-top {fig=p6-14-move-the-top width=1 interactive=move-the-top}
A valley and a top. In the moving figure you change the height of the top and the number of its open states, and read the rate constant. Doubling the states does as much as lowering the top by $0.69\,kT$.
:::

## The way back uses the same line {#sec:top-way-back}

The line has two sides. Those who come from the right cross the *same* states, with the same $kT/h$. Write @eq:top-rate for both directions and divide. The traffic goes out, and so does $q^\ddagger$. What is left has only the two valleys in it:

$$ \frac{k_\mathrm{r}(\text{forward})}{k_\mathrm{r}(\text{back})} = \frac{q_\mathrm{C}\,q_\mathrm{D}}{q_\mathrm{A}\,q_\mathrm{B}}\;\mathrm{e}^{-\Delta E_0/(RT)}. $$ {#eq:top-both-ways}

This is the equilibrium constant of Chapter 7 (@law:keq-ratio), for a reaction $\ce{A + B <=> C + D}$. The top does not appear in it. So a balance cannot tell you anything about the top, and no top can move a balance. @exr:top-forward-and-back lets you do the lines.

::: check chk:top-what-changes
A catalyst gives a reaction another way, with another top. Go through the lines of @fig:top-what-changes. Which of the quantities change, and which stay? Then answer: may a catalyst speed up only the way forward?
:::

::: figure fig:top-what-changes {fig=p6-14-check-what-changes width=1}
For the check question. Six quantities, and an empty box beside each one.
:::

The formula has three parts, and two of them you can compute without any chemistry. For real molecules the share is a long product. So we begin with the simplest top that there is: two balls that touch.
