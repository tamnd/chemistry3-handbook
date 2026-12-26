---
title: A Map of Metals and Atoms
---

You have sorted twelve ions with one number. Now give the groups their names, put them on the periodic table, and see how far the pattern reaches beyond the halides.

## Two classes and a middle {#sec:hsb-classes}

In 1958 three chemists, Ahrland, Chatt and Davies, spoke of metal ions of *class a* and *class b* [@ahrland1958]. Those are good names, because they say nothing except that there are two groups. Five years later Ralph Pearson gave them the names that everybody uses, *hard* and *soft*, and put many more substances into the two boxes [@pearson1963]. (Of both papers we have read only the title, and tell this after a paper of 2026 [@alvarado2026].)

::: definition def:hsb-hard-soft (Hard and soft, class a and class b) {lean="none: a description of an order in a table, with a middle that has no sharp edge"}
A metal ion is called *hard*, or of class a, if its constants in water fall from fluoride to iodide. It is called *soft*, or of class b, if they rise. Ions with a small step in either direction are in *the middle*.

A donor atom is called hard if the hard metals hold it better than its heavier relatives in the same group. Fluorine, oxygen and nitrogen are hard, and iodine, sulfur and phosphorus are soft. Chlorine and bromine stand between them.

In books the whole order carries the name **hard and soft acids and bases**, or HSAB for short: the metal ion is the acid, which takes a pair of electrons, and the donor is the base, which brings it.
:::

Read the definition again and look for the word "because". It is not there. "Hard" is short for "falls from fluoride to iodide". It is a name for a line in a graph. The words sound like a stone and a cushion, and nobody has pressed on anything.

::: figure fig:hsb-metals {fig=i2-09-metals-by-class width=1}
The metal ions that this chapter calls hard (H), middle (M) and soft (S). A square with two letters has two ions. We fixed this list, after the lists in books, before we counted anything with it.
:::

::: figure fig:hsb-donors {fig=i2-09-donors-by-class width=1}
The donor atoms. In each group the hard one stands at the top, and the atoms below it are softer.
:::

On the map the classes have places. The soft ions sit in one corner, in the lower right part of the d block, with copper, silver, cadmium and mercury. Round them lies the middle. Hard ions fill the left side and the top. The donors do something alike on their side: softer when you go down.

One element can stand in two classes. Here the *charge* decides, and you know it from the oxidation number.

::: figure fig:hsb-charge {fig=i2-09-charge-moves-the-class width=1}
Two elements with two ions each. The step from fluoride to chloride of iron(II) is from the second table, because the first has no fluoride for it. For copper(I) there is a value for chloride only.
:::

With charge 3+ iron holds fluoride 36,000 times better than chloride. With charge 2+ it is 7 times. Copper(II) holds chloride with $\log K_1 = 0.20$, copper(I) with 3.10. So write the class behind an *ion*, not behind an element.

What makes the difference in a soft ion? One can point at two things. Its outer electrons are many: copper(I), silver(I), cadmium(II) and mercury(II) all have ten d electrons. (Zinc(II) has ten as well and stands in the middle. So this is not the whole story.) And its cloud is loose. The second of these can be put into a number.

## How loose is the cloud? {#sec:hsb-cloud}

Bring a charge near an ion. The electrons of the ion shift a little, towards the charge or away from it. An ion whose cloud shifts easily has a large *polarizability*, and one that keeps its shape has a small one (@def:nud-polarizability). The number is a volume. It can be computed for a single ion. In units of a cubic Bohr radius, aluminium(III) has 0.24 and mercury(II) 7.6, fluoride 16 and iodide 67 [@alvarado2026].

::: figure fig:hsb-cloud {fig=i2-09-size-and-cloud width=1}
Twelve metal ions: to the right the polarizability, on a scale on which each mark is a doubling, upwards the step from fluoride to chloride. Ten ions lie roughly on a rising band. Tin(II) and lead(II) do not come along.
:::

Ten ions follow. The looser the cloud, the more the metal turns from fluoride to chloride. One can measure how well two orders agree with a number that is 1 for the same order and 0 for no connection. For these ten it is 0.82.

And two ions do not follow at all. Tin(II) and lead(II) have the loosest clouds of the twelve, looser than mercury, and by this rule they should stand at the soft end. They do not. With them in the count the number falls to 0.54.

You could leave the two out and publish a fine rule. Better keep them. Both have a pair of s electrons outside the d electrons, and it is this pair that makes the cloud loose. So "loose" is not one thing. *Which* electrons are loose seems to matter as well. The polarizability is a good clue, and it is not the cause.

## Who holds what in the ground {#sec:hsb-ores}

Halides in water are a small world. The ground is a large one, and there the partners are oxygen and sulfur, not fluoride and iodide. You saw two rocks at the beginning of the chapter: bauxite, a mixture of oxides and hydroxides of aluminium with other minerals, and cinnabar, the sulfide of mercury.

::: figure fig:hsb-ore-table {fig=i2-09-ores-on-the-table width=1}
What holds the metal in its main ore: oxygen (O), sulfur (S), both kinds of ore (O S), or nothing (0). Gold is found as the metal. Cadmium has no ore of its own and comes with zinc sulfide.
:::

Compare this map with @fig:hsb-metals. Iron, manganese, chromium, aluminium, magnesium and calcium are found with oxygen. (For the last two it is the oxygen of a carbonate.) Silver, mercury and cadmium come with sulfur. In the middle everything occurs: tin with oxygen, copper, zinc and lead with sulfur, nickel and cobalt with both [@handbookcassiterite; @handbookgalena; @usgsnickel2025; @usgscobalt2025; @usgscadmium2025]. Of the known nickel, 54% lies in rocks with oxygen and 35% in rocks with sulfides.

It is a map of rocks, and rocks have a history. Heat, water, time and air took part. We can ask the table of constants for a cleaner number. Take the oxide of a metal, let it change its oxygen for sulfur, and write the logarithm of the constant:

$$\ce{MO(s) + H+ + HS^- <=> MS(s) + H2O}$$

| Metal ion | log K | Metal ion | log K |
| --- | --- | --- | --- |
| tin(II) | 14.2 | lead(II) | 26.7 |
| manganese(II) | 15.0 | cadmium(II) | 29.5 |
| iron(II) | 17.2 | copper(II) | 29.9 |
| zinc(II) | 22.8 | mercury(II) | 42.1 |
| nickel(II) | 23.5 | silver(I) | 48.8 |
| cobalt(II) | 24.7 | | |

(These are our own sums from the same data file. Silver is counted for one sulfur, that is, two silver ions. For manganese and iron(II) the file has no simple oxide, so we took the hydroxide, $\ce{Mn(OH)2}$ or $\ce{Fe(OH)2}$. There two water molecules stand on the right instead of one.)

All the numbers are positive. By themselves they would say "every metal takes sulfur". This is no news about metals. It says something about water, in which the oxygen ends up, and it is the same for all of them. Look at the *differences*, and only at the large ones. A sulfide can be a solid of more than one form, and each form has its own number. For the green and the pink form of manganese sulfide they lie 3 powers of ten apart, for three forms of nickel sulfide 7. So nobody should make a rule from nickel and cobalt in this list. But between manganese and mercury there are 27 powers of ten. The order of the list is nearly the order that you know: tin and manganese at one end, mercury and silver at the other.

This also answers the breakfast. For silver we can compute how the two partners compare that both stand on the table: $\ce{2AgCl(s) + HS^- <=> Ag2S(s) + 2Cl^- + H+}$ has a constant of about $10^{16.7}$. A trace of sulfur is enough, and any amount of salt does not turn it back.

::: figure fig:hsb-three-views {fig=i2-09-three-views-black-silver width=1}
The dark spoon in three views. (a) What you see. (b) What is there: a thin layer of silver ions and sulfide ions on the metal, drawn as a model. (c) What the symbols say, for the exchange of chloride for sulfide.
:::

## A guess, and what it is worth {#sec:hsb-guess}

Now the rule can be used for what it is good at, a first guess.

::: figure fig:hsb-guess {fig=i2-09-guess-the-partner width=1 interactive=guess-the-partner}
Sixteen metal ions and what is known about them here. On the screen you choose an ion, make your guess, and then uncover the step from fluoride to chloride and the main ore. The printed picture shows three of them.
:::

::: law law:hsb-ask-for-numbers (Guess, then ask for a number) {lean="none: advice for work, no statement about numbers"}
Hard metals are usually found with hard donors, and soft metals with soft donors. Use this for a guess. Then ask for a constant, and believe the constant.
:::

"Usually" is part of the rule. How often is usually? We shall count in @sec:hsb-count.

::: figure fig:hsb-check-cysteine {fig=i2-09-check-oxygen-or-sulfur width=1}
For @chk:hsb-oxygen-or-sulfur. Cysteine, one of the twenty building blocks of proteins. Three groups with donor atoms are marked.
:::

::: check chk:hsb-oxygen-or-sulfur
The molecule of @fig:hsb-check-cysteine has a sulfur atom, a nitrogen atom and oxygen atoms. It is a part of many proteins.

1. Which atom do you guess for mercury(II)? Which for iron(III)?
2. Which atom would you guess for nickel(II), and how sure are you?
3. Is the sentence "mercury goes to sulfur because it is soft" a reason?
4. What would you ask for, to be more sure?
:::
