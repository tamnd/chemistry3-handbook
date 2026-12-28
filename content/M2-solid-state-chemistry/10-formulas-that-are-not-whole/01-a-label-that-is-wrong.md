---
title: A label that is wrong
---

Whole numbers are the first thing that you learned about formulas. Water is $\ce{H2O}$, and there is no $\mathrm{H_{1.9}O}$. Where does this rule come from? And does it hold for a crystal?

## Whole numbers belong to molecules {#sec:fex-molecules}

A molecule of water has two atoms of hydrogen. It could have one or three, and then it would be another substance. It cannot have 1.9, because nobody can cut an atom into tenths. So the whole numbers in $\ce{H2O}$ come from the *molecule*. Take a glass with $10^{25}$ molecules, and the ratio is still 2 to 1, because each of them has it.

A crystal of iron oxide has no molecules. No oxide ion belongs to a certain iron ion (@sec:hld-belongs-to-the-pattern). There is one large pattern with places for iron and places for oxygen, and the pattern has as many of the first as of the second. But a place is not an ion. When some of the places for iron are empty, the pattern is still one to one, and the *ions* are not.

So for a crystal the formula counts something else. It is a ratio of two large numbers, and a ratio may have any value. The atoms are still whole: a grain has 9,500,000 ions of iron and 10,000,000 of oxygen, or one ion more or less. Nobody cut an atom.

The question is no longer why the numbers are not whole. It is why in salt they are so close to it. The answer is the charge. A sodium ion has $+1$ and nothing else, for its second electron sits far too deep. Take out one sodium ion in a hundred, and nobody in the crystal can make up for the lost charge. Iron is different.

## A formula with a letter {#sec:fex-x}

::: definition def:fex-nonstoichiometry (Nonstoichiometry) {lean="none: a definition, with nothing to prove"}
**Nonstoichiometry** is the state of a solid whose elements do not stand in a ratio of small whole numbers, although it is one crystal with one pattern. The formula then has a letter for the part that is missing or added, as in $\mathrm{Fe_{1-x}O}$ or $\mathrm{CeO_{2-x}}$. The letter can take any value within a range.
:::

Read $\mathrm{Fe_{1-x}O}$ like this: "for each oxide ion there is one place for iron, and the share $x$ of these places has no ion". For $x = 0.05$ this is $\mathrm{Fe_{0.95}O}$. Some authors write $\mathrm{FeO_{1.053}}$ for the same solid, and this has the same ratio, $1/0.95 = 1.053$. But the second form can make you think that oxygen was *added*. Keep this doubt. Section 10.2 settles it.

::: figure fig:fex-range {fig=m2-10-range-of-one-phase width=1}
How far the ratio of oxygen to metal can go in one crystal. The bars are ranges that were reported at different temperatures, so they compare only roughly [@gavarri2018; @stoklosa2012; @reed1972; @wikipediavanadiumii2026; @wikipediaceria2026].
:::

@fig:fex-range shows how much oxides differ. The bar of nickel oxide is as thin as a line. The faults of this oxide are more than ten times fewer than those of cobalt oxide or manganese oxide [@stoklosa2012]. Titanium monoxide goes from 0.8 to 1.30 oxygen for one titanium [@reed1972]. And look at iron: its bar does not even touch the 1. The compound $\ce{FeO}$ with whole numbers is not in it.

(Compounds of nickel are known to cause cancer [@ntpnickel2021]. In this chapter they are structures on paper.)

Beware of one short cut. Whole numbers do not tell that nothing is missing. In titanium monoxide with as much titanium as oxygen, about 15 percent of *both* kinds of places are empty [@wikipediatitaniumii2026]. The formula says $\ce{TiO}$, as if all were well.

## From the balance to the letter {#sec:fex-percent}

An analysis gives the iron in percent by mass. Call it $w$. How do you get $x$?

In 100 g there are $w/55.845$ mole of iron and $(100-w)/15.999$ mole of oxygen. Divide the first number by the second one, and you have the iron for one oxygen:
$$ 1 - x = \frac{w}{100-w} \times \frac{\qty{15.999}{}}{\qty{55.845}{}} = \qty{0.2865}{}\,\frac{w}{100-w} . $$ {#eq:fex-percent}

Try it on the numbers of 1933. Six samples of wüstite had between 76.08 and 76.72 percent of iron [@jette1933]. With $w = 76.72$ you get $1 - x = 0.944$, and with $w = 76.08$ it is $0.911$. So 5.6 to 8.9 percent of the places for iron were empty. A solid with $x = 0$ would have 77.73 percent.

These are small steps in the percent and large steps in $x$. An error of 0.1 in the percent changes $x$ by 0.005. A chemist who finds 76.8 instead of 77.7 percent may well blame the balance.

## Who was right? {#sec:fex-proust}

Around 1800 two chemists fought about this. Joseph Louis Proust said that a compound has fixed proportions. He wrote it after work on the oxides of iron and on a carbonate of copper [@proust1799; @wikipediaproportions2026]. Claude Louis Berthollet did not believe it, and held that the proportions can shift with the way in which a compound forms [@wikipediaproportions2026]. Proust won. A few years later John Dalton gave the reason: compounds are made of whole atoms.

::: figure fig:fex-timeline {fig=m2-10-proust-and-berthollet width=1}
A long argument. The names "daltonide" and "berthollide" come from N. S. Kurnakov, for compounds with whole numbers and for compounds with a range [@wikipedianonstoichiometric2026].
:::

He won with the oxides of iron, of all things! His analyses were not sharp enough to show what you have now computed [@wikipediaproportions2026]. So was he wrong? For all substances that are made of molecules he was right, and this is most of what a chemist meets. For many crystals he was right to three or four digits. For wüstite Berthollet's idea was better, although his reasons were not.

This is a lesson on laws. The law of fixed proportions was never false. It was a law for *molecules* that people took for a law on all solids, because nobody had weighed well enough.

::: figure fig:fex-check-x {fig=m2-10-check-read-the-x width=0.8}
One line of the table is filled in. The other one is for you.
:::

::: check chk:fex-read-the-x
1. Fill in the three question marks in @fig:fex-check-x for $x = 0.10$. For the second one you may wait until Section 10.2, or guess.
2. An iron oxide has 72.36 percent of iron by mass. Compute the iron for one oxygen. Which well-known oxide is it?
3. Which of these three can have a formula that is not whole, and why: sugar, titanium monoxide, carbon dioxide?
:::
