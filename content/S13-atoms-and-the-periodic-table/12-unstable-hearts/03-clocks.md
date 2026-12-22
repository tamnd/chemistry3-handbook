---
title: Clocks
---

A decay goes its own way in heat and in cold, in air and in stone. So it can be a clock. You need an isotope with a known half-life. And you must know how much of it there was at the start. The start is the hard part.

## The clock in a bone {#sec:dec-carbon}

High up in the air something is made all the time. Particles from space set neutrons free, and now and then a neutron hits a nucleus of nitrogen [@usgsclocks2001]:
$$ {}^{14}_{7}\mathrm{N} + {}^{1}_{0}\mathrm{n} \to {}^{14}_{6}\mathrm{C} + {}^{1}_{1}\mathrm{p} $$
The two sums work here too. The new nucleus is carbon-14. It is radioactive, with a half-life of 5700 years, and it sends out a beta particle. But before that it can go a long way, as in @fig:dec-carbon-goes-round.

::: figure fig:dec-carbon-goes-round {fig=s13-12-carbon-goes-round width=1}
The way of carbon-14. While a plant or an animal is alive, new carbon comes in. After its death nothing comes in.
:::

The carbon-14 is part of the carbon dioxide in the air. A plant takes it up, and a deer eats the plant. So the same small share of the carbon is carbon-14 in the air, in the plant and in the deer. What decays is replaced by the next meal. Then the deer dies. From this day on the carbon-14 only gets less [@oxfordradiocarbon]. @fig:dec-clock-of-a-bone shows how.

::: figure fig:dec-clock-of-a-bone {fig=s13-12-clock-of-a-bone width=1 interactive=clock-of-a-bone}
The share of carbon-14 that is left. The curve starts at 1 on the day of death. The three finds are made up: a cloth with 0.78 left, grains of wheat with 0.45, and a bone with 0.25.
:::

::: example ex:dec-bone (How old is the bone?)
A bone has a quarter of the carbon-14 that a living animal has. A quarter is a half of a half, so two half-lives have passed:
<!-- chb:allow U003 years are words here -->
$$ t = 2 \times 5700 \text{ years} = 11{,}400 \text{ years} $$
Now look at a bone that is 50,000 years old:
<!-- chb:allow U003, U002, N001 n is a count of half-lives here, and years are words -->
$$ n = \frac{50{,}000 \text{ years}}{5700 \text{ years}} = 8.8, \qquad \left(\tfrac{1}{2}\right)^{8.8} = 0.0023 $$
Only 0.23 percent of the carbon-14 is left. That is hard to measure. And there is something worse.
:::

Suppose that this old bone lies in the soil, and a little carbon of today gets into it. Only one part in a hundred is new. How old does the bone look? @fig:dec-where-a-clock-stops has the answer: about 36,000 years. The little bit of new carbon has more than four times as much carbon-14 as all the rest. So the clock is good for up to about 50,000 years. And it needs a sample without any new carbon.

::: figure fig:dec-where-a-clock-stops {fig=s13-12-where-a-clock-stops width=1}
How old a bone looks when one part in a hundred of its carbon is new. Young bones hardly change. For old bones the clock stops near 38,000 years.
:::

::: note {for=history}
*The start was not always the same.* The air has not always had the same share of carbon-14. So nobody trusts the simple calculation. The result is compared with things whose age is known in another way. The best of them is wood, because one can count the rings of a tree. Rings of old trees, one laid over the next, reach back about 13 900 years. Older times need other things, such as layers in lakes and corals [@reimer2020].
:::

## The clock in a rock {#sec:dec-rocks}

A rock has no meals and no day of death. But many rocks were liquid once. The table below has three clocks that begin when a rock becomes solid.

| Isotope | Half-life | What it becomes |
| --- | --- | --- |
| potassium-40 | 1.25 billion years | calcium-40, and argon-40 in 11 of 100 cases |
| uranium-235 | 704 million years | lead-207, after several steps |
| uranium-238 | 4.47 billion years | lead-206, after many steps |

Table: Three clocks for rocks. Values: [@iaealivechart2026; @usgsclocks2001].

Take the first one. Argon is a gas that binds to nothing. Out of a liquid rock it escapes. When the rock becomes solid, the clock starts at zero. From now on each new atom of argon is locked in the crystal where it was made. So count the argon and the potassium-40, and you know the age. Half Dome is a famous mountain in California. Its rock is about 80 million years old in a measurement of this sort [@usgsclocks2001].

How can potassium become argon? The proton number falls from 19 to 18. This time nothing with a charge leaves. The nucleus catches one of the electrons of its own atom:
$$ {}^{40}_{19}\mathrm{K} + {}^{0}_{-1}\mathrm{e} \to {}^{40}_{18}\mathrm{Ar} $$
A proton becomes a neutron. Both sums are right again.

## Two mines, two kinds of lead {#sec:dec-two-leads}

Lead is a mixture of four isotopes. No decay makes lead-204. But the other three are made in every rock that holds uranium or thorium. So the mixture depends on the place, and @fig:dec-two-mines-two-leads shows it.

::: figure fig:dec-two-mines-two-leads {fig=s13-12-two-mines-two-leads width=1}
The isotopes of lead from two mines in the United States. Values: [@usgsbelt1984] and [@usgslead1995].
:::

The two bars at 206 are not the same. The lead of the second mine has got more lead-206 from uranium. For this reason the mean mass of its atoms is lower: 207.17 u, against 207.22 u. Chapter 4 showed how a mean mass is made from the isotopes. For most elements it is the same everywhere. For lead you have to ask where it comes from.

::: check chk:clocks
1. A piece of wood has one eighth of the carbon-14 of a living tree. How old is it?
2. Why can carbon-14 not tell the age of a dinosaur bone of 70 million years?
3. A crack opens in a crystal, and some argon escapes. Does the rock look too young or too old?
:::
