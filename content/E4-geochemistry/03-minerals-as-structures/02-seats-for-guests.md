---
title: Seats for Guests
---

The label says \ce{Mg2SiO4}. An analysis of the same green crystal finds iron in it, some nickel, a little manganese. Is the crystal dirty? Is the label wrong? Neither. We have to read the formula in another way.

## A formula is a plan of seats {#sec:gst-plan-of-seats}

Think of a theatre. Its plan says how many seats there are and of which kind. It does not say who comes tonight. The formula of a mineral is such a plan. In olivine there are, for each four oxygens, two larger seats and one small one. In the larger seats six oxygens are the neighbours, and in the small one there are four.

::: figure fig:gst-seats {fig=e4-03-a-formula-with-seats width=1}
The formula of an olivine as rows of seats. The upper row has twenty seats among six oxygens, and the lower one has ten seats among four. The guests of the upper row change from crystal to crystal. The number of seats does not. The mix is an example: 18 magnesium and 2 iron. A nickel would come only once in more than 200 seats.
:::

A crystal of olivine with 18 magnesium and 2 iron ions in twenty seats has the formula \ce{Mg_{1.8}Fe_{0.2}SiO4}. No ion is cut into pieces here. The numbers are means over many seats, and which guest sits where is a matter of chance, as in every solid solution (@def:fex-solid-solution).

::: definition def:gst-ionic-substitution (Ionic substitution) {lean="none: a definition, with nothing to prove"}
In an **ionic substitution** an ion takes the seat of another ion in a crystal. The kind of the seat and the number of its neighbours stay as they are.
:::

For the most common pair of guests geologists have a short sign. $\mathrm{Fo}$ is the share of magnesium among the two metals, in percent of the ions:

$$ \mathrm{Fo} = 100\times\frac{n(\ce{Mg})}{n(\ce{Mg}) + n(\ce{Fe})}. $$ {#eq:gst-fo}

The letters come from *forsterite*, the name of the magnesium end. Our example is Fo90. The iron end, \ce{Fe2SiO4}, has the name fayalite and is Fo0.

## How large is a guest? {#sec:gst-radii}

An ion has no sharp edge. Its radius in a table comes from many measured distances between ions, with one agreement about the size of oxygen (@sec:pul-three-radii). So the radii are good for comparing, and a single one of them says little. We use the table of Shannon [@shannon1976], which we read in a copy [@shannonpymatgen2023].

| Ion | Charge | 4 neighbours | 6 neighbours | 8 neighbours | 12 neighbours |
| --- | ---: | ---: | ---: | ---: | ---: |
| Si | 4+ | 26 | 40 | | |
| Al | 3+ | 39 | 53.5 | | |
| Fe | 3+ | 49 | 64.5 | 78 | |
| Ni | 2+ | | 69 | | |
| Mg | 2+ | 57 | 72 | 89 | |
| Co | 2+ | | 74.5 | 90 | |
| Fe | 2+ | 63 | 78 | 92 | |
| Mn | 2+ | | 83 | 96 | |
| Ca | 2+ | | 100 | 112 | 134 |
| Eu | 2+ | | 117 | 125 | |
| Sr | 2+ | | 118 | 126 | 144 |
| Pb | 2+ | | 119 | 129 | 149 |
| Ba | 2+ | | 135 | 142 | 161 |
| Na | 1+ | | 102 | 118 | 139 |
| K | 1+ | | 138 | 151 | 164 |

All numbers are in pm, and the ions of iron, cobalt and manganese are those with many unpaired electrons. Oxygen has 138 with four neighbours and 140 with six. An empty place means that we do not use the value, and not that there is none.

Read the table in both directions. Down a column, ions differ. Along a row, one and the same ion grows when it has more neighbours, because they push one another away. So never take a radius from one column and compare it with a radius from another one.

::: figure fig:gst-radii {fig=e4-03-radii-on-a-line width=1}
Fourteen ions with six neighbours, all to one scale, with their radii in pm. Upper row: charge 2+. Lower row: other charges. The ring in the corner is an oxygen of the same scale.
:::

## Fifteen percent {#sec:gst-fifteen}

Compare a guest with the ion whose seat it takes:

$$ \text{misfit} = \frac{r_\text{guest} - r_\text{host}}{r_\text{host}}. $$ {#eq:gst-misfit}

A rule of thumb says: up to about 15 percent the guest finds places in plenty, and beyond it the places get rare. M2 has called it a warning and not a border (@sec:fex-three-rules). It is the first of the questions that you ask, and the second one is the charge: does the guest bring the same as the host?

::: example ex:gst-nickel-and-barium (Four guests for one seat)
Can nickel, iron, calcium and barium take a seat of magnesium in olivine? All have the charge 2+, and the seat has six neighbours. How large are the misfits?
$$ \text{Ni: } \frac{69-72}{72} = -4\,\%, \quad \text{Fe: } \frac{78-72}{72} = +8\,\%, \quad \text{Ca: } \frac{100-72}{72} = +39\,\%, \quad \text{Ba: } \frac{135-72}{72} = +88\,\%. $$
Nickel and iron are inside the rule. Calcium is far outside, and barium has nearly twice the radius of its host.

*Check.* Manganese has +15 percent and stands on the border. In olivines nickel and manganese are the usual extra elements with the highest shares [@wikipediaolivine2026], and this is what the rule would say.
:::

::: figure fig:gst-fifteen {fig=e4-03-fifteen-percent width=1}
Misfit of nine ions of charge 2+ in the seat of magnesium, from the table of radii. The band is the rule of thumb. Copper and zinc lie well inside it. Section 3 shows that they take the seat much less often than they should.
:::

The opening question has its first answer now. Nickel fits, and barium does not. But this is a yes and a no, and nature gives numbers. We come to them in Section 3.

## Iron for magnesium, all the way {#sec:gst-all-the-way}

Inside the band, how far can the exchange go? For iron in olivine it goes all the way. There are olivines with no iron, with a tenth, with nearly a half, and with nothing but iron. The skeleton stays the same, and the crystal only gets a little larger. X-ray measurements of five crystals show how much [@cod9016385; @cod9000166; @cod9000315; @cod9000167; @cod1000064].

| Iron in the seats, % | Mean distance from metal to oxygen, pm | Volume of one cell, nm³ |
| ---: | ---: | ---: |
| 0 | 211.2 | 0.2896 |
| 10 | 211.9 | 0.2919 |
| 29 | 213.0 | 0.2953 |
| 46 | 214.1 | 0.2983 |
| 100 | 216.9 | 0.3074 |

From one end to the other the distance grows by 5.7 pm. The radii of the table differ by 6 pm. So here the seat follows its guest nearly one to one. That is not always so. In garnet, magnesium sits among eight oxygens. When calcium takes all these seats, the radius grows by 23 pm and the distance by only 14 [@cod9000435; @cod9000439]. The aluminium and the silicon around the seat hold it back. The walls of a seat are stiff, and they can resist.

::: figure fig:gst-iron {fig=e4-03-iron-for-magnesium width=1 interactive=iron-for-magnesium}
Forty seats of olivine at three shares of iron. The guests are placed by chance (simulated), and the frame around them is the same each time. On the website you can move from Fo100 to Fo0 and watch the distance grow.
:::

## Where the rule fails {#sec:gst-rule-fails}

You will meet at least four cases that the rule of size and charge does not foretell.

- *Another size, and still at home.* An aluminium ion is 50 percent larger than a silicon ion among four oxygens, by the radii. It sits in tetrahedra all the same, in most of the crust. The numbers 39 and 26 exaggerate the difference. The distance from the ion to the oxygen, which is what the skeleton feels, is 177 pm against 164, or 8 percent more.
- *The right size, and still not at home.* Copper and zinc fit the seat in olivine better than iron does, and they enter less often. Their electrons gain more in another arrangement of neighbours (@sec:gst-measured).
- *The wrong charge, and still at home.* Sodium has 1+ and calcium has 2+. They exchange freely in plagioclase, because a second pair of ions pays the difference. This is Section 4.
- *A matter of temperature.* Hot crystals take guests that cold ones refuse. The two alkali feldspars show it (@sec:gst-too-large).

::: figure fig:gst-who-may-sit {fig=e4-03-check-who-may-sit width=1}
A seat and four ions for @chk:gst-who-may-sit. The host is magnesium with six neighbours, 72 pm.
:::

::: check chk:gst-who-may-sit
1. Compute the misfit of each ion in @fig:gst-who-may-sit.
2. Which one fits by size *and* charge?
3. Which one has the right size and would still need a partner?
4. An olivine has 87 magnesium and 13 iron ions in each hundred of its larger seats. What is its $\mathrm{Fo}$, and what is its formula?
:::
