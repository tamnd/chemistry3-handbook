---
title: Listen to It Melt
---

## Two pans in one oven {#sec:pik-two-pans}

The last row of the table has no lamp. It asks one thing: how much heat does the sample take while it gets warm?

Think of a small closed oven with two pans of thin metal in it. One holds a few milligrams of the sample. The other one is empty. The oven gets warmer by the same step in each minute, and both pans must follow. As long as nothing happens, both need nearly the same heat. Then the sample begins to melt. Melting takes heat, and the temperature of a melting solid does not want to rise (@sec:mel-tube). To hold the two pans equal, the sample now needs extra heat. The instrument writes down this extra (@fig:pik-two-pans-one-oven).

::: figure fig:pik-two-pans-one-oven {fig=a3-14-two-pans-one-oven width=1}
Two pans in one oven. While the solid melts, more heat goes into the pan with the sample. The curve shows the difference, and it makes a hill.
:::

::: definition def:pik-calorimetry (Differential scanning calorimetry) {lean="none: the name of a method"}
In **differential scanning calorimetry** a sample and an empty pan are warmed together at an even pace, and the instrument records the difference of the heat that flows into them [@wikipediadsc2026]. The curve of this difference against the temperature shows when the sample melts and how much heat it takes.
:::

The long name says it in three words. *Differential*: a difference of two pans. *Scanning*: through one temperature after the other. *Calorimetry*: heat is measured.

Where are the five boxes? The source is the heater, and the sample is its own selector, because it decides at which temperature it melts. The detector compares two thermometers. The number is an area: the hill, from its left foot to its right foot, is the heat of melting.

## The hill leans to the left {#sec:pik-hill}

What does the hill say about *purity*? You know from F2 that a stranger in the melt lowers the melting temperature (@law:mel-lowering). The law speaks of the last crystal. The hill shows the whole way to it.

Follow the way from the beginning. A few crystals melt, and all the strangers go into this small first drop. In a small drop they are crowded, so it is liquid far below $T_0$. More solid melts, the drop grows, and the same strangers are thinned. So the next crystals need a higher temperature. At the end all is liquid, the strangers are as thin as they can be, and the last crystal goes.

::: law law:pik-purity (The end of the melting) {lean="none: a law for ideal melts; its reason is the derivation below"}
A solid melts at $T_0$ when it is pure, and its melting takes the heat $\Delta H$ for one mole. Let a small share $x$ of all its molecules be strangers that dissolve in the melt and do not enter the crystal. Then the last trace of the solid melts at a temperature that is lower by
$$ T_0 - T_\text{end} = \frac{R\,T_0^2}{\Delta H}\,x . $$ {#eq:pik-end}
When a share $F$ of the solid has melted, the temperature is lower by
$$ T_0 - T = \frac{R\,T_0^2}{\Delta H}\,\frac{x}{F} . $$ {#eq:pik-half-melted}
At half melted, $F = \tfrac12$, this is twice as much as at the end.
:::

::: derivation der:pik-purity (Why half melted is twice as low) {lean="none: one known law and one division"}
*Step 1. Take the known law.* P3 found for ice that a melt with a share $x_\text{melt}$ of strangers stands beside its crystal at a temperature that is lower by $R\,T_0^2\,x_\text{melt}/\Delta H$ (@der:osm-freezing, step 4 before the molality comes in). Nothing in it is special for water.

*Step 2. Count the strangers in the melt.* Let there be $n$ molecules in all, and $x\,n$ of them are strangers. If none of them goes into the crystal, all $x\,n$ are in the melt from the first drop on. The melt holds about $F\,n$ molecules. So
$$ x_\text{melt} = \frac{x\,n}{F\,n} = \frac{x}{F} . $$

*Step 3. Put it in.* This gives @eq:pik-half-melted. With $F = 1$ it is @eq:pik-end, and with $F = \tfrac12$ it is twice that.

*Where does it hold?* The share $x_\text{melt}$ must be small. For $x = 0.01$ and $F = 0.1$ it is already a tenth, and the law begins to bend. For the first drop, with $F$ near zero, the law gives nonsense.
:::

::: example ex:pik-one-percent (One percent in benzoic acid)
Pure benzoic acid melts at 395.52 K, and this takes 18.0 kJ/mol [@linstrom2026]. One percent of its molecules are strangers. Where is the end of the melting, and where is it half melted?

*The factor:*
$$ \frac{R\,T_0^2}{\Delta H} = \frac{\qty{8.314}{} \times \qty{395.52}{}^2}{\qty{18000}{}} = \qty{72.3}{}\ \text{K} . $$

*The end* is lower by $72.3 \times 0.01 = 0.72$ K, at 394.80 K.

*Half melted* is lower by twice that, 1.45 K, at 394.07 K. With a tenth melted it is 7.2 K.

*Look at the size.* One stranger among a hundred moves the end by less than one degree. But the hill begins many degrees before. The *shape* tells more than the place.
:::

::: figure fig:pik-hill-of-melting {fig=a3-14-hill-of-melting width=1 interactive=add-an-impurity}
Hills computed from @eq:pik-half-melted for benzoic acid with 0.2 and 1 percent of strangers, a model with a perfect oven. The heat below 388 K is left out. In the web book you choose the share yourself.
:::

So a hill can be read backwards. Measure the temperature at several shares $F$, draw it against $1/F$, and you get a straight line. Its slope gives $x$, and its start at $1/F = 0$ gives $T_0$. You need the heat of melting for this, but no weighed standard of the stranger. That is rare in this volume.

## What a hill does not see {#sec:pik-not-seen}

The way has three blind spots. F2 met them with a tube and an eye (@sec:mel-what-counts), and two pans have them too.

::: figure fig:pik-what-melting-does-not-see {fig=a3-14-what-melting-does-not-see width=1}
Two strangers in a melting solid. On the left they dissolve in the melt and lower the temperature. On the right there is a grain of sand. It takes no part, and the hill looks pure.
:::

- A stranger that does *not dissolve* in the melt changes nothing. A powder with 5 percent of sand gives the hill of a pure solid. It is only 5 percent smaller.
- A stranger that fits *into the crystal* breaks step 2 of the derivation. It can even raise the temperature.
- A substance that *falls apart* while it melts gives a hill that means nothing.

And the hill does not know a name. It counts strangers and does not say who they are. For names there are the other rows.

This is the answer to a thought that sounds safe: "We looked and found nothing, so it is pure." You looked with *one* instrument. It can find only what it can see. @mis:pik-not-found-is-pure comes back to this.

::: example ex:pik-four-calorimeters (Four values for one heat)
The WebBook lists ten values for the heat of melting of benzoic acid. The three with the greatest care gave 18.00, 18.01 and 18.06 kJ/mol. Three values that were measured with two pans are 16.99, 17.1 and 17.3 kJ/mol [@linstrom2026]. What does this tell you about the quick instrument?

*Compare with 18.0.* The three are lower by 5.6, 5.0 and 3.9 percent. The careful ones agree within 0.4 percent.

*Read it.* The three quick values scatter by about 1 percent and all lie on the same side. That is a bias and not noise (@def:tru-trueness).

*Is the quick way bad?* It needs a few milligrams and less than an hour, and the careful way needs a day or more. Those times are our guess. If your question allows an error of 6 percent, the quick way is good enough. If not, it needs a standard. *One more look:* the three temperatures beside these values run from 394.4 to 396.9 K. That is as much as 3 percent of strangers would do. So the thermometer of the oven needs a standard too, before anybody speaks about purity.
:::

## A crystal shows its angles {#sec:pik-angles}

A solid can be asked one more question, and it has its own volumes (S14 and A6). Which crystal is it? Here you need one page of it, so that you can read a report.

X-rays of one colour fall on a powder. Layers of atoms at the distance $d$ send them back at the angles of Bragg's law, $\lambda = 2d\sin\theta$ (@law:brg-bragg). In a powder the grains lie in all directions, so each distance gives its line. A crystal has many sorts of layers, and together their lines are like a fingerprint.

::: figure fig:pik-angles-of-a-crystal {fig=a3-14-angles-of-a-crystal width=1}
The first six lines of table salt, computed for an edge of 5.640 Å and the X-rays of copper, 1.5406 Å. The places follow from the edge and from nothing else. The heights are drawn equal, because we compute only the places.
:::

Take the strongest line of table salt. Its layers have half the edge as distance, $d = 5.640/2 = 2.820$ Å. Then $\sin\theta = 1.5406/(2 \times 2.820) = 0.2732$, so $\theta = 15.85°$. Reports give twice this angle, 31.70°. If a white powder shows lines at 27.37, 31.70 and 45.45 degrees, you may write "the lines of table salt". A flame would have said "sodium", and an electrode would have said "chloride". The angles say how the two sit together.

In this volume it is a row that you send out, like a letter. It has a limit of a different kind: a glass, a liquid and a molecule in a solution have no layers, and they give no lines.

::: check chk:pik-which-is-purer
Look at @fig:pik-check-which-is-purer. Three samples of the same substance were melted in two pans.

1. Which sample is the purest? Which sign did you use?
2. Sample C has the same shape as A and a smaller area. Give one possible reason.
3. A friend says: "A melts at one sharp temperature, so there is no sand in it." Is he right?
4. The share of strangers is 2 percent. By how much is the end of the melting of benzoic acid lower?
:::

::: figure fig:pik-check-which-is-purer {fig=a3-14-check-which-is-purer width=1}
For @chk:pik-which-is-purer. Three hills, a model.
:::
