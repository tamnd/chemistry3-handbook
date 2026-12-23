---
title: Moseley puts them in order
---

Put the elements in a row by the mass of their atoms, the light ones first. At nickel and cobalt something goes wrong. The mean mass of a nickel atom is 58.69 u and that of a cobalt atom is 58.93 u [@ciaaw2026], so nickel should come first. But nickel behaves like palladium and platinum, and so its place is behind cobalt. In 1913 chemists put the two in the order of their chemistry. They could not say what they were counting.

Henry Moseley, who worked in Rutherford's laboratory in Manchester, looked for a number that one can read from the atom itself.

## Two lines for each metal {#sec:nuc-two-lines-for-each-metal}

When fast electrons hit a piece of metal in an empty tube, the metal sends out X-rays. X-rays are light, but their waves are some thousand times shorter than those of the light that you see. Moseley let them fall on a crystal and put a photographic plate where the crystal sent them. A crystal does for X-rays what a prism does for sunlight. It sends each wavelength away at an angle of its own.

::: experiment xp:nuc-moseley-plates (Ten metals, one after the other)
Moseley put the metals into the tube one by one, and he exposed a plate for about five minutes each time [@moseley1913]. Each plate had two sharp dark lines, a strong one and a weak one. From the angle of a line he computed its wavelength.
:::

Before you look at the plates, make a guess. Ten metals from calcium to zinc have different colours, melt at different temperatures, and react in ten different ways. What will their lines do? Look at @fig:nuc-x-ray-staircase.

::: figure fig:nuc-x-ray-staircase {fig=p1-04-x-ray-staircase width=0.85}
The two lines of ten metals, drawn at the angles in [@moseley1913, Table I]. Scandium is in the row, but he had no plate of it.
:::

These lines know nothing of colour or melting point. They go down a staircase, and each element has the same two lines as its neighbour, one step further. Between calcium and titanium the lines jump over two steps at once, because one element is missing there.

## A line that counts {#sec:nuc-a-line-that-counts}

How large is a step? The angles and the wavelengths do not change by equal amounts. So try the frequency $\nu = c/\lambda$, where $c$ is the speed of light. Take every second element, with the wavelengths of the strong line in [@moseley1914, Table I]:

| | Ca | Ti | Cr | Fe | Ni | Zn |
| --- | --- | --- | --- | --- | --- | --- |
| Place in the row | 20 | 22 | 24 | 26 | 28 | 30 |
| Wavelength $\lambda$, pm | 336.8 | 275.8 | 230.1 | 194.6 | 166.2 | 144.5 |
| Frequency $\nu$, $10^{17}$ Hz | 8.90 | 10.87 | 13.03 | 15.41 | 18.04 | 20.75 |
| Root $\sqrt{\nu}$, $10^{8}\,\sqrt{\text{Hz}}$ | 9.43 | 10.43 | 11.41 | 12.41 | 13.43 | 14.40 |

The frequency climbs faster and faster: first by 1.97, at the end by 2.71. A thing that grows like this may be a square, so take the square root. Now look at the last line. It goes up by 1.00, 0.98, 1.00, 1.02 and 0.97. Two places in the row make a step of about 1, and it is the same step from calcium to zinc. @fig:nuc-moseley-line shows all elements for which he had this line. We write $Z$ for the place in the row.

::: figure fig:nuc-moseley-line {fig=p1-04-moseley-line width=0.85}
The root of the frequency of the strong line, in $10^8\,\sqrt{\text{Hz}}$, for 21 elements [@moseley1914, Table I]. The blue line is the best straight line through the first fourteen points.
:::

::: law law:nuc-moseley (The law of Moseley) {evidence=xp:nuc-moseley-plates lean="none: a law found by measurement"}
For the strongest X-ray line of this family, the root of the frequency is a straight line in $Z$:
$$ \nu = \nu_1\,(Z - \sigma)^2. $$ {#eq:nuc-moseley}
The numbers $\nu_1 = \qty{2.459e15}{Hz}$ and $\sigma = 0.963$ are the same for all elements from aluminium to zinc.
:::

The law has its limits. From yttrium on, the points climb a little above the line. For silver, at the place 47, the line would give 47.6. Moseley saw this too, and he did not hide it.

Turn the law around, and an X-ray line tells you the place of an element. For cobalt it gives 27.00 and for nickel 28.05. So cobalt comes first, as the chemists had said, and the mass was the wrong thing to count. @fig:nuc-weight-order-fails shows both ways to put the same six points in a row.

::: figure fig:nuc-weight-order-fails {fig=p1-04-weight-order-fails width=1}
The root of the frequency, in $10^8\,\sqrt{\text{Hz}}$, for six metals. (a) Over the atomic weight that was in use in 1913, nickel is too high and cobalt too low. (b) Over the place in the row all points are on one line.
:::

## What is counted? {#sec:nuc-what-is-counted}

A number that grows by one from each element to the next must count something in the atom. Rutherford had found a positive centre, and Antonius van den Broek had proposed that its charge grows by one unit from element to element. Moseley put the two together: $Z$ is the number of positive units in the nucleus [@moseley1913, p. 1031]. This is the [atomic number]{.idx} that you know from the periodic table, the number of protons.

Note the step from a measurement to a meaning. The plates show that something goes up by equal steps. That it is the charge of the nucleus is a conclusion, and a good one. The line comes from an electron close to the nucleus, and such an electron must feel the charge there. It does not feel all of it. Another electron near the nucleus hides about one unit, and this is why $\sigma$ is close to 1. Chapter 8 comes back to electrons that hide the nucleus from each other.

With this, the 79 of the last section has its source. The X-ray lines of gold put it at the place 79 [@moseley1914, Table II]. Rutherford's guess had been about 100.

## The empty places {#sec:nuc-the-empty-places}

If the elements are counted and not weighed, then one can see where one is missing. For the heavier elements Moseley used a second family of lines, and in three places the step was twice as high, as you see in @fig:nuc-gap-at-43.

::: figure fig:nuc-gap-at-43 {fig=p1-04-gap-at-43 width=1}
Three pieces of the line of the second family [@moseley1914, Table II]. The upright axis is again the root of the frequency. A ring is halfway between two neighbours. We left out number 59, because he could not see its line apart from one of number 57.
:::

::: example ex:nuc-moseley (Foretell the line of an element)
Moseley had no scandium. Where should its strong line be? Scandium has $Z = 21$.

*Solve.* Put the law into $\lambda = c/\nu$:
$$ \lambda = \frac{\const{c}}{\qty{2.459e15}{Hz} \times (21 - \qty{0.963}{})^2} = \qty{3.037e-10}{m}. $$

*Look back.* This is 303.7 pm, between calcium with 336.8 pm and titanium with 275.8 pm. The line has been measured since then, at 303.1 pm [@nistxray2026]. The law, made from other elements, was right to 0.2 percent.
:::

So one can look for a missing element with its lines in hand. Moseley wrote that "three, and only three" elements were still to be found between aluminium and gold: numbers 43, 61 and 75 [@moseley1914, p. 712]. Number 75, rhenium, was discovered by its X-ray lines in 1925 [@ciaaw2026].

But his count was not right. He had believed a report that thulium was two elements, and he gave it the places 69 and 70. This pushed ytterbium and lutetium one place too high, and lutetium sat at 72. In truth 72 was empty. Dirk Coster and George de Hevesy found hafnium there in 1923 [@ciaaw2026]. The law was good, and one entry in the list was bad. Moseley could not repair it. He fell at the Dardanelles in the First World War [@nobel1924].

What had to go this time? The mass had to give up its place as the number that says which element an atom is. Now an old question comes back, and it is worse than before. If $Z$ goes up by equal steps, why do the masses not do the same? And how can cobalt, with one charge less, be heavier than nickel?

::: check chk:moseley-puts-them-in-order
1. A metal has its strong line at 154.9 pm. Find $Z$ with @eq:nuc-moseley. Which metal is it?
2. The strong lines of molybdenum ($Z = 42$) and ruthenium ($Z = 44$) are at 72.1 pm and 63.8 pm. Estimate the line of element 43. Why is the mean of the two wavelengths not the best way?
3. Tellurium has a larger atomic mass than iodine and stands in front of it. What do you expect for the X-ray lines of the two?
4. Someone says: "Moseley saw the protons on his plates." What did he see, and what did he conclude?
:::
