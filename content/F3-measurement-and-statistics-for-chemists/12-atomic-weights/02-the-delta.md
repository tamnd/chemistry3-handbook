---
title: The delta
---

How do you tell 158 heavy atoms from 153 in a million? A mass spectrometer can sort atoms by their mass. Volume P1, Chapter 4, shows how. The hydrogen of a water goes in as a gas, and two currents come out, one for the light atoms and one for the heavy. The ratio of the currents should be the ratio of the atoms.

It is not. Such a machine passes one mass a little better than the other, by an amount that nobody knows well, and tomorrow the amount is another one. So look at these three readings, one after the other. The numbers are made up, but the trouble is real.

| Order | In the machine | Heavy atoms for a million light ones, as shown |
| --- | ------------ | ---------- |
| 1 | standard water | 169.3 |
| 2 | juice | 172.2 |
| 3 | standard water | 169.6 |

We know the standard water: it should give 155.76. The machine is almost 9 percent off, and between the first and the third reading it walked. The juice differs from the tap water by only 3 percent. Is this machine good for anything?

Yes, if you do not ask for the ratio itself. Before and after the juice stands the same standard, as ball A stood before and after ball B in @sec:tru-drift. In the middle, when the juice was in, the machine would have shown 169.45 for the standard. Now divide: $172.2/169.45 = 1.0162$. Whatever factor the machine puts on a ratio, it puts on both, and in the quotient it is gone (@fig:awt-ratio-against-a-standard). This is the best remedy against a bias that we know (@sec:tru-cancel): do not correct it, let it cancel.

::: figure fig:awt-ratio-against-a-standard {fig=f3-12-ratio-against-a-standard width=1}
Two waters, one machine, one unknown factor. Both readings are wrong, and their quotient is right. The readings are made up, and the true ratios are those of [@possolo2015, example E33].
:::

The quotient is always close to 1. So people take the 1 away and tell the rest in parts per thousand.

::: definition def:awt-delta (Isotope delta) {lean="none: a definition, with nothing to prove"}
Let $R$ be the number of heavy atoms for each light atom in a sample, and $R_\mathrm{std}$ the same ratio in an agreed standard. The **isotope delta** of the sample is
$$ \delta = \frac{R}{R_\mathrm{std}} - 1. $$ {#eq:awt-delta}
It is given in per mill: 1 ‰ is one part in a thousand. For hydrogen the standard is a water with the name VSMOW and $R_\mathrm{std} = 155.76\times 10^{-6}$ [@possolo2015, example E33].
:::

The juice has $\delta = +16.2$ ‰. In words: for the same number of light atoms it has 1.62 percent more heavy ones than the standard water. The tap water has $-16.8$ ‰.

A minus sign in front of an amount looks odd. But a delta is no amount. It is a place on a ruler, and the standard water sits at zero because we put it there. Has the ruler an end? On the left it has. A hydrogen with no heavy atoms at all has $R = 0$, so $\delta = -1000$ ‰, and less than none is not possible. On the right there is no such wall. @fig:awt-delta-ruler shows the ruler three times.

::: figure fig:awt-delta-ruler {fig=f3-12-delta-ruler width=1 interactive=delta-ruler}
The deltas of hydrogen. Each lower ruler is a piece of the one above. The violet bar belongs to the next section. Data: the rivers from [@usgsrivers2000], the glasses from [@possolo2015, example E33].
:::

## From the delta to the atomic weight {#sec:awt-delta-to-weight}

The machine gives a delta, and the table has atomic weights. Four short steps lead from one to the other.

::: derivation der:awt-from-delta (The atomic weight from the delta) {lean="none: arithmetic with measured numbers"}
1. Solve @eq:awt-delta for the ratio: $R = R_\mathrm{std}\,(1 + \delta)$.
2. Go from the ratio to the share. For each light atom there are $R$ heavy ones, and together they are $1 + R$ atoms. So the share of the heavy ones is
$$ x = \frac{R}{1 + R}. $$ {#eq:awt-ratio-to-share}
3. Put the share on the seesaw of @eq:awt-weight:
$$ A_\mathrm{r} = \qty{1.0078250}{}\,(1 - x) + \qty{2.0141018}{}\,x = \qty{1.0078250}{} + \qty{1.0062768}{}\,x. $$ {#eq:awt-hydrogen-weight}
4. How much does 1 ‰ do? Since $R$ is so small, $1 + R$ is almost 1 and $x$ almost $R$. A step of 0.001 in $\delta$ changes $x$ by $0.001\times 155.76\times 10^{-6}$ and $A_\mathrm{r}$ by
$$ \qty{1.0062768}{}\times \qty{0.001}{}\times \qty{155.76e-6}{} = \qty{1.57e-7}{}. $$ {#eq:awt-step}
:::

The standard water has $A_\mathrm{r} = 1.0079817$, and each per mill adds 0.000000157. That is a straight line (@fig:awt-delta-to-weight), and you can go along it in both directions. It also carries the uncertainty. The delta of the juice has a standard uncertainty of 1.7 ‰, so its atomic weight has $1.7\times 1.57\times 10^{-7} = 2.7\times 10^{-7}$.

::: figure fig:awt-delta-to-weight {fig=f3-12-delta-to-weight width=0.85}
From the delta to the atomic weight of hydrogen. The brown band goes up from the delta of the juice with its uncertainty, turns at the line, and arrives at the atomic weight.
:::

::: example ex:awt-juice (Two glasses, seven decimal places)
The juice has $\delta = +16.2$ ‰ and the tap water $-16.8$ ‰, each with a standard uncertainty of 1.7 ‰ [@possolo2015, example E33]. What are the two atomic weights of hydrogen, and is the gap real?

*Solve.*

| Step | Juice | Tap water |
| ------------- | ------- | ------- |
| $R$, in a million | $155.76\times 1.0162 = 158.28$ | $155.76\times 0.9832 = 153.14$ |
| $x$, in a million | 158.26 | 153.12 |
| $A_\mathrm{r}$ | 1.0079843 | 1.0079791 |

The gap is $5.2\times 10^{-6}$. Each value has an uncertainty of $2.7\times 10^{-7}$, and separate uncertainties add as squares (@sec:sca-squares-add), so the gap has $\sqrt{2}\times 2.7\times 10^{-7} = 3.8\times 10^{-7}$. The gap is 14 times its uncertainty. It is real.

*What about the other numbers?* The masses of the two isotopes and the ratio of the standard have uncertainties too. But both glasses use the same three numbers. If the standard water had a little more heavy hydrogen than we think, both results would move up together, and the gap would hardly change.

*Look back.* Take the short way along the line: 33.0 ‰ times $1.57\times 10^{-7}$ is $5.2\times 10^{-6}$ again.
:::

The numbers behind this example are from a guide of the American institute of standards. It prints 1.0079837 and 1.0079813 for the two glasses, with the same conclusion. These do not follow from the deltas that it gives, and the notes of the chapter say why we print others.

## Why is the orange heavier? {#sec:awt-orange}

Both glasses are from Florida. An orange tree drinks the same rain that fills the taps. Where does it get more heavy hydrogen?

It does not get more. It loses the light. Water leaves the warm leaves as vapour, and a molecule with a heavy atom goes a little less easily. What stays in the tree is richer in ²H (@fig:awt-orange-tree). The report of a survey of isotopes in nature says that the water in orange juice can be up to 40 ‰ above the rain and the ground water of the place [@usgsranges2002, p. 6]. Our juice is 33 ‰ above the tap.

This has a use. Some orange juice is thickened to a syrup, shipped, and filled up again with tap water far away. The juice tastes the same, but the water in it never went through a tree, and its delta tells. Natural juice and refilled juice were told apart in this way as early as 1973 [@usgsranges2002, p. 6].

::: figure fig:awt-orange-tree {fig=f3-12-orange-tree width=1}
The tree loses more of the light water than of the heavy. We chose the numbers of dots so that this is easy to see. In nature about one hydrogen atom in 6400 is heavy, and the change is a few percent of that. On the right are a juice as it was pressed, and one that was thickened and filled up again. Nearly all the water in the second glass is tap water, so we give it the delta of our tap. Deltas: [@possolo2015, example E33].
:::

So the atomic weight of hydrogen depends on the tree, the kettle and the weather. Then what can a table print?

::: check chk:the-delta
1. A water has 140.2 atoms of ²H for a million atoms of ¹H. What is its delta?
2. A laboratory reports $\delta = -40$ ‰ for a water. Its bottle of standard water had stood open for a year, and part of the water had evaporated. Is the true delta of the sample higher or lower than $-40$ ‰?
3. Someone sells "deuterium-free water" with $\delta = -900$ ‰. Is the name right? How many heavy atoms are left in a million?
4. In the table with the three readings, what would you get for the juice if you used only the first reading of the standard? Is the difference larger than 1.7 ‰?
:::
