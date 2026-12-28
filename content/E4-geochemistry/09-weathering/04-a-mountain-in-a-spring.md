---
title: A mountain in a spring
---

Beside a melting bank of snow in the Sierra Nevada a little water comes out of the ground. In a few weeks this spring will be dry. Lower down there is another one, and it runs all year. Snow, first spring, second spring: three samples of water, and between them lies nothing but granite. What did the rock put in?

## Snow and springs {#sec:wea-snow-and-springs}

In the early 1960s three geochemists of the geological survey of the United States took such samples at many places in these mountains: snow, 15 springs that run only while the snow melts, and 56 that run all year [@feth1964]. The figure and the table show the means. We changed milligrams into micromoles, because a balance of minerals counts atoms.

::: figure fig:wea-snow-spring {fig=e4-09-snow-spring-spring width=1}
Six dissolved substances in snow, in the short-lived springs and in the long-lived ones. Means of measured waters, data from [@feth1964].
:::

| µmol in one litre | $\ce{SiO2}$ | $\ce{Ca^2+}$ | $\ce{Mg^2+}$ | $\ce{Na+}$ | $\ce{K+}$ | $\ce{HCO3-}$ | $\ce{SO4^2-}$ | $\ce{Cl-}$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Snow | 2.7 | 10.0 | 7.0 | 20.0 | 8.2 | 47.2 | 9.9 | 14.1 |
| Short-lived springs | 273.0 | 77.6 | 28.8 | 131.8 | 27.9 | 327.8 | 10.4 | 14.1 |
| Long-lived springs | 409.4 | 259.5 | 69.9 | 258.8 | 40.2 | 894.8 | 24.8 | 29.9 |

Table: Mean waters of the Sierra Nevada, computed from the milligrams in [@feth1964]. Silica is written as $\ce{SiO2}$, as in the source. In water it is $\ce{H4SiO4}$, mole for mole the same.

Read the columns before you compute. Snow has nearly no silica, and the first spring has a hundred times as much. So silica comes from the rock. Chloride is the opposite case: the first spring has as much as the snow. The granite gave hardly any. If chloride only travels along, it also tells how much water has dried up, because drying up raises it. Such a guest is called a *tracer*. But here the authors warn us. Clay in slightly sour water can hold chloride back. Nearly half of their samples of ground water had no more chloride than the mean snow, though the air of these mountains can dry up much water. So they could not say how much had gone [@feth1964].

::: figure fig:wea-snow-goes {fig=e4-09-where-the-snow-goes width=1}
Two ways of the same melted snow. The short one goes through the soil and the rotten rock, the long one goes through cracks in the granite. Drawn, not to scale.
:::

Water of the first kind goes only some ten to a hundred metres, and that takes from less than an hour to about a day. How can it get so much silica in a day? It does not. The soil is wet for two or three months. Thin films of water sit on the grains for all this time and fill up, and then the melting snow pushes them out [@feth1964]. The spring gives you old water.

## The balance {#sec:wea-balance}

Now read the spring backwards. The rock has four minerals that matter: quartz, a plagioclase between oligoclase and andesine, potassium feldspar and biotite. For a first try, leave quartz out, because it is slow. Let the other three turn into kaolinite completely.

For the biotite we use its magnesium form, $\ce{KMg3AlSi3O10(OH)2}$. Its iron stays behind as rust, so the water does not tell us about it:
$$ \ce{2 KMg3AlSi3O10(OH)2 + 14 H+ + H2O -> Al2Si2O5(OH)4 + 2 K+ + 6 Mg^2+ + 4 H4SiO4} . $$ {#eq:wea-biotite}
The 14 hydrogen ions come from 14 carbon dioxide molecules, and 14 hydrogencarbonate ions stay in the water. That is seven for each biotite.

::: example ex:wea-snow-to-spring (From the snow to the first spring)
*Question.* How much plagioclase, biotite and potassium feldspar have reacted for one litre of the short-lived spring? And does the silica come out right?

*Work.* First subtract the snow. The litre has gained, in µmol: sodium 111.8, calcium 67.6, magnesium 21.8, potassium 19.7.

Sodium and calcium come from the plagioclase. That makes $111.8+67.6 = \qty{179.4}{\micro mol}$ of it, and the calcium share is $67.6/179.4 = 0.38$. The mineral is an An38.

Magnesium comes from the biotite, three for each formula: $21.8/3 = \qty{7.3}{\micro mol}$. This brings 7.3 of potassium along. The rest of the potassium, 12.4, comes from potassium feldspar.

Now the silica. In the sodium part of a plagioclase, two silica go into the water for each sodium (@eq:wea-albite), and in the calcium part none (@eq:wea-anorthite). Biotite and potassium feldspar give two for each formula:
$$ 2\times\qty{111.8}{} + 2\times\qty{7.3}{} + 2\times\qty{12.4}{} = 263 . $$

*Check.* We did not use the silica to find the three amounts. So it is free to disagree. The litre gained 270.3 µmol of silica, and we expect 263. That is a difference of 3 percent.

*What it means.* Three minerals and one kind of clay are enough to explain the first spring. And the plagioclase that the water asks for, An38, is a real one: under the microscope the rocks had An26 to An40 [@feth1964].
:::

::: figure fig:wea-balance {fig=e4-09-balance-of-a-spring width=1}
The balance of one litre in µmol. Each mineral gives what its equation says. The last rows compare the sum with the measured gain. The silica was not used to find the amounts.
:::

## Feldspar does the work {#sec:wea-feldspar-works}

Of the 263 µmol of silica, 224 come from the plagioclase. That is 85 percent. Quartz does not appear in the balance, though some of these rocks are 40 percent quartz.

::: figure fig:wea-feldspar-works {fig=e4-09-feldspar-does-the-work width=1}
Where the silica of the first spring comes from, by our balance. Quartz has the most silica of all and gives the least.
:::

You could have guessed this with @fig:wea-ladder. The plagioclase of these rocks lives for some tens of thousands of years in the beaker, potassium feldspar for some hundred thousand, quartz for tens of millions. A water carries what is *quick*, not what there is much of.

Now look at the acid. For each positive charge one hydrogencarbonate should have come into the water, and for each of these one carbon dioxide.

::: example ex:wea-carbon-in-a-litre (The carbon dioxide in a litre)
*Question.* How much carbon dioxide has the first spring taken up in its rock, for each litre?

*Work.* The gain of positive charge is
$$ \qty{111.8}{} + \qty{19.7}{} + 2\times\qty{67.6}{} + 2\times\qty{21.8}{} = \qty{310}{\micro mol} , $$
and that is 310 µmol of carbon dioxide. With 44.0 g/mol it is 13.7 mg.

*Check.* The measured gain of hydrogencarbonate is 281 µmol, ten percent less. The analysis of the snow has 20 µmol more negative charge than positive, and its authors say that the hydrogencarbonate of snow is hard to measure. This is a gap of the right size and sign.

*What it means.* Clean rain brings 17 µmol of carbon dioxide in a litre (@ex:wea-one-litre). The spring has used up 18 times as much. The snow cannot have brought it. It comes from the air in the soil, and so from roots and small living things. The geochemists said it in one sentence: "The soil must be the source of virtually all the carbon dioxide" [@feth1964]. Without life above it, granite would weather more slowly.
:::

## What the long way adds {#sec:wea-the-long-way}

The long-lived springs have three times as much hydrogencarbonate as the short-lived ones, but only one and a half times as much silica. If the same minerals went on to make the same clay, both would grow by about the same factor. So something has changed on the long way.

The mean chloride doubles as well. This looks like drying up, but the high values of some springs make this mean. Put the springs in a row by their chloride: the one in the middle has 0.45 mg in a litre, and the snow in the middle of its own row has 0.4. The source found nearly all the high values where the rock has a fault. There, it says, water from the deep with more chloride seems to mix in [@feth1964].

For the acid and the silica the source names two things. The water in the deep cracks gets no new carbon dioxide, so its acid runs out. And silica stops rising at about 25 mg in a litre. Some of the clays near these springs are not kaolinite but kinds that keep more silica. In a problem of this chapter you ask the second spring yourself, with the same three steps, and you find two places where the simple balance no longer fits.

A balance says less than it seems to. It says "these three minerals *can* give this water". Hornblende, another dark mineral of these rocks, has calcium and magnesium as well. A trace of calcite in a crack gives much calcium in a short time. The balance is a question to the rock, and the microscope and the X-rays have to answer it.

::: figure fig:wea-check-rock {fig=e4-09-check-which-rock-is-above width=1}
Two springs, invented. Which of them comes from a limestone, and which from a granite?
:::

::: check chk:wea-a-mountain-in-a-spring
1. Which of the two springs in @fig:wea-check-rock comes from a granite? Name two signs.
2. In a spring you find twice as much chloride as in the snow, and no rock with chloride is near. Name two things that may have happened to the water on its way.
3. A plagioclase with only calcium becomes kaolinite. How much silica goes into the water? What would the first spring look like if all its plagioclase were of this kind?
4. Quartz makes up a third of a granite and gives nearly no silica to the spring. Say in one sentence why this is no contradiction.
:::
