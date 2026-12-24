---
title: One ion, many moments
---

Sit down on a sodium ion in salt water and look around. What do you see? Water, nearly everywhere. Now and then something with a charge passes by. Is it a minus ion? A little more often than not. This "a little more often" is the whole cloud.

## A pull and a push {#sec:com-pull-and-heat}

Two things act on a chloride ion near your sodium ion. The charge pulls it in. The heat pushes it about, in any direction, without a rest. If only the pull were there, the chloride would sit on the sodium, and salt water would be a crystal. If only the heat were there, every place would be equally good, and you would see plus and minus equally often.

::: figure fig:com-pull-and-heat {fig=p7-03-pull-and-heat width=1}
Three waters around one plus ion. Left: only the pull. Right: only the heat. Middle: both. The surplus of minus is small, and it is largest near the ion. A drawing with invented places.
:::

Who is stronger? P4 has a yardstick for this. It is the distance at which the energy of two single charges in water is as large as $RT$ (@eq:cro-reach). We keep its sign $r_\mathrm{c}$, and we take one digit more:
$$ r_\mathrm{c} = \frac{e^2}{4\pi\varepsilon_\mathrm{r}\varepsilon_0k_\mathrm{B}T} = \qty{0.715}{nm}. $$ {#eq:com-reach}
Many books write $l_\mathrm{B}$ for it. At a distance $r$ the energy of the pair is $r_\mathrm{c}/r$, counted in units of $k_\mathrm{B}T$.

Take 0.010 mol/L of table salt. There are $1.2\times10^{25}$ ions in a cubic metre, so each one has a cube with an edge of 4.4 nm to itself. At this distance the pull is worth $0.715/4.4 = 0.16$ of $k_\mathrm{B}T$. By the rule of chances, a minus ion is there $\mathrm{e}^{0.16} = 1.18$ times as often as without the pull. A plus ion is there $\mathrm{e}^{-0.16} = 0.85$ times as often. The heat wins, and the pull bends the dice a little.

It is the rule that holds the air above a hill. Gravity pulls each molecule down, the heat spreads them, and the air gets thinner with the height (@eq:pot-barometric). Around an ion the "height" is the distance, and there are two kinds of air. One gets denser near the ion and the other gets thinner.

## Count what is there {#sec:com-count}

How many ions are in the cloud? Draw a ball around the sodium ion with a radius of 3.04 nm. The next section shows why we take this number. For the moment it is a ball and no more.

::: example ex:com-less-than-one (Less than one)
How many ions of each kind are in the ball at 0.010 mol/L, if they do not care about the ion in the middle? And at 0.10 mol/L, where the ball of this kind is smaller, 0.961 nm?

*At 0.010 mol/L.* The volume is $\frac43\pi(3.04\times10^{-9})^3 = \qty{1.18e-25}{m^3}$. One cubic metre has $10 \times 6.022\times10^{23} = 6.02\times10^{24}$ ions of each kind. So the ball has 0.71 of each kind, on average.

*At 0.10 mol/L.* The volume is $3.72\times10^{-27}$ m³ and one cubic metre has $6.02\times10^{25}$ of each kind. This gives 0.22. There is *less* in the ball of the stronger solution.
:::

0.71 of an ion is not a thing. It means that a hundred pictures of this ball have about 71 minus ions in them, and 71 plus ions. Now switch on the pull. The sum of this chapter says that the ball then has 0.84 minus ions and 0.58 plus ions on average, a surplus of 0.26. In a hundred pictures there are 26 more minus ions than plus ions. That is the cloud, seen from one ion.

::: figure fig:com-count-the-cloud {fig=p7-03-count-the-cloud width=1}
A hundred pictures of the ball, sorted by the number of minus ions minus the number of plus ions. In 37 pictures the two are equal, and 24 of these are empty. Computed for 0.010 mol/L, with each ion thrown by itself.
:::

Look at @fig:com-count-the-cloud and try to find the cloud in one picture. You cannot. In 24 of 100 pictures the ball is empty. In 23 the plus ions are even in the majority. Only the mean of the whole row is a little to the right of zero. The number in one picture jumps by about 1.2 up and down, and the mean is 0.26. To see it safely you need about 180 pictures. A1 has a film of ten moments (@fig:act-film), and ten are not enough for a proof of anything.

::: figure fig:com-many-pictures {fig=p7-03-many-pictures width=1}
One picture, thirty pictures and a thousand pictures of the same ion, laid on top of each other. Simulated with a fixed start, for 0.010 mol/L. The ring has a radius of 3.04 nm.
:::

So we can say what we mean. Volume A1 calls this mean the ionic atmosphere (@def:act-ionic-atmosphere). We say *ion cloud*, because it is shorter: the charge around an ion, averaged over many moments. It moves with the ion, and it has the opposite sign. It is no thing that follows the ion about. In most single moments you would not find it.

Why does so thin a thing matter at all? Because an energy does not ask for one picture. An ion passes through several hundred million of them in a second. What it feels in the long run is the mean.

## Why the sum is one {#sec:com-sum-is-one}

Before any derivation, you can already know one thing for certain. The whole glass of water has no charge. Take out one plus ion, and look at the rest. The rest has one minus too many. This surplus is somewhere in the water, and far away from the ion there is no reason for it. So it is near the ion. *The cloud of a plus ion has the charge −1, exactly.* A cloud around $\ce{Mg^2+}$ has −2.

::: figure fig:com-three-views-cloud {fig=p7-03-three-views-cloud width=1}
Three views of one salt water. You see a clear liquid. A mean of many moments has a haze of minus around a plus ion. The curve counts the charge of the haze from the ion to the distance $r$.
:::

The ball with 3.04 nm holds 0.26 of this −1. A ball with twice the radius has 0.59, with three times 0.80, and with five times 0.96 (@fig:com-three-views-cloud). There is no edge.

From far away the ion and its cloud together have no charge at all. That is why sea water does not feel like a box of loose charges. Each ion hides behind its own cloud, and it is at the same time a small part in the clouds of all the others.

::: check chk:one-ion-many-moments
1. @fig:com-check-what-is-a-cloud has four drawings. Which one shows the cloud of a plus ion?
2. A friend says: "At 0.010 mol/L there is less than one ion in the ball, so there is no cloud." Which word in this sentence is the trouble?
3. How large is the charge of the whole cloud around $\ce{SO4^2-}$? What did you use for the answer, a picture or a law?
4. How many pictures do you need, if the surplus is half as large and the jumping is the same?
:::

::: figure fig:com-check-what-is-a-cloud {fig=p7-03-check-what-is-a-cloud width=1}
For the check. Four drawings of a plus ion in salt water. A and B are single moments, C and D are means of many moments.
:::
