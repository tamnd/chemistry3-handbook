---
title: Fifteen Powers of Ten
---

The race of the last sections had one start line, the lowest rung of S₁. Who has brought the molecule there? And why does the race not begin higher up, where the photon has dropped it? The answer is a matter of time. So let us put real times on one long line.

::: figure fig:jab-fifteen {fig=p9-02-fifteen-powers width=1}
What happens after a photon, on a scale of powers of ten. Each dot is one published time of one real molecule, and the sources stand in the text. From left to right the line covers more than fifteen powers of ten.
:::

Read the line from the left. Each point has a molecule and a paper behind it, for "internal conversion takes a picosecond" is no fact about nature. One molecule does it in this time, and the next one in another.

- *About 1 fs.* One swing of the light. The photon is taken.
- *40 fs.* The complex of ruthenium has changed its spin [@bhasikuttan2002]. For most organic molecules this step takes nanoseconds or more. The heavy atom makes the difference, and Chapter 4 says how.
- *180 fs.* β-Carotene, the orange of carrots, goes from S₂ to S₁ without light [@shim2008].
- *5 to 9 ps.* β-Carotene goes from S₁ to S₀ in 9 ps, also without light, and the hot molecule cools in about 5 ps [@shim2008]. Chlorophyll in alcohol needs about 6 ps to cool [@liu2024chlorophyll].
- *2.6 ns.* The green protein glows, or it loses.
- *19.2 ns.* Quinine does the same.
- *650 ns.* The complex of ruthenium gives its red light.
- *2 s.* A flat organic molecule with many rings still glows in a solid at room temperature [@bhattacharjee2021]. This is an afterglow from T₁.

The carrot is worth a moment. Its orange substance takes blue light well. How much light can it give back? After 9 ps S₁ is empty. A glow with a usual $k_\mathrm{f}$ of $10^{8}\ \mathrm{s^{-1}}$ would get a share of $10^{8} \times 9 \times 10^{-12}$, about one in a thousand at the most.

## Down the stairs first {#sec:jab-stairs}

Look at the gap in the middle of @fig:jab-fifteen. On the left stand the events *inside* the ladder of excited states: down from S₂ to S₁, down the fine rungs. They take less than about ten picoseconds. On the right, a hundred times later at the least, stands the light of the usual dyes.

::: figure fig:jab-stairs {fig=p9-02-stairs-to-the-lowest width=1}
Two photons bring two equal molecules to different heights, one to S₂ and one to a high rung of S₁. Ten picoseconds later both sit on the same rung, the lowest of S₁. A drawing.
:::

So here is the rule of the whole volume. *Whatever the photon was, the molecule first falls to the lowest excited state, and the race begins there.* The energy above it is lost as heat, before light has a chance.

You can test the rule with the formula for shares. Let a molecule in S₂ have a strong glow of its own, $k_\mathrm{f} = 10^{9}\ \mathrm{s^{-1}}$. The state is empty after 180 fs. The share that glows from S₂ is

$$ \Phi = k_\mathrm{f}\,\tau = (10^{9}\ \mathrm{s^{-1}})(\qty{1.8}{} \times 10^{-13}\ \mathrm{s}) = \qty{1.8}{} \times 10^{-4} . $$

Two molecules of ten thousand manage it. The others have gone down the stairs. This is the reason behind [[kasha-rule>|Kasha's rule]], to which the next chapter belongs, together with a blue molecule that breaks it.

## Why does the last step take so long? {#sec:jab-gap}

From S₂ to S₁ a molecule needs a fraction of a picosecond. From S₁ to S₀ it may need nanoseconds, a thousand times longer or more. It is the same kind of step, the cloud pays the atoms. Why does it not go equally fast?

The gap is larger. Between S₂ and S₁ there is little energy to pay away, between S₁ and S₀ there is a lot. The atoms can take the energy only as shaking, in steps of the size that their bonds have. A large sum in small coins is hard to pay in one moment, and it becomes harder with each further coin.

This is no story only. In 2024 a group in Mainz measured it on dibenzoterrylene, a flat molecule of carbon and hydrogen that glows in the near infrared [@mishra2024]. They used three liquids, and each liquid moved the gap a little. Then they put heavy hydrogen, deuterium, into the place of 18 to 20 of the twenty hydrogen atoms and did it again.

::: figure fig:jab-gap {fig=p9-02-small-gap-large-gap width=1}
The loss without light in dibenzoterrylene against the size of the gap, in three liquids. The rate constants are on a scale of powers of ten. Filled dots: ordinary hydrogen. Filled squares: heavy hydrogen. Data from [@mishra2024].
:::

| Liquid | Glow at, nm | Gap, kJ/mol | $k_\mathrm{ic}$ with H, s⁻¹ | $k_\mathrm{ic}$ with D, s⁻¹ |
| --- | --- | --- | --- | --- |
| Cyclohexane | 743 | 161 | 1.1 × 10⁸ | 0.6 × 10⁸ |
| Toluene | 780 | 153 | 2.7 × 10⁸ | 1.4 × 10⁸ |
| Dichloromethane | 830 | 144 | 7.3 × 10⁸ | 4 × 10⁸ |

Two things stand in this table. First, the gap falls by only a tenth, from 161 to 144 kJ/mol, and the loss grows by a factor of 6.6. This is the *energy gap law*: a smaller gap means a quicker loss, and the growth is steep. That is why dyes that glow in the infrared are so often weak. Second, heavy hydrogen makes the loss about half as quick in each liquid. A bond to a heavier atom swings more slowly, its coins are smaller, and more of them are needed.

One warning belongs to the figure. Three points in three different liquids can agree with a law. They do not prove it, for a liquid changes more than the gap.

## Is it dark now? {#sec:jab-dark}

::: example ex:jab-when-is-it-dark (When is a quinine solution dark again?)
*The question.* A flash hits quinine in acid. A counter switches itself on 442 ns later. How many of the excited molecules are still there?

*Guess first.* The lifetime is 19.2 ns. So 442 ns are 23 lifetimes. After each lifetime about a third is left.

*Work.* By @eq:jab-decay

$$ \frac{N}{N_0} = \mathrm{e}^{-442/\qty{19.2}{}} = \mathrm{e}^{-\qty{23.0}{}} = \qty{1.0}{} \times 10^{-10} . $$

*Look back.* It is a ten-billionth. If the flash made a billion excited molecules, probably none of them is left. This is the way in which a slow glow is seen beside a quick one: you wait until the quick one is dead.
:::

A useful number to keep: each 2.3 lifetimes the glow falls to a tenth. After 7 lifetimes a thousandth is left.

::: check chk:jab-order-of-events
@fig:jab-check-order has five cards and an empty line of time. The cards are for one molecule of a dye with $\tau$ = 4 ns, which was lifted to S₂.

1. Put the cards in order: *light comes out*, *the cloud takes its new shape*, *the liquid around the molecule has taken up the first heat*, *S₂ becomes S₁*, *you blink*.
2. Between which two neighbours is the largest jump in powers of ten?
:::

::: figure fig:jab-check-order {fig=p9-02-check-order-of-events width=1}
For @chk:jab-order-of-events. The line goes from a femtosecond to a second.
:::
