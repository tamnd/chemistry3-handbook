---
title: Numbers that we fixed
---

After such a story you might expect that people had enough of constants and went on measuring for another hundred years. They did the opposite. In November 2018 a conference took the best number that they had and declared it exact. Since 20 May 2019 a mole has 6.02214076 × 10²³ atoms, and nobody can find any other number [@sibrochure2019, Appendix 1].

Can one vote on nature? And where did all the doubt go, the skin of the ball and the balances that did not agree?

## Before it was fixed {#sec:con-before-it-was-fixed}

@fig:con-constants-by-year shows the Avogadro constant as it stood in the tables of CODATA. Look at it as you looked at the distances to the Sun.

::: figure fig:con-constants-by-year {fig=f3-13-constants-by-year width=1}
The Avogadro constant in five tables, and the value of 2017 on which the vote rested. Each bar goes one standard uncertainty to each side. Data: [@codataarchive2026], [@codataolder2026], [@bartl2017].
:::

Two things should catch your eye. First, all five tables are above the line. These are not five independent results that all missed by chance. Each table takes over much of what stood in the one before, and so they share their errors like the two balls.

The second is the long bar of 2002. After four more years of work the uncertainty was *twice as large* as in 1998. This was no step back. By then the balls of ordinary silicon and the balances were far apart, and the group said so with a longer bar. In 2006 the bar was short again, and the value was 3.4 of its uncertainties too high. So the most honest bar of the five is the longest one.

When may one stop? Not when everybody is tired, and not when the numbers look nice. Two things had to come together. The roads had to agree, and what was left of the doubt had to be smaller than anybody could notice in use. In 2017 it was 10 parts in a thousand million.

## What a vote can do {#sec:con-what-a-vote-can-do}

A vote cannot tell a crystal how many atoms it has. But it can decide what the word "mole" means. That is all that was voted on. The words of @law:usi-si say it: a mole is what has *this* number of particles.

So suppose that somebody builds a better ball next year, and with @eq:con-ball the number comes out larger by 50 parts in a thousand million. Before 2019 the reply would have been: then $N_\mathrm{A}$ is larger than we thought. Today the reply is: then your kilogram, your molar mass or your cell is wrong. The number stays, and something else has to give way.

This also turns the ball around. Solve @eq:con-ball for the mass:
$$ m = \frac{8\,V\,M}{N_\mathrm{A}\,a_\mathrm{Si}^3}. $$ {#eq:con-ball-backwards}
Now everything on the right is a length, a molar mass or an exact number. Whoever measures the ball knows its mass, and no cylinder near Paris is needed. Once the kilogram gave us the number of atoms. Now the number of atoms gives us the kilogram.

::: figure fig:con-before-and-after-2019 {fig=f3-13-before-and-after-2019 width=1}
What was exact and what had to be measured, before 20 May 2019 and since. Six quantities became exact, and four stopped being exact.
:::

Two constants in @fig:con-before-and-after-2019 were never voted on, and still they became exact.

::: derivation der:con-exact (Two constants that became exact for nothing) {lean="none: products of numbers that are exact by definition"}
The Boltzmann constant $k_\mathrm{B}$ belongs to one particle, and the gas constant $R$ to one mole of them:
$$ R = N_\mathrm{A}\,k_\mathrm{B} = \qty{6.02214076e23}{} \times \qty{1.380649e-23}{} = \qty{8.31446261815324}{} $$
in J/(mol K). In the same way the Faraday constant $F$ is the charge of one mole of elementary charges:
$$ F = N_\mathrm{A}\,e. $$
Both factors have no uncertainty, so the product has none.
:::

A table writes $R$ = \const{R}. The three dots at the end say that digits have been left out to save room. In a measured constant the brackets at the end say something else: that nobody knows the next digits.

## Where the doubt went {#sec:con-where-the-doubt-went}

Nobody's instrument became better on the night of 20 May 2019. So the doubt cannot have gone away. @fig:con-where-the-doubt-went shows where it is now.

::: figure fig:con-where-the-doubt-went {fig=f3-13-where-the-doubt-went width=1}
Relative uncertainties. The open rings are constants that became exact. The full dots are what was exact before and has had to be measured since. Each step of the scale is a factor of ten. Data: [@sibrochure2019, Appendix 1], [@bartl2017], [@codataolder2026].
:::

The first two pairs are what you would expect. The Boltzmann constant had been measured with a cell of water at its triple point. Now the constant is exact and the triple point has the same uncertainty as the constant had. The Planck constant and the cylinder changed places in the same way (@fig:usi-kilogram-then-and-now).

But look at the third pair. The Avogadro constant was uncertain by 10 parts in a thousand million, and the molar mass of carbon-12 took over only 0.45. The rest is gone. How can that be? The answer is in @sec:many-roads-one-number. The product $N_\mathrm{A}h$ had long been known far better than either of its factors. Between them they had only *one* large doubt, and it is the doubt of the kilogram. When both were fixed, this doubt went to the cylinder, where it belongs. What was left for carbon-12 is the small doubt of the product. In @fig:con-one-doubt-in-two-constants you see the one doubt as a long cloud, and the small one as its width.

::: figure fig:con-one-doubt-in-two-constants {fig=f3-13-one-doubt-in-two-constants width=0.8}
What was known of the two constants before 2019. The axes count the distance from the numbers that were fixed, in parts in a thousand million. The dots are drawn at random from the two uncertainties, and about two of three lie within the arrow. If one constant was too large, the other was too small by nearly as much.
:::

The fourth pair is of the same kind. The magnetic constant stands in the formula for the force between two wires with a current. It was exact until 2019, and now it is measured, and its uncertainty is more than 20 times smaller than the one that the charge of the electron had before. @exr:con-epsilon has its twin, the electric constant.

::: example ex:con-where-it-went (Is a mole of carbon-12 still 12 grams?)
Until 2019 the molar mass constant $M_\mathrm{u}$ was exactly 1 g/mol, and carbon-12 had exactly 12 g/mol. How far is it from that now, and how well does the newest value agree with the one before?

*Now.* The mass of one atom of carbon-12 is 12 $m_\mathrm{u}$, and a mole has $N_\mathrm{A}$ of them. So $M_\mathrm{u} = N_\mathrm{A}m_\mathrm{u}$. The table of 2022 gives 1.00000000105(31) g/mol [@mohr2025]. This is 1.05 parts in a thousand million above one, or 3.4 uncertainties.

*Before.* The table of 2018 had 0.99999999965(30) g/mol [@codataolder2026].

*Compare.* The value moved by 0.00000000140 g/mol. In uncertainties of 2018 this is
$$ \frac{\qty{0.00000000140}{}}{\qty{0.00000000030}{}} = \qty{4.7}{}. $$

*Look back.* For your balance this is nothing; @ex:usi-mole-2019 has the sum. For the people who made the table of 2018 it is much. With honest bars, a step of 4.7 should almost never happen.
:::

So it happened again, only four years after the great vote. The main cause is one constant of the net, the fine-structure constant, which moved by 4.5 of its uncertainties. New measurements had come in, and they did not agree with each other. The group made the uncertainties of these data 2.5 times larger [@mohr2025]. You know this tool from @sec:con-seven-values. People are still too sure, and the best that one can do is to say so in the next table.

## Exact in the book, not in your hand {#sec:con-not-in-your-hand}

"Since 2019 we know without any doubt how many atoms are in a gram." You will read this sentence. Test it with a gram of copper.

The number of copper atoms in a mass $m$ is $N = m N_\mathrm{A}/M$. Now $N_\mathrm{A}$ has no uncertainty. But there are two other letters. The molar mass of copper is 63.546(3) g/mol, because copper from different places has different shares of its two isotopes. If all values in this range are equally likely, the standard uncertainty is $0.003/\sqrt{3}$, or 27 parts in a million. And you had to weigh your gram. A good balance has 0.1 mg, which is 100 parts in a million.

::: figure fig:con-atoms-in-a-gram {fig=f3-13-atoms-in-a-gram width=1}
The budget for the number of atoms in one gram of copper. The line that became exact has no length, and it is not missed.
:::

Together this is 104 parts in a million (@fig:con-atoms-in-a-gram). Your gram has $9.4768\times10^{21}$ atoms, and this number is uncertain by about $10^{18}$, a million million million atoms.

And before 2019? The table of 2014 gave $N_\mathrm{A}$ with 12 parts in a *thousand* million. In a budget with a line of 100 parts in a million you would never have seen it. The vote changed nothing in your result, neither the value nor the uncertainty. It was made for people who need a kilogram, not for people who need a gram of copper.

The same holds for every exact number. A second has exactly 9,192,631,770 periods of a caesium atom, and still no two clocks agree for ever. The definition is exact. Every copy of it is a measurement.

::: check chk:numbers-that-we-fixed
1. Which of these can still change in the next table: $R$, $F$, the mass of the electron, $h$, the molar mass of carbon-12, $G$?
2. A new ball gives $N_\mathrm{A}$ too high by 40 parts in a thousand million. Its volume, its cell and its molar mass have been checked and are right. What do you suspect?
3. Before 2019 the triple point of water was exactly 273.16 K. What is it now, and with what uncertainty? The figure has the number that you need.
4. You have a gram of gold, which has only one stable isotope. Which line of the budget of copper goes away, and does it help you much?
:::
