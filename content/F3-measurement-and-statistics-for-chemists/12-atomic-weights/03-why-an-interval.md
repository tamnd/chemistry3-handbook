---
title: Why an interval?
---

A laboratory buys hydrogen in a steel cylinder. What is its atomic weight? You may think of the standard water, 1.00798. But most hydrogen that is sold was never water from the sea. It is made from natural gas, and on this way it ends up with few heavy atoms. The poorest cylinder in a survey of the literature had $\delta = -813$ ‰ [@usgsranges2002, table 3]. With @der:awt-from-delta that is an atomic weight of 1.007854.

Compare this with the two glasses. Between juice and tap water we fought over 0.000005. From the standard water to the cylinder it is 0.000127, that is 25 times as much. And nobody made a mistake. The sea has its number, the cylinder has another, and each is known to six decimal places and more.

@fig:awt-interval-of-hydrogen shows what the survey found for eight classes of materials.

::: figure fig:awt-interval-of-hydrogen {fig=f3-12-interval-of-hydrogen width=1}
The atomic weight of hydrogen in eight classes of materials, from the lowest to the highest value that the survey found. Computed from the deltas in [@usgsranges2002, table 3].
:::

A table has one box for hydrogen. In 1999 it said 1.00794(7) [@usgsranges2002, p. 4]. This is the short way to write $1.00794 \pm 0.00007$, so from 1.00787 to 1.00801. Our cylinder is not even in it. But a wider ± would not cure the entry, because the sign itself tells the wrong story. We have learned to read it like this: there is one true value, the best guess is in the middle, and the rest is our doubt. Here is no such value and no such doubt. Hydrogen from the sea and hydrogen from the cylinder are two different things.

So today the box has two numbers, [1.00784, 1.00811]. They are the ends of the range that ordinary matter covers, and no number between them is better than the others.

::: definition def:awt-standard (What the table promises) {lean="none: a convention for a table, with nothing to prove"}
The **standard atomic weight** of an element belongs to all its *normal materials* and not to one sample. When it is an interval, it says: take a normal material, and the atomic weight of the element in it lies between these two ends.

It is not the uncertainty of a measurement. It has no best value in the middle. And it makes no promise for materials that were changed on purpose or by a rare accident of nature.
:::

What is normal? The commission that makes the table has a sentence for it. A normal material comes from the Earth and "is a reasonably possible source for this element or its compounds in commerce, for industry or science". It is not studied for "some extraordinary anomaly". And its isotopes were not changed much "in a geologically brief period" [@possolo2015, example E33]. Sea water is normal, and so are the juice and the gas in the cylinder. Heavy water from a factory is not. No table can protect you from a bottle that somebody has sorted atom by atom.

::: example ex:awt-ends (What stands at the ends?)
The interval of hydrogen goes from 1.00784 to 1.00811. How many heavy atoms are there in a million at each end, and what are the deltas?

*Solve.* Go backwards along @der:awt-from-delta. The share is $x = (A_\mathrm{r} - 1.0078250)/1.0062768$, as in @eq:awt-share. The ratio is $x/(1-x)$, and @eq:awt-delta gives the delta.

| | Lower end | Standard water | Upper end |
| -------- | ----- | ----- | ----- |
| $A_\mathrm{r}$ | 1.00784 | 1.0079817 | 1.00811 |
| Heavy atoms in a million | about 15 | 156 | about 283 |
| $\delta$ | about $-900$ ‰ | 0 | about $+820$ ‰ |

*Look back.* The deltas can only be round numbers. The ends are printed with five decimals, and half a unit of the last one is already 32 ‰. From one end to the other the number of heavy atoms grows by a factor of nearly 20, and the atomic weight by 0.03 percent. Both are true. The heavy atoms are so few that even this hardly moves the mean. @fig:awt-heavy-atoms-at-the-ends shows both.

*A gap that we leave open.* The survey of 2002 stops at $-836$ ‰ on one side, close to the lower end. On the other side its table ends with $+180$ ‰, in the hydrogen of the air, and this is only 1.00801. The text of the survey tells of one strange water from a well in a French gas field, with $+375$ ‰, and even this is only 1.00804 [@usgsranges2002, p. 5]. So a material near the upper end came later. We found no open page that names it.
:::

::: figure fig:awt-heavy-atoms-at-the-ends {fig=f3-12-heavy-atoms-at-the-ends width=1}
The heavy atoms in a million hydrogen atoms, at the two ends of the interval and in the standard water. The other atoms are not drawn. The bars below show the three atomic weights. They do differ, by less than the line around a bar is thick.
:::

## Measured well, and still wide {#sec:awt-measure-or-nature}

If you see [1.00784, 1.00811], you may think that hydrogen is hard to measure. It is the other way round. The interval is wide because the measurements are so good. A rough instrument would not see that the cylinder and the sea are different, and one number with a ± would do.

@fig:awt-measure-or-nature compares both widths for seven elements. For hydrogen the range of nature is 1700 times as wide as the usual scatter of one measurement. If the interval were a road of one kilometre, a measurement would find your place on it to 60 centimetres.

::: figure fig:awt-measure-or-nature {fig=f3-12-measure-or-nature width=0.85}
The usual scatter of one measurement, and the width of the interval in the table. Each step to the right is a factor of 10. The scatter of the deltas is from [@usgsranges2002], and it is computed as an atomic weight as in @der:awt-from-delta.
:::

Fourteen elements have an interval today (@fig:awt-interval-elements). Is there an order in it? Many of them are light, from hydrogen to chlorine. For a light atom one more neutron makes a large difference in mass, so any process that sorts by mass has an easy job. Life, rain and rock sort hydrogen, carbon, nitrogen and oxygen every day. Three heavy elements have an interval as well, and for lead the reason is another one. It comes in the next section.

::: figure fig:awt-interval-elements {fig=f3-12-interval-elements width=1}
The elements with an interval as their standard atomic weight.
:::

An element can also move from one group to the other, when somebody finds a material that nobody had looked at. @fig:awt-table-changes shows five entries that were once a value with a ±. The older entry always lies inside the interval of today. In argon you can see how blind one number can be. The entry 39.948(1) is good for argon from the air. In some rocks and gases argon is so different that the range of today is 85 times as wide.

::: figure fig:awt-table-changes {fig=f3-12-table-changes width=0.85}
An older entry, in brown, drawn on the interval of today. The entries of hydrogen, carbon and chlorine are from the table of 1999 [@usgsranges2002], those of argon and lead from the review of 2013 [@nistisotopes2015].
:::

## One number out of an interval {#sec:awt-one-number}

You still need a number for your calculator. If you know your sample, take its own atomic weight. If you know nothing, you are where we were with the step of a scale (@sec:val-one-number-for-the-step): the value lies between two ends, and no place between them is better than another.

::: derivation der:awt-interval (A value and an uncertainty from an interval) {lean="none: the flat shape of der:val-step with other letters"}
Let the interval go from $a$ to $b$, and let every place in it be equally likely. This is the flat shape of @der:val-step, and $b - a$ is the step. So take the middle, and
$$ A_\mathrm{r} = \frac{a + b}{2}, \qquad u(A_\mathrm{r}) = \frac{b - a}{\sqrt{12}}. $$ {#eq:awt-interval}
For hydrogen this gives 1.007975 with $u = 0.00027/\sqrt{12} = 0.00008$.
:::

"Equally likely" is a choice that we make because we know no better. @fig:awt-interval-of-hydrogen shows that it is not how matter is spread: far more hydrogen sits in the sea than in all cylinders together. So if your sample is a water, you do know better. All natural waters in the table of the survey lie between 1.00790 and 1.00800, and @eq:awt-interval with these ends gives an uncertainty of 0.00003.

Many tables print one short number beside the interval or in place of it. For hydrogen it is 1.0080, and for chlorine 35.45. These are good enough for nearly everything, and the interval is the reason why they have so few digits: more digits would promise something about your bottle that nobody knows.

::: check chk:why-an-interval
1. A student reads [15.99903, 15.99977] for oxygen and says: "They measured it several times and got results between these numbers." What was found in fact?
2. The rivers of the United States have deltas from $-198$ to $+12$ ‰. What part of the interval of hydrogen do they use?
3. You buy boric acid in which the light isotope of boron has been taken out for a reactor. May you use the interval of the table?
4. Which gives you more: a measurement of the atomic weight of hydrogen in *your* bottle, or a better measurement of the interval?
:::
