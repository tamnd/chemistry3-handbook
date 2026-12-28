---
title: Where the Salt Goes
---

## The sea is no thick river {#sec:gwt-thick-river}

All springs end in the sea. The water comes back as rain. The salt does not. So it seems plain what the sea is: river water that has been boiled down by the sun, for a long time.

Test it with two sheets.

| mg/L | mean river | sea | sea divided by river |
|:--|--:|--:|--:|
| chloride | 5.75 | 19,000 | 3300 |
| sodium | 5.15 | 10,500 | 2000 |
| magnesium | 3.35 | 1350 | 400 |
| sulfate | 8.25 | 2700 | 330 |
| potassium | 1.3 | 390 | 300 |
| calcium | 13.4 | 410 | 31 |
| hydrogencarbonate | 52 | 142 | 2.7 |
| silica, $\ce{SiO2}$ | 10.4 | 6.4 | 0.62 |

Table: The mean river of the world and the sea, from [@hem1985], Tables 2 and 3.

If the sea were a thick river, the last column would have one number in all lines. It runs from 3300 down to 0.6. Boil the river down until its chloride is that of the sea. Then a litre would have to hold 44 *grams* of calcium. The sea has 0.41.

::: figure fig:gwt-sea {fig=e4-11-sea-is-no-thick-river width=1}
Out of 100 g of dissolved matter, how much is what? In the river hydrogencarbonate and calcium lead. In the sea it is chloride and sodium.
:::

So the question turns round. Why is there so *little* calcium in the sea, and so little silica? Rivers have brought them for billions of years. Something takes them out. For calcium and hydrogencarbonate you know it: shells, and later limestone (@eq:wea-shell). Silica goes into the tiny shells of diatoms, which are algae that live in glass houses [@hem1985].

## A time in the sea {#sec:gwt-time}

How long does an ion stay before something takes it out? Volume E2 has the rule for a store with a flow through it: what is in it, divided by what comes in a year (@def:wdg-residence-time, @eq:wdg-residence).

Both have the volume of the sea and the flow of the rivers in them, for each substance the same. The sea holds $1.335 \times 10^{21}$ L. Rivers bring back what the sea loses to the land as vapour: 434,000 km³ evaporate from it in a year, 398,000 km³ rain back on it, and 36,000 are left [@wikipediawatercycle2026]. The sea is $37{,}000$ years of river water. So
$$ \tau = \frac{c_\text{sea}}{c_\text{river}} \times \qty{37000}{}\ \text{years} . $$ {#eq:gwt-time}
The last column of the table above, times 37,000 years, is a column of times.

::: example ex:gwt-sodium-in-the-sea (How long does sodium stay?)
*Compute.* $10{,}500/5.15 = 2040$, and $2040 \times 37{,}000 = 7.6 \times 10^{7}$ years. A sodium ion stays 76 million years, as a mean.

*Compare.* An older table has 260 million years. Goldberg made it in 1963 [@hem1985, Table 7]. That is 3.4 times as long. Neither has an error in the arithmetic. They took different numbers for what comes in or goes out in a year.

*So how well is it known?* As "about a hundred million years". A second digit would be made up.

*A test.* The Earth is 4.5 billion years old. That is some 60 times as long as 76 million years. All the sodium of the sea has come and gone many times.
:::

::: figure fig:gwt-times {fig=e4-11-times-in-the-sea width=1}
Residence times of eight substances, on a scale of powers of ten. Filled: from @eq:gwt-time. Open: the older table of 1963, for the five elements that both have.
:::

Which stay long, and which do not? Chloride and sodium stay longest. Hardly any mineral wants them in water as thin as the sea, and no animal builds from them. Calcium has shells to go to, and stays a million years. Iron, in the older table, stays 140 years. It falls as a mud as soon as it can (@sec:rbd-iron-stops). Elements that solids like stay a short time, elements that water likes stay a long time.

## No hourglass {#sec:gwt-joly}

About 1899 the Irish geologist John Joly had a bright thought. Rivers bring sodium. The sea keeps it. So divide, and you have the age of the sea. He got 80 to 100 million years [@wikipediaageofearth2026].

You have done the same division a moment ago, and got nearly the same number. It was good work with the numbers of his time. The Earth is about fifty times older. Where is the fault?

*In the word "keeps".* Joly took the sea for an hourglass that only fills. But sodium also leaves the sea. Whole seas have dried up and become beds of salt. Water stays behind in the mud of the sea floor and is buried with it. Hot basalt at the bottom takes sodium in [@wikipediaseawater2026].

::: figure fig:gwt-sodium {fig=e4-11-sodium-in-sodium-out width=1}
Sodium comes in by the rivers and leaves by three ways. When as much leaves as comes, the store does not grow, and the division gives a time of stay and no age.
:::

For a store that has settled, the division tells how long a thing stays. For one that only fills, it tells how long it has been filling. The arithmetic is the same. Which of them it is, no division can tell you. You need another witness. Here the witnesses are old beds of salt and rocks that are billions of years old.

The time also has a use that Joly did not think of. It says how fast the sea *could* change. If the rivers brought twice the sodium from now on, nobody would notice it for millions of years. For something that stays only a hundred years, a change shows soon.

## When does the salt fall out? {#sec:gwt-salt-falls}

Of the three ways out, one can be computed. How far must the sun boil sea water down before table salt falls?

::: example ex:gwt-salt-from-the-sea (Sea water in a dry bay)
*Now.* Sea water has $19.0/35.45 = 0.536$ mol/L of chloride and $10.5/22.99 = 0.457$ mol/L of sodium. The product is 0.245.

*Full.* The solubility product of table salt is $10^{1.57} = 37$ [@parkhurst2013].

*The factor.* When the water shrinks to $1/n$, both concentrations grow by $n$ and the product by $n^2$. So $n^2 = 37/0.245 = 152$, and $n = 12$. Eleven of twelve litres have to go.

*Doubt.* We took concentrations as activities, and in such a brine this is a poor guess. The index of sea water for salt is −2.48 in the manual [@parkhurst2013]. If the ions kept their activity coefficients on the way, $n$ would be $10^{1.24} = 17$. So the answer is "ten or twenty times", and no better.

*And gypsum?* It has the index −0.64, and $10^{0.32} = 2.1$. It falls much earlier. In a bay that dries up, gypsum comes first and lies below the salt.
:::

This time the stone did fall because the water dried. So that way exists. But look at what it takes. A bay must lose more than nine tenths of its water. The curtain at the spring needs nothing of the kind.

::: check chk:gwt-what-time-means
@fig:gwt-check-time has four sentences about the 76 million years of sodium. Which of them follow from the number, which do not, and which need one more thing to be true?
:::

::: figure fig:gwt-check-time {fig=e4-11-check-what-the-time-means width=1}
For the check above. Four sentences, one number.
:::
