---
title: Two limits
---

You have two solids and know the modulus of each. How stiff is the pair? Without a drawing nobody can tell. But there are two arrangements that are so simple that we can compute them, and everything else lies between them.

## The same stretch {#sec:ply-same-stretch}

::: figure fig:ply-side-or-row {fig=m3-12-side-by-side-or-in-a-row width=1 interactive=ply-side-or-row}
The same two solids, half and half, and the same pull. On the left they lie side by side and must stretch alike. On the right they lie in a row and feel the same stress. On the website you choose how much stiffer the grey partner is.
:::

*Side by side.* Both partners reach from one end to the other. They are joined, so they must get longer by the same amount. The stiff one needs a large stress for this, the soft one a small stress. So the stiff one carries nearly everything.

*In a row.* The pull goes through one partner and then through the other. Now the *stress* is the same in both. The soft one stretches a lot, the stiff one hardly at all, and the whole length changes as the soft one does.

*Read the numbers.* With a partner that is ten times stiffer, the pair side by side has 5.5 times the modulus of the soft one. In a row it has 1.8 times. Make the stiff partner a hundred times stiffer, and even a million times. In a row the pair never gets beyond the factor 2. Half of the length is still soft, and that half gives the stretch.

::: law law:ply-mixtures (Rule of mixtures) {lean="none: a model of two joined solids, derived below"}
By the **rule of mixtures** two joined solids with the moduli $E_\mathrm{f}$ and $E_\mathrm{m}$ and the share $V_\mathrm{f}$ of the volume for the first have
$$ E_\parallel = V_\mathrm{f}E_\mathrm{f} + (1 - V_\mathrm{f})E_\mathrm{m} $$ {#eq:ply-along}
when both have the same strain, and
$$ \frac{1}{E_\perp} = \frac{V_\mathrm{f}}{E_\mathrm{f}} + \frac{1 - V_\mathrm{f}}{E_\mathrm{m}} $$ {#eq:ply-across}
when both have the same stress. The first is the upper limit of the modulus and the second one the lower limit.
:::

::: derivation der:ply-mixtures (Two sketches are enough)
*Side by side.* Take a bar with the area $A$. The filler has the part $V_\mathrm{f}A$ of it. Both have the strain $\varepsilon$, so the stresses are $E_\mathrm{f}\varepsilon$ and $E_\mathrm{m}\varepsilon$. The forces add up:
$$ F = V_\mathrm{f}A\,E_\mathrm{f}\varepsilon + (1 - V_\mathrm{f})A\,E_\mathrm{m}\varepsilon . $$
Divide by $A\varepsilon$, and you have $E_\parallel$.

*In a row.* This time the length is shared, and the stress $\sigma$ is the same everywhere. What adds up is the stretch. This derivation is yours: @exr:ply-equal-pull.
:::

The book with this law in it says "upper and lower bound" for the two [@wikipediaruleofmixtures2026]. Our sketches do not prove that nothing lies outside. But look at what they say. No arrangement can do better than let the stiff partner reach straight through, and none can do worse than put the soft one across the whole way.

One thing is left out. When a bar is pulled, it also gets thinner, and two partners do not agree on how much. Side by side this changes the result by a few percent at most. In a row it can do more: the stiff partner does not let the soft one get thinner, and this makes the pair stiffer than the sketch says. So measured values often lie a little above the lower limit.

## Threads all in one direction {#sec:ply-one-direction}

Both arrangements live in one piece. Take threads in a resin that all lie in one direction. *Along* the threads the partners lie side by side. *Across* them the pull goes through thread, resin, thread, resin. That is nearly the row.

::: example ex:ply-glass (Glass threads in resin)
*The question.* A part has 60 percent of its volume as glass threads with 68.2 GPa [@rodricks2022]. For the resin we choose 3.0 GPa. How stiff is it along and across?

*Along.* $0.60 \times 68.2 + 0.40 \times 3.0 = 40.9 + 1.2 = \qty{42.1}{GPa}$.

*Across.* $0.60/68.2 + 0.40/3.0 = 0.0088 + 0.1333 = \qty{0.1421}{GPa^{-1}}$, and one over this is 7.0 GPa.

*Look back.* A table of measured parts with 60 percent of glass threads gives 40 along and 8 across [@wikipediacompositematerial2026]. The first is five percent below our limit, and the second a little above the other limit. Two sums on a sheet of paper, and both numbers nearly hit. Look also at the two terms along the threads. The threads take $40.9/42.1$, so 97 percent of the load.
:::

::: example ex:ply-two-limits (Backwards, to the thread)
*The question.* A part with 70 percent of carbon threads has 181 GPa along them [@wikipediaspecificmodulus2026]. How stiff is the thread itself, and how stiff is the part across?

*The thread.* Solve @eq:ply-along for it, with 3.0 GPa for the resin again: $E_\mathrm{f} = (181 - 0.30 \times 3.0)/0.70 = \qty{257}{GPa}$.

*Across.* $0.70/257 + 0.30/3.0 = \qty{0.1027}{GPa^{-1}}$, so 9.7 GPa.

*Look back.* The thread is stiffer than steel, and across the part is as stiff as a wooden board along its grain. Now make the thread twice as stiff. Along the part you get nearly twice as much. Across it changes from 9.7 to 9.9. *The soft partner decides there.* One thing in the sum is too simple. We gave the thread the same modulus in all directions, and a carbon thread is softer across.
:::

## Between two lines {#sec:ply-real-ones}

::: figure fig:ply-between {fig=m3-12-between-two-lines width=1 interactive=ply-between-two-lines}
Both limits against the share of threads, for glass threads in resin. The dots are the measured values of @ex:ply-glass. On the website you move the share and the modulus of the thread.
:::

*Read it.* The upper line is straight. The lower one hangs like a rope and stays low for a long time. In the middle the two are farthest apart. This is where one modulus "for the material" says least.

Most real pairs are neither side by side nor in a row. A bone, a chipboard, a cloth in resin: their partners are mixed, woven or cut short. Then the measured value lies somewhere between, and *its place tells how the partners lie*.

::: figure fig:ply-real-ones {fig=m3-12-real-ones-between width=1}
Five pairs. Each bar goes from the lower to the upper limit, and the dot is the measured value. The axis has powers of ten. Data: [@wikipediacompositematerial2026; @wikipediayoungsmodulus2026; @sui2018; @wikipediaspecificmodulus2026].
:::

::: example ex:ply-bone (Where does a bone lie?)
*The question.* The mineral takes 40 percent of the room (@ex:ply-share). As its modulus we take that of enamel, 83 GPa [@wikipediaspecificmodulus2026]. Threads of collagen have about 0.3 GPa [@sui2018]. A bone has 14 GPa [@wikipediayoungsmodulus2026]. What does this say?

*Upper limit.* $0.40 \times 83 + 0.60 \times 0.3 = \qty{33.4}{GPa}$.

*Lower limit.* $1/(0.40/83 + 0.60/0.3) = \qty{0.50}{GPa}$.

*Look back.* The two are a factor of 67 apart, and the bone lies in the upper half of this range on our axis. So the mineral does not lie in the bone like stones in a jelly. It must reach far along the pull, plate behind plate, with only short ways through the soft partner. One number says this, without any microscope. The inputs are rough: enamel is not pure mineral, and we counted all that is not mineral as protein.
:::

*And the strength?* There is no such law for it. The modulus asks all threads for their mean. The strength asks which thread breaks first, and what its neighbours do then. For that we need the face between the partners, and the crack.

::: figure fig:ply-check-place {fig=m3-12-check-place-the-point width=1}
Three measured points between the two limits of one pair, for the question below.
:::

::: check chk:ply-two-limits
1. @fig:ply-check-place shows three parts, A, B and C, of the same two solids with the same shares. One of them has long threads along the pull, one has threads across it, and one has short threads in all directions. Which is which?
2. In a row, half and half, the pair has at most twice the modulus of the soft partner. What is the factor when the soft partner takes only one tenth of the length?
3. Somebody mixes stiff grains into a soft rubber and hopes for the straight upper line. Why will it not come?
:::
