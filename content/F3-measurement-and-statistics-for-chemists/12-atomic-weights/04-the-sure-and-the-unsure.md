---
title: The sure and the unsure
---

Did you write down a rule at the start of the chapter? Then test it now. @fig:awt-digits-of-the-table has a dot for each of the 84 elements with an atomic weight. The height is the uncertainty divided by the value. For an interval we take half its width.

::: figure fig:awt-digits-of-the-table {fig=f3-12-digits-of-the-table width=0.85}
How sure is each atomic weight? Each line across is a factor of 100. The blue dots are the 21 elements whose atomic weight is the mass of one single isotope. Isotopes: [@nistisotopes2015].
:::

"Rare" is not the rule. Gold is rare, and its entry has nine digits. "Heavy" is not the rule either. Gold and lead are almost neighbours, and between their dots lie five powers of ten. So look at the bottom of the picture. What do phosphorus, fluorine, caesium, sodium, aluminium and gold have in common?

## One isotope, no votes {#sec:awt-one-isotope}

They have one stable isotope each. Then there is nothing to vote about. All atoms of gold have the same mass, and the atomic weight is this mass. Masses of single atoms are among the best numbers in physics. For phosphorus the uncertainty is 1.6 parts in ten thousand million. A scale as good as that could weigh a ship of ten thousand tonnes to 2 grams.

Add a second isotope, and the shares come in (@fig:awt-one-isotope). They bring two troubles. Somebody must count the atoms of each kind, and a count is far less sure than a mass. And the count may come out differently for the next sample. Zinc has five isotopes, and its entry is 65.38(2). That is 300 parts in a million, two million times worse than phosphorus.

::: figure fig:awt-one-isotope {fig=f3-12-one-isotope width=1}
Six elements, cut into their isotopes. A row in one piece needs one mass and no count. Shares: [@nistisotopes2015].
:::

So the elements with many digits are those with one isotope. That is half of the answer. Several elements with many isotopes have a good number too, but lead has not. Why lead?

## Lead has parents {#sec:awt-lead}

Lead has four stable isotopes. One of them, ²⁰⁴Pb, was in the dust from which the Earth was made, and its number has not grown since. The other three were there too, but they get new members every day. Uranium and thorium decay, and at the end of each chain stands an atom of lead. @fig:awt-lead-has-parents shows who comes from whom.

::: figure fig:awt-lead-has-parents {fig=f3-12-lead-has-parents width=1}
Three isotopes of lead and their parents. The half-life is the time in which half of the atoms decay [@usgsclocks2001]. The bars on the right are computed for the age of the Earth, 4.54 thousand million years [@usgsage2007].
:::

Now think of a rock with much uranium and hardly any lead. After a thousand million years its lead is mostly ²⁰⁶Pb. A rock with thorium makes ²⁰⁸Pb. A rock with neither keeps the lead that it had. Water carries lead out of all of them, mixes it, and leaves it somewhere as ore. So the shares in an ore tell the story of the rocks around it, and no two stories are the same.

This was once a surprise. For generations chemists had taken it for granted that an element has one atomic weight. Around 1913 the new idea of isotopes said something else: lead from uranium should have a weight near 206, and lead from thorium near 208. Who could measure it well enough to be believed?

::: experiment xp:awt-lead-of-uranium (One element, two weights)
Theodore Richards of Harvard was known for the best atomic weights of his time. People from several countries sent him lead from uranium ores, among them Ellen Gleditsch of Norway [@nobelrichards1914]. In 1914 the lead of a Bohemian ore gave him 206.6, and ordinary lead gave 207.19. Gleditsch sent lead from selected crystals of a clean Norwegian mineral, and it had the lowest weight of all his samples, 206.08 [@richards1919]. In Vienna, Otto Hönigschmid and Stefanie Horovitz worked on the same question [@nobelsoddy1921]. The lead of a clean mineral from Morogoro in East Africa gave 206.046 there. For the other side Frederick Soddy had taken lead out of a thorium mineral from Ceylon, and Hönigschmid found 207.77 for it [@aston1922, p. 17 and 18]. @fig:awt-lead-of-1914 has them all.
:::

::: figure fig:awt-lead-of-1914 {fig=f3-12-lead-of-1914 width=0.9}
Lead from different ores, as it was measured from 1914 on. The four values of Harvard are in [@richards1919, p. 5 and 6], the two of Vienna in [@aston1922, p. 17 and 18].
:::

A gap of a whole unit cannot be blamed on a scale that is good to a thousandth. The atomic weight of lead depends on the mine.

Compare the dots in @fig:awt-lead-of-1914 with the interval of today. What must be in a lead at its ends? At 206.14 at least 83 of 100 atoms are ²⁰⁶Pb, even if all the others are only one unit heavier. (Here we leave out the rare ²⁰⁴Pb.) At 207.94 at least 96 of 100 are ²⁰⁸Pb. These are the leads of uranium and thorium rocks, and hardly anybody has one of them in a bottle. The two lowest dots are even outside. The table makes no promise for the inside of a uranium mineral.

What about lead that people dig up and sell?

::: example ex:awt-lead-oxide (The same oxide from two mines)
What is the mass of one mole of lead oxide, PbO? Take 15.999 for oxygen. First you know nothing about the lead. Then you learn that it is from the Bunker Hill mine in Idaho, where the counts of ²⁰⁴Pb, ²⁰⁶Pb, ²⁰⁷Pb and ²⁰⁸Pb are as 1 to 16.259 to 15.387 to 35.962 [@usgsbelt1984, table 2].

*With the table.* Lead lies between 206.14 and 207.94, so a mole of the oxide has between 222.14 and 223.94 g. That is a width of 0.8 percent. With @eq:awt-interval it is 223.04 g with an uncertainty of 0.52 g.

*With the mine.* The four counts add up to 68.608. Divide by it, and the shares are 1.5, 23.7, 22.4 and 52.4 percent. Now each mass gets its votes:
$$ A_\mathrm{r} = \qty{0.01458}{}\times \qty{203.973}{} + \qty{0.23698}{}\times \qty{205.974}{} + \qty{0.22427}{}\times \qty{206.976}{} + \qty{0.52417}{}\times \qty{207.977}{} = \qty{207.219}{}. $$
So a mole has 223.218 g. The counts are good to about a part in a thousand, and this moves the atomic weight by only 0.0005. One line of knowledge about the origin has made the number a thousand times better.

*Look back.* Is the mine special? Lead from the Demby-Weist mine in Wisconsin has a fifth more ²⁰⁶Pb (@fig:awt-lead-from-two-mines). Its atomic weight is 207.169 [@usgslead1995, table 1]. That is only 0.05 less.
:::

::: figure fig:awt-lead-from-two-mines {fig=f3-12-lead-from-two-mines width=0.85}
Two ores of lead. The shares are plainly different, and the atomic weights differ by 0.05. Computed from [@usgsbelt1984, table 2] and [@usgslead1995, table 1].
:::

All 39 samples in the report on the Wisconsin mine and its neighbours lie between 207.16 and 207.21. So a table can print 207.2 for everyday lead and be right nearly always. But no measurement could give it a fifth digit that holds for every bottle.

## Two more reasons {#sec:awt-two-more-reasons}

Argon stands beside lead in the picture, and it also has a parent. Potassium-40 decays to ⁴⁰Ar with a half-life of 1.25 thousand million years [@usgsclocks2001]. An atom of ⁴⁰Ar has a mass of 39.9624 u [@nistisotopes2015], and the interval of argon ends at 39.963. So the upper end is argon that has come from potassium and from nothing else.

With lithium the reason is people. Large amounts of lithium have gone through plants that took out ⁶Li for nuclear use. What was left over was sold, and it found its way into the bottles of laboratories. An analysis of 39 bottles found deltas up to $+3013$ ‰ [@usgsranges2002, pp. 14 to 15]. Four times as many heavy atoms for each light one: this gives 6.996, and the interval ends at 6.997. You can buy that lithium, so the table has to count it as normal.

Three kinds of doubt can stand behind an entry, and it is worth asking which one you have before you:

| What is unsure | Uncertainty divided by the value | For example |
| -------- | ------ | ------ |
| the mass of one kind of atom | $10^{-10}$ to $2\times 10^{-7}$ | F, Na, P, Au |
| the count of the isotopes | mostly $10^{-6}$ to $3\times 10^{-4}$ | Ag, Ti, Zn |
| the material itself | up to $4\times 10^{-3}$ | H, Ar, Li, Pb |

A better instrument helps with the first two. For the third it helps only if you put your own sample into it.

::: check chk:the-sure-and-the-unsure
1. Cobalt has one stable isotope and nickel has five. Which atomic weight has more digits?
2. Bismuth is the neighbour of lead, and its atomic weight is 208.98040(1). What does this tell you about its isotopes?
3. Why do people give the counts of lead isotopes for each atom of ²⁰⁴Pb, and not for each atom of ²⁰⁸Pb?
4. A bottle of lithium carbonate says nothing about its isotopes. By how many percent can the atomic weight of its lithium lie away from the middle of the interval [6.938, 6.997]?
:::
