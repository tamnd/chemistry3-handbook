---
title: A walk without a plan
---

An ion hops to the empty place beside it, and there it is stuck. The empty place has moved on. If this is so, how can a charge get through a crystal with a million million million ions? And how far does anything come?

## Everybody makes one step {#sec:hop-one-step}

Put eight ions in a line, with one empty place at the right end. The field pushes them to the right. Ion 8 hops first, for it is the only one that can. Then its old place is free, and ion 7 hops. And so on.

::: figure fig:hop-line {fig=m2-11-everybody-moves-one-step width=1 interactive=everybody-moves-one-step}
A line of ions between two rows of chloride. After eight hops each ion has made one step, and none has made two.
:::

Look at the last row of @fig:hop-line. No ion went through the line. But the whole line has moved by one place, and the charge that this carries is the same as that of one ion that runs from end to end. A current through a solid is the sum of many short steps, and nobody has to travel.

You saw something like this in water, where a charge is handed on from molecule to molecule, although no proton makes the whole way (@sec:mob-relay). And you saw it with the hole in a semiconductor.

The line shows a second thing. The eight hops belong to eight ions, but to one empty place. The empty place is the only one in the crystal that moves all the time. So we follow it.

## The walk of an empty place {#sec:hop-gap-walks}

Without a field nothing tells the empty place where to go. In salt it has twelve neighbours of its kind, all 399 pm away. Any of the twelve ions can jump in. Then the next one jumps, and the empty place does not remember where it came from. This is a walk without a plan, a random walk (@def:stw-random-walk). You see one in @fig:hop-one-walk, in a flat layer where each place has six neighbours.

::: figure fig:hop-one-walk {fig=m2-11-walk-of-one-gap width=1}
A hundred hops of one empty place. This is the first walk that the program made. A second one would look different.
:::

Many steps go back over old ground. How far does it come? One walk tells little, so ask for the mean of many. For steps of length $s$ in any direction the mean of the *squares* is simple: after $N$ hops it is $Ns^2$.

::: derivation der:hop-diffusion (From hops to a diffusion coefficient) {lean="none: a derivation with means over many walks; the law of the square root is proved in T2"}
*We need:* each hop has the length $s$, no hop knows of the one before, and all directions are equally likely.

1. The way from the start is the sum of all hops, $\vec R = \vec s_1 + \vec s_2 + \dots + \vec s_N$.
2. Square it. There are $N$ terms of the kind $\vec s_i\cdot\vec s_i = s^2$, and many mixed terms $\vec s_i\cdot\vec s_j$.
3. Take the mean over many walks. A mixed term is as often positive as negative, because hop $j$ knows nothing of hop $i$. So these terms add up to zero, and $\langle R^2\rangle = Ns^2$.
4. In the time $t$ there are $N = \Gamma t$ hops. So $\langle R^2\rangle = \Gamma s^2 t$.
5. The diffusion coefficient is defined by $\langle x^2\rangle = 2Dt$ along one line (@eq:stw-two-d-t). Space has three such lines, and none is special. So $\langle R^2\rangle = 6Dt$.
6. Compare 4 and 5:
$$ D = \frac{\Gamma s^2}{6} . $$ {#eq:hop-d}

*What it says.* Often and far: $D$ grows with the number of hops, and with the *square* of their length.
:::

::: figure fig:hop-clouds {fig=m2-11-spread-of-many-walks width=1}
Where 200 empty places are after 10, 40 and 160 hops, all from the same start. The ring has the radius $\sqrt{N}$ steps. Four times as many hops make it twice as wide.
:::

There is no single answer to the question "how far". Some walkers in @fig:hop-clouds are far out, and some are back at home. The ring is a typical distance, and we shall write $\sqrt{Ns^2} = \sqrt{6Dt}$ for it.

## How far in an hour? {#sec:hop-hour}

Now you can answer the question from the beginning of the chapter.

::: example ex:hop-hour (An hour at 1000 K)
*An empty place in salt makes $\Gamma = \qty{9.3e8}{s^{-1}}$ hops of 399 pm (@ex:hop-hops). What is its diffusion coefficient? How far is it from its start after an hour?*

*Diffusion coefficient.*
$$ D = \frac{\qty{9.3e8}{s^{-1}} \times (\qty{3.99e-10}{m})^2}{6} = \qty{2.5e-11}{m^2/s} . $$

*Hops.* An hour has 3600 s, so $N = 3.3 \times 10^{12}$.

*Distance.* $\sqrt{N}\,s = 1.8 \times 10^{6} \times \qty{3.99e-10}{m} = \qty{7.3e-4}{m}$, or 0.73 mm.

*Look back.* With $\sqrt{6Dt}$ you get the same. All the hops in one line would be 1300 km long. The walk without a plan brings the empty place less than a millimetre away. So the second guess in "Predict" was the right one.
:::

::: figure fig:hop-ways {fig=m2-11-far-in-hops-near-in-space width=1}
The same empty place after three times. The way grows with the time, and the distance only with its square root.
:::

After a day it is 3.6 mm, and after a year 7 cm. You know this clock (@law:stw-clock): twice the distance needs four times the time. It rules every walk of this kind, in a gas, in water and in a crystal. In solids the numbers are smaller, and for making solids this is a real trouble (@sec:mks-clock).

*And one ion?* An ion can hop only when an empty place is beside it. If one place in 10,000 is empty, the ion makes 10,000 times fewer hops than an empty place. The distance goes with the root, so it is 100 times shorter, about 7 µm in the hour. It is a little less still. For the ion the hops are not without memory. Right after its hop the empty place is behind it, and the easiest thing is to hop back.

::: figure fig:hop-check-far {fig=m2-11-check-four-times-longer width=0.8}
An empty place is typically 20 µm from its start after one hour. Where is it after four hours?
:::

::: check chk:hop-four-times
1. Which of the three rings in @fig:hop-check-far is right?
2. When is the typical distance 200 µm?
3. In a second solid the hops are half as long and four times as frequent. How does its $D$ compare with the first one?
4. After eight hops in @fig:hop-line, how many steps has ion 3 made, and how many has the empty place made?
:::
