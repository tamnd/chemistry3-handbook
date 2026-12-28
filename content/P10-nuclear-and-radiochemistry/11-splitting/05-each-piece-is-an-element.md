---
title: Each Piece Is an Element
---

A split takes less time than anything you can imagine. What comes after it takes centuries. Two hundred pieces are born from a hundred splits, and nearly every one of them is *restless*. Why? And who is still awake when you come back after a day, after a year, after a hundred years?

## Too many neutrons {#sec:spt-too-many}

Remember the valley on the map of the nuclides (@def:nls-valley-of-stability). It bends. Light nuclei want about as many neutrons as protons, heavy ones want many more (@sec:nls-band-bends).

::: example ex:spt-too-many-neutrons (A heritage that does not fit)
*The question.* How many neutrons are there for each proton in the nucleus that parts, and how many do its pieces want?

*Work.* Uranium-236 has 92 protons and 144 neutrons, and $144/92 = 1.57$. The heaviest stable barium is barium-138, with $82/56 = 1.46$. The heaviest krypton that lasts is krypton-86, with $50/36 = 1.39$.

*Look back.* The pieces inherit 1.57 and want 1.4 to 1.5. The two or three neutrons that fly free are not nearly enough to settle this. Our barium-144 has 88 neutrons, and that is six more than barium-138.
:::

::: figure fig:spt-above-valley {fig=p10-11-above-the-valley width=1}
A part of the map of the nuclides, protons up and neutrons to the right, with a small picture of the whole. The pieces at their birth [@iaealivechart2026] lie beside the valley, on the side with too many neutrons.
:::

A nucleus with too many neutrons turns one of them into a proton and sends out a beta. It climbs one element up, and its mass number stays. If that is not enough, it does it again. Meitner and Frisch saw this at once: "Probably each part will thus give rise to a chain of disintegrations" [@meitnerfrisch1939].

## Down the stairs {#sec:spt-walk}

Follow the mass number 137. Here are its last four stairs. At each step one electron leaves, and we do not write it.

<!-- chb:allow Q003 a staircase of beta decays; the text says that the electrons are not written -->
$$\ce{^{137}_{53}I ->[\text{24.5 s}] ^{137}_{54}Xe ->[\text{3.8 min}] ^{137}_{55}Cs ->[\text{30 a}] ^{137}_{56}Ba}$$

An iodine becomes a gas, the gas becomes a soft metal, and in the end there is plain barium that lasts for ever. Four elements, and each one is another sort of chemistry.

::: figure fig:spt-walk {fig=p10-11-walk-to-stable width=1}
Three stairs, with the mass numbers 95, 137 and 140, and the half-lives [@iaealivechart2026]. The steps near the valley are the slow ones.
:::

The first steps take seconds, for they start far from the valley and much energy comes out. The last step before the bottom is the slowest, as a rule. So after a few hours most of the pieces have collected on a few *landings*, and there they wait. Caesium-137 is such a landing, with 30 years. The slow one sets the pace (@sec:clk-pace).

This is why a table of the yields can name one nuclide for a whole chain. The 6.22 atoms of caesium-137 were not born as caesium. Most of them were iodine or xenon first.

## Sorted by a chemist {#sec:spt-sorted}

Now put the pieces into the Periodic Table.

::: figure fig:spt-table {fig=p10-11-pieces-in-the-table width=1}
The elements of the pieces at the moment of their birth. The darker, the more atoms. Two dark patches stand in the table, and between them and around them it is light.
:::

The table is a map of behaviour, and so it says at once who will go where.

- *Gases.* Krypton and xenon bind to nothing. They go wherever a gap is open.
- *Easily carried off.* Iodine forms vapour, and it dissolves as iodide.
- *Like the minerals in food.* Caesium stands two places below potassium and has the same charge, and strontium stands below calcium. Water carries both as ions, and living things take them in, since they cannot tell the relatives apart well.
- *Those that stay.* Zirconium, niobium, molybdenum, cerium and the other rare earths form solid oxides that hardly dissolve. Most of them stay where they are, with some exceptions.

::: figure fig:spt-food {fig=p10-11-look-like-food width=1}
Three pieces that a living thing mistakes for something it needs. Caesium takes the place of potassium and strontium that of calcium. Iodine *is* iodine: the active kind and the plain one have the same chemistry.
:::

So the harm or harmlessness of a piece is not written in its yield. It depends on the kind of its rays, on its half-life *and* on its chemistry. Chapter 14 follows caesium and strontium through air, soil and milk, with measured numbers. This chapter stays with the clock.

## Who counts when? {#sec:spt-who-counts}

At one moment, let $n$ nuclei split. They leave $nY$ atoms of a certain piece. For its activity you need only its decay constant (@eq:clk-activity and @eq:clk-exponential):

$$\mathcal{A}(t) = n\,Y\,\lambda\,\mathrm{e}^{-\lambda t}.$$ {#eq:spt-chain}

Here $Y$ is the yield for *one* split, and we have made a small mistake on purpose. The quick stairs above a landing are taken as already done. After a day this is good to within a tenth for the seven pieces of the table. (The largest gap is that of iodine, because a part of its mass line still waits one stair above it.)

| Piece | Half-life | $Y$ | after 1 day | 30 days | 1 year | 10 years | 100 years |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| molybdenum-99 | 65.9 h | 0.0613 | *139,000* | 92 | 0 | 0 | 0 |
| iodine-131 | 8.03 d | 0.0288 | 26,400 | 2,160 | 0 | 0 | 0 |
| barium-140 | 12.75 d | 0.0631 | 37,600 | *7,780* | 0 | 0 | 0 |
| zirconium-95 | 64.0 d | 0.0650 | 8,060 | 5,890 | 156 | 0 | 0 |
| cerium-144 | 285 d | 0.0547 | 1,540 | 1,430 | *634* | 0.2 | 0 |
| caesium-137 | 30.1 a | 0.0622 | 45 | 45 | 44 | *36* | *4.5* |
| strontium-90 | 28.9 a | 0.0573 | 44 | 43 | 43 | 34 | 4.0 |

: Activity in Bq for each million million ($10^{12}$) splits at time zero, computed with @eq:spt-chain from the yields and half-lives of the data service [@iaealivechart2026]. The largest number of each column is in italics. A zero means less than 0.01.

::: figure fig:spt-who-counts {fig=p10-11-who-counts-when width=1 interactive=who-counts-when}
The seven pieces against time, on scales with equal factors. Each curve is flat until about its mean life, and then it falls. Move the slider from an hour to three hundred years, and see who is on top. Model, with measured yields and half-lives.
:::

It is a relay race. Molybdenum leads for a week, barium for a month, zirconium until the seventh month, cerium until the end of the fourth year. After that only two of the seven are left, caesium and strontium, side by side. Why does the lead change hands like this?

::: derivation der:spt-who-counts (The leader at time t)
Take many pieces with the same yield and all sorts of decay constants. At the time $t$ the activity is $\mathcal{A} = nY\lambda\,\mathrm{e}^{-\lambda t}$. For which $\lambda$ is it largest? Take the logarithm, $\ln \lambda - \lambda t + \text{constant}$, and find where its slope against $\lambda$ is zero:
$$\frac{1}{\lambda} - t = 0, \qquad \text{so} \qquad \lambda = \frac{1}{t}, \quad \tau = t.$$
The leader at the time $t$ is the piece whose mean life is $t$.
:::

Those who live shorter have already spent themselves. Those who live longer hold back. After thirty days look for a mean life near thirty days. The table offers 18 days (barium) and 92 days (zirconium), and these two are in front.

::: example ex:spt-after-three-centuries (After three centuries)
*The question.* Which share of the caesium-137 and the strontium-90 is left after 300 years?

*Guess first.* Three hundred years are about ten half-lives.

*Work.* For caesium $300/30.08 = 9.97$ half-lives, so $0.5^{9.97} = 0.00099$. For strontium $300/28.91 = 10.4$, and $0.5^{10.4} = 0.00075$.

*Look back.* A thousandth of the one, and less than a thousandth of the other. For these two, three centuries are the measure. But not all pieces are gone then. Technetium-99, with a yield of 6.13 for 100 splits, has a half-life of 211,000 years. It was never in front, and it is nearly all still there.
:::

::: figure fig:spt-check-time {fig=p10-11-check-sort-by-time width=1}
For @chk:spt-sort. Three moments on the scale of time, and four pieces without their names.
:::

::: check chk:spt-sort
Look at @fig:spt-check-time.

1. Which piece leads after one hour, which after a month, which after a century?
2. Two pieces have the same yield. One has a half-life of 1 day, the other one of 100 days. What is the ratio of their activities at the start?
3. Barium-140 becomes lanthanum-140, with 1.68 days. A month later, is there more activity of barium or of lanthanum? (@sec:clk-pace.)
4. In which group of the Periodic Table do you look for a piece that travels like potassium?
:::

*A look back.* Each piece has an address on the map, a set of stairs and a place in the Periodic Table. From these three you can say what it is, how long it lasts and where it likes to go. This is all that a chemist wants to know, and it can be read from two tables.
