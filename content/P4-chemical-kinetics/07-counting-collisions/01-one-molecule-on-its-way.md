---
title: One molecule on its way
---

In P1 you followed the smell of perfume through a room. A molecule flies at some hundreds of metres in a second, and it still needs a long time, because the others are in its way. There you read from a table that it gets 66 nm far (P1, Chapter 13). Where does such a number come from? Nobody has seen a molecule fly for 66 nm and stop. You can compute it, and all you need is a tube.

## A tube through the crowd {#sec:hit-tube}

Begin with a picture that is too simple. All molecules are hard balls with the diameter $d$. One of them flies, and all the others stand still. When does the flying one touch another? When the two *centres* come as close as $d$. So the centre of the other one must lie less than $d$ away from the way of the flying one.

That is a tube. Its radius is $d$, and not $d/2$, because both balls have a size.

::: figure fig:hit-tube {fig=p4-07-tube-that-is-swept width=1}
One molecule sweeps a tube. Whoever has the centre inside the tube is hit. One with its centre outside is missed, even if its edge reaches in.
:::

::: definition def:hit-cross-section (The cross section of a meeting) {lean="none: a definition of an area in a model of hard balls"}
Two hard balls with the radii $r_1$ and $r_2$ touch when their centres are $d = r_1 + r_2$ apart. The area
$$ \sigma = \pi d^2 $$ {#eq:hit-cross-section}
is the *cross section* for their meetings. For two equal balls $d$ is the diameter of one of them.
:::

Think of it as a target. You can put the whole size of both partners into one disc and let the other one be a point. The point hits the disc, or it misses it.

::: figure fig:hit-disc {fig=p4-07-cross-section-as-a-disc width=0.85}
Two balls that touch, and the one disc that does the same work. Its radius is the sum of the two radii. For two equal balls its area is four times the shadow of one of them.
:::

How large is $d$? A molecule has no hard edge, so the answer depends on how you ask. One good way is to let a gas flow. A gas resists, because molecules carry their motion from one layer to the next, and the longer they fly the further they carry it. So the viscosity of a gas knows the size of its molecules. The theory of hard balls gives $\eta = \frac{5}{16}\frac{\sqrt{\pi m k_\mathrm{B}T}}{\pi d^2}$. We take this formula without a proof. With measured viscosities at 25 °C [@nistviscosity2026] it gives these sizes:

| Gas | $d$, nm | $\sigma$, nm² |
| --- | --- | --- |
| hydrogen, $\ce{H2}$ | 0.27 | 0.23 |
| oxygen, $\ce{O2}$ | 0.36 | 0.40 |
| nitrogen, $\ce{N2}$ | 0.37 | 0.43 |
| carbon dioxide, $\ce{CO2}$ | 0.45 | 0.64 |

All small molecules lie near half a square nanometre. Remember this. Whatever the gas, you can guess its cross section to a factor of two, and most of this chapter does not need more.

## Meetings in a second {#sec:hit-frequency}

Now count. In one second the molecule flies the distance $\bar v$, its mean speed. The tube of this second has the volume $\sigma\bar v$. How many centres are inside? If there are $N$ molecules in the volume $V$, each piece of space has $N/V$ of them for its size. So the molecule meets $\sigma\bar v N/V$ others.

One thing is still wrong: the others do not stand still. Think of driving in rain, or of two cars on one road. What counts is the speed of one *against* the other.

::: law law:hit-one-molecule (How often one molecule meets another) {lean="none: a count in the model of hard balls; the mean relative speed is taken from the distribution of speeds"}
In a gas of equal hard balls with the cross section $\sigma$ and the mean speed $\bar v$, one molecule has
$$ z = \sqrt2\,\sigma\,\bar v\,\frac{N}{V} $$ {#eq:hit-one-molecule}
meetings per second. This number is its **collision frequency**.
:::

::: derivation der:hit-root-two (Where the root of two comes from) {lean="none: a mean over all directions of a scalar product, and the rule for the speeds of a gas"}
Let the two molecules have the velocities $\vec v_1$ and $\vec v_2$. The velocity of one against the other is $\vec v_1 - \vec v_2$, and its square is
$$ v_1^2 + v_2^2 - 2\,\vec v_1\cdot\vec v_2. $$
Take the mean over many pairs. The last term is as often positive as negative, because the two directions have nothing to do with each other. Its mean is zero. So the mean square of the relative speed is *twice* the mean square of one speed, and its root is $\sqrt2$ times as large.

This is the root of the mean square. The mean speed follows the same factor. In a gas with the curve of Maxwell (@eq:gas-maxwell), the relative speeds have a curve of the same form. Only the mass is another one, the *reduced mass* $m_\mathrm{r} = \frac{m_1m_2}{m_1+m_2}$:
$$ \bar v_\mathrm{r} = \sqrt{\frac{8k_\mathrm{B}T}{\pi m_\mathrm{r}}}. $$ {#eq:hit-relative-speed}
For two equal molecules $m_\mathrm{r} = m/2$, so $\bar v_\mathrm{r} = \sqrt2\,\bar v$. The tube of one second is longer by this factor.
:::

The root of two is a small thing. But it teaches you to ask "against what?" each time somebody says "speed". You need @eq:hit-relative-speed again for pairs of two different molecules.

## How far {#sec:hit-free-path}

The molecule flies the distance $\bar v$ in a second and is stopped $z$ times. So the mean way from one meeting to the next, the *free path*, is
$$ \lambda = \frac{\bar v}{z} = \frac{1}{\sqrt2\,\sigma\,N/V}. $$ {#eq:hit-free-path}

Look at what is missing. The speed has dropped out. A fast molecule meets others more often, and it gets just as far between two of them. In a closed vessel $N/V$ does not change when you warm it, so for hard balls the free path does not change either.

::: example ex:hit-one-molecule (A molecule of nitrogen in your room)
Nitrogen is at 25 °C and $\const[4]{p_std}$, and $\sigma = 0.43\ \mathrm{nm}^2$. How fast does a molecule fly, how often does it meet another one, and how far does it get?

The mean speed is $\bar v = \sqrt{8RT/(\pi M)} = 475$ m/s, with $M = 0.02801$ kg/mol. The number of molecules per volume comes from @eq:gas-ideal-count: $N/V = p/(k_\mathrm{B}T) = 2.46 \times 10^{25}\ \mathrm{m}^{-3}$. Then
$$ z = \qty{1.414}{} \times \qty{0.43}{} \times 10^{-18}\ \mathrm{m}^2 \times 475\ \mathrm{m/s} \times \qty{2.46}{} \times 10^{25}\ \mathrm{m}^{-3} = \qty{7.1}{} \times 10^{9}\ \mathrm{s}^{-1}. $$
The free path is $475/(7.1 \times 10^9) = 6.7 \times 10^{-8}$ m, or 67 nm. That is close to the 66 nm for air in P1, Chapter 13. Between two meetings it flies for 0.14 nanoseconds.
:::

Was your guess 200 times? Then it was the best of the three: $67/0.37$ is 181. To see what this means, look at three lengths at one scale.

::: figure fig:hit-three-lengths {fig=p4-07-path-size-distance width=1}
Three lengths of nitrogen in a room, drawn to one scale. A molecule is 0.37 nm wide. Its neighbour is 3.4 nm away, if you give each one an equal cube. The free path is 67 nm, twenty times the way to the neighbour.
:::

Why does a molecule fly past its nearest neighbours? Because the tube is thin. A neighbour is 3.4 nm away, but in most cases it does not stand in the tube. It takes about twenty such steps until somebody does.

If you pump out nine tenths of the air, $N/V$ is ten times smaller. Then the way is ten times longer, 0.67 µm. This is the second answer to the prediction. In a good vacuum the way gets longer than the vessel, and the molecules meet nothing but the wall. A problem at the end shows what this is good for.

## Short ways are common {#sec:hit-ways}

The 67 nm are a mean. How are the single ways spread? In each short piece $\mathrm{d}x$ of the way, the chance to be stopped is $\mathrm{d}x/\lambda$, and it does not matter how far the molecule has come already. You know this pattern. It is the pattern of a first-order reaction, with the length in the place of the time. So the share of the molecules that get further than $x$ is
$$ \mathrm{e}^{-x/\lambda}. $$ {#eq:hit-ways}

::: figure fig:hit-free-path {fig=p4-07-free-path width=0.85}
Forty simulated ways between two meetings, sorted by length, with the curve of @eq:hit-ways. More than half of them are shorter than the mean. One of them is more than three times as long.
:::

Only 37 percent of the ways are longer than the mean, and 5 percent are longer than three times the mean. And here is a thing that many people do not believe at first. Take a molecule that has flown for 60 nm without a meeting. How far will it fly from here, in the mean? Not 7 nm, but 67. The others do not know that it is "its turn". A molecule has no memory, as an atom of uranium has none.

::: figure fig:hit-fly {fig=p4-07-fly-until-you-meet width=1 interactive=fly-until-you-meet}
Choose the pressure and the size, and follow one molecule through eight meetings. The window stays 1 µm wide. Look for the pressure at which the first way already leaves it.
:::

::: check chk:one-molecule-on-its-way
1. Two gases have the same temperature and pressure. The molecules of gas B are twice as wide. How long is the free path in B, against A?
2. You warm a closed bottle of nitrogen from 300 to 600 K. What happens to the free path, and what to the number of meetings per second?
3. You warm nitrogen from 300 to 600 K in a balloon, at constant pressure. What happens to the free path now?
4. @fig:hit-check-path shows three boxes with the same gas. In one of them the free path is ten times as long as in the first. Which one?
:::

::: figure fig:hit-check-path {fig=p4-07-check-free-path width=1}
For the check question 4. Three boxes of one size with the same gas at one temperature.
:::

One molecule has 7 billion meetings in a second. The next step is to count for all of them, and to find a number that belongs in a rate law.
