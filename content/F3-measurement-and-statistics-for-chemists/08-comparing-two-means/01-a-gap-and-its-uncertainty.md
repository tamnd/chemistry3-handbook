---
title: A gap and its uncertainty
---

You vote with your eyes first. @fig:two-gap-in-two-lights shows two pairs of groups. In both pictures the means are 10 mg apart, to the milligram. On the left the readings of a group lie within about 3 mg of each other. On the right they are spread over about 30 mg. Nobody needs a formula to say in which picture the two groups are different.

::: figure fig:two-gap-in-two-lights {fig=f3-08-gap-in-two-lights width=1 interactive=gap-and-scatter}
The same gap of 10 mg, once with little scatter and once with much. Each dot is a reading, and the short lines are the means. The numbers are made up. The scatter on the right is ten times that on the left.
:::

The eye compares the gap with the scatter. To do the same with numbers, we need the uncertainty of the gap.

## How well do you know a gap? {#sec:two-uncertainty-of-a-gap}

A gap is a difference of two means. Each mean has a standard uncertainty, and @sec:the-mean-of-many told you how large it is.

::: derivation der:two-gap-uncertainty (The uncertainty of a gap between two means) {lean="none: the scatter of a mean and the sum of squares, both checked in Chapter 3, put together"}
The first group has $N_1$ readings with the mean $\bar{x}_1$ and the standard deviation $s_1$. The second has $N_2$ readings, $\bar{x}_2$ and $s_2$.

1. By @eq:sca-mean-of-many the two means have the uncertainties
$$ u(\bar{x}_1)^2 = \frac{s_1^2}{N_1}, \qquad u(\bar{x}_2)^2 = \frac{s_2^2}{N_2}. $$
2. No reading of one group knows of a reading of the other, so the errors of the two means are separate. Their squares add, by @der:sca-sum. In a difference the second error has a minus in front, and its square does not see it.
3. So the gap $\bar{x}_2 - \bar{x}_1$ has the uncertainty
$$ u = \sqrt{\frac{s_1^2}{N_1} + \frac{s_2^2}{N_2}}. $$ {#eq:two-gap-uncertainty}
:::

@fig:two-squares-of-two-means shows the sum of the squares as a right triangle, with the numbers of the globe. One side is nine times as long as the other. So the long side and the slanted one are nearly equal. All that we do not know about the gap comes from the fillings with the large scatter. If Rayleigh had wanted to know the gap better, more nitrogen from the air would have been of no use to him.

::: figure fig:two-squares-of-two-means {fig=f3-08-squares-of-two-means width=0.9}
The uncertainties of two means at a right angle, for the globe. The slanted side is the uncertainty of the gap. The gap itself is drawn below on the same scale. Data: [@rayleigh1894].
:::

## Count in uncertainties {#sec:two-count-in-u}

Now divide the gap by its uncertainty. The result has no unit, and it says how many uncertainties wide the gap is:
$$ t = \frac{\bar{x}_2 - \bar{x}_1}{u}. $$ {#eq:two-t}
The letter $t$ is the custom, and in this chapter it is never a time.

::: example ex:two-rayleigh (The gap of the globe)
How many uncertainties wide is the gap between the two kinds of nitrogen?

The table at the start of the chapter gives, with a spreadsheet:

| Nitrogen | $N$ | Mean | $s$ | $s/\sqrt{N}$ |
| --- | --- | --- | --- | --- |
| from compounds | 8 | 2.29947 g | 0.00138 g | 0.00049 g |
| from air | 7 | 2.31011 g | 0.00014 g | 0.00005 g |

The gap is $2.31011 - 2.29947 = 0.01064$ g. Its uncertainty is
$$ u = \sqrt{(\qty{0.00049}{g})^2 + (\qty{0.00005}{g})^2} = \qty{0.00049}{g}, $$
so
$$ t = \frac{\qty{0.01064}{g}}{\qty{0.00049}{g}} = 22. $$
The gap is $0.0106 \pm 0.0005$ g. It is 22 times as wide as its own uncertainty.
:::

Is 22 large? What does $t$ look like when there is nothing to find? The rod can tell us, because we can ask it a question with a known answer.

::: experiment xp:two-empty-gaps (Ten gaps where there should be none)
In the table of the magnesium rod, choose one bar and one round. There are ten results, from spots 1 to 10 [@youden1984, Table 6]. Call the first five spots one group and the last five another. Spot 6 is not a different metal from spot 5, so there is no reason for a gap. Compute $t$ all the same. The rod has five bars and two rounds, and that makes ten such gaps.

None of the ten gaps is zero. Without its sign, $t$ comes out as 0.2, 0.4, 0.5, 0.6, 0.6, 1.0, 1.7, 1.7, 2.0 and 2.4.
:::

@fig:two-ten-empty-gaps puts them on one axis with the globe. Two groups of the same thing nearly always have a gap, for scatter makes one. Most of these gaps are smaller than two of their uncertainties. Now and then one is a little larger than two. None comes near 22.

::: figure fig:two-ten-empty-gaps {fig=f3-08-ten-empty-gaps width=1}
Gaps, measured in their own uncertainties. The ten dots on the left are gaps between groups of five results from the same bar of the rod, where no difference is expected. The dot on the right is the gap between the two kinds of nitrogen. Data: [@youden1984, Table 6] and [@rayleigh1894].
:::

::: law law:two-gap (A gap is judged by its uncertainty) {evidence=xp:two-empty-gaps lean="none: a rule for judging real readings; the step to the uncertainty is der:two-gap-uncertainty"}
A gap between two means is judged by its uncertainty $u$ and not by its size. A gap below $2u$ can come from scatter. It does not show that the two means are equal.
:::

The number two is a rough limit. With few readings the limit has to be wider, and the third section says how much. For the globe it makes no difference, since 22 is far beyond any limit that somebody has proposed.

Look at the last sentence of the law again. If you find a gap of $1.3\,u$, you know that scatter could have made it. A real difference of the same size could have made it too. Your readings do not tell the two apart, and that is all you may say.

## What the uncertainty leaves out {#sec:two-what-u-leaves-out}

The $u$ of a gap comes from the scatter within the two groups. An error that sits in both groups drops out of the difference. If Rayleigh's balance showed 1 mg too much each day, both means are 1 mg too high, and the gap is right. This is what one globe for everything is good for.

But an error that sits in one group only goes straight into the gap, and $u$ does not contain it. The number 22 says that the two gases do not weigh the same. It does not say why. Oxygen left in the gas from the air would make it heavier too. It would take 3 percent of oxygen to make this gap, and Rayleigh had to rule that out by other tests (@sec:tru-second-method). A gap that is certain is the beginning of the chemistry and not its end.

There is a second riddle in the numbers. The fillings from compounds scatter ten times as much as those from the air. It was the same globe on the same balance in the same winter. So the extra scatter has to come from the gas or from the way it was made.

Rayleigh's page tells more, because it names the compound of each filling. The first four in the row are nitrogen from nitric oxide, and they scatter by 1.8 mg. The other four are from two other compounds, and they scatter by 0.4 mg (@fig:two-scatter-of-two-sources). With four fillings each this is a hint and no proof. But it says where to look first. It is also a good reason to write down where each sample came from, even when you think that it does not matter.

::: figure fig:two-scatter-of-two-sources {fig=f3-08-scatter-of-two-sources width=0.8}
The standard deviations of the fillings, in milligrams, by the source of the nitrogen. Data: [@rayleigh1894].
:::

## From the gap to the gas {#sec:two-from-gap-to-gas}

Today we know what the gap is made of. Air holds argon, and no copper and no iron takes it away. An atom of argon is heavier than a molecule of nitrogen. Then the gap must tell us how much argon there is, and we can test it against the air of today. @fig:two-three-views-gap shows the thought.

::: figure fig:two-three-views-gap {fig=f3-08-three-views-gap width=1}
One gap in three views. (a) The globe and its two masses. (b) A crowd of particles from the "nitrogen from air": among about a hundred molecules of nitrogen there is one atom of argon. The spaces between them are drawn much too small. (c) The two means, the gap, its uncertainty and their ratio $t$.
:::

::: example ex:two-argon (How much argon makes such a gap?)
Equal volumes of gas at the same pressure and temperature hold nearly the same number of particles. So the masses in the globe stand in the ratio of the mean masses of the particles. Let the part $x$ of all particles in the "nitrogen from air" be argon.

A nitrogen molecule has the relative mass 28.01 and an argon atom 39.95. For the mean particle of the mixture it is
$$ \qty{28.01}{} + x\,(\qty{39.95}{} - \qty{28.01}{}). $$
Compared with pure nitrogen, it is heavier by the part $x \cdot 11.94/28.01 = 0.426\,x$. The globe says that this part is $0.01064/2.29947 = 0.00463$. So
$$ x = \frac{\qty{0.00463}{}}{\qty{0.426}{}} = \qty{0.0109}{}. $$
The uncertainty of the gap is 4.6 percent of the gap, and it goes over to $x$: the share of argon is $1.09 \pm 0.05$ percent.

Dry air has 78.08 percent of nitrogen and 0.93 percent of argon [@noaa1976, Table 3]. Without the oxygen the share of argon is $0.93/(78.08 + 0.93)$, or 1.18 percent.
:::

The two values are 0.09 percent apart, and that is $1.9\,u$ (@fig:two-argon-from-the-gap). What does the law say? Scatter could have made this gap. So the weighings agree with the argon of our air, as well as they can tell. They do not prove that nothing else was at work.

::: figure fig:two-argon-from-the-gap {fig=f3-08-argon-from-the-gap width=0.9}
The share of argon in the "nitrogen from air". Top: from the weighings, with one standard uncertainty to each side. Bottom: from the composition of dry air. Data: [@rayleigh1894] and [@noaa1976].
:::

A balance has counted atoms of a gas that nobody had ever seen, one among a hundred. It could do so because someone took a gap of half a percent seriously.

::: check chk:a-gap-and-its-uncertainty
1. Two brands of salt lose 0.52 g and 0.61 g of water per 100 g when they are dried. The two means have the uncertainties 0.03 g and 0.04 g. How many uncertainties wide is the gap?
2. Two groups have the same $N$ and the same $s$. By what factor is the uncertainty of the gap larger than the uncertainty of one mean?
3. Someone writes: "The gap is only 0.2 percent, so it is not real." What do you need to know before you can agree?
4. You add twenty more fillings from the air to Rayleigh's seven, with the same scatter. What happens to the $u$ of the gap?
:::

For the ten gaps of the rod we could see what chance does. But we needed a rod for it, and somebody who had analysed it a hundred times. Rayleigh had no such thing. Can his fifteen numbers tell you by themselves what chance would do to them?
