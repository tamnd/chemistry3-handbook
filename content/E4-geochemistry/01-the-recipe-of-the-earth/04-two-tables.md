---
title: Two Tables
---

Every chapter of this volume comes back to one table. It has two columns, the crust that we live on and the chondrite that we were built from. Learn to read it now, slowly, and you can use it to the last page.

## How much is a part per million? {#sec:wtc-one-in-a-million}

The common elements of a rock are counted in percent. All others are counted in ppm, parts per million (@def:mlr-ppm). One ppm is 1 mg in 1 kg, or 1 g in a tonne. @fig:wtc-ppm shows how little that is.

::: figure fig:wtc-ppm {fig=e4-01-one-in-a-million width=1}
One ppm as an area. The large square is a sheet with a thousand by a thousand small squares, a million in all. The marked field shows the nickel of the crust, 75 of them. Gold would need a part of one small square.
:::

Turn the units until it becomes easy. One percent is 10,000 ppm. So aluminium, with 8.23 percent of the crust, has 82,300 ppm, and nickel, with 75 ppm, has 0.0075 percent. In this volume a share by mass has the sign $w$, and the element stands beside it as an index: $w_\mathrm{Ni} = 75$ ppm. The book F3 has the full definition (@def:usi-mass-fraction).

And there is the most important rule of this volume. *A share needs its unit and its whole.* "The nickel is 1.8 percent" says nothing. Of the crust? Of the whole Earth? Of the core? Each of the three is another number.

## The crust and the chondrite {#sec:wtc-crust-and-chondrite}

Here it is. The crust is a column by S. R. Taylor of 1964, from a collection of the U.S. Geological Survey [@parker1967]. The chondrite is the mean of the CI group, from the newest list [@lodders2025].

| Element | Crust | Chondrite | Element | Crust | Chondrite |
| :--- | ---: | ---: | :--- | ---: | ---: |
| oxygen | 46.4 % | 46.6 % | manganese | 950 ppm | 1936 ppm |
| silicon | 28.15 % | 10.66 % | barium | 425 ppm | 2.41 ppm |
| aluminium | 8.23 % | 0.847 % | strontium | 375 ppm | 8.04 ppm |
| iron | 5.63 % | 18.5 % | sulfur | 260 ppm | 5.18 % |
| calcium | 4.15 % | 0.915 % | chromium | 100 ppm | 2616 ppm |
| sodium | 2.36 % | 0.496 % | nickel | 75 ppm | 1.118 % |
| magnesium | 2.33 % | 9.56 % | copper | 55 ppm | 133 ppm |
| potassium | 2.09 % | 544 ppm | lead | 12.5 ppm | 2.61 ppm |
| titanium | 0.57 % | 442 ppm | gold | 0.004 ppm | 0.150 ppm |

: Eighteen elements of the crust of the continents and of a CI chondrite, as shares by mass. The full table is in `data/E4/crust-and-chondrite`.

Before you read on, look for one minute. *Which three elements are the strangest?*

*Nickel* is there. The chondrite has 150 times as much of it as the crust. *Gold* is there, with 37 times as much. *Sulfur* has 200 times as much. And *iron*, which seems so common to us, has only a third of its chondrite share in the crust.

Now the other side. *Potassium* is 38 times richer in the crust, and *barium* 176 times. The crust has too little of some elements and far too much of others.

So the crust is no fair sample of the building material. Something has sorted the elements, and it was no accident: iron, nickel and gold went away together. Chapter 2 finds the rule. For now one question is enough. *Where did they go?*

## Count the mass, or count the atoms {#sec:wtc-mass-or-atoms}

Tell a friend that the crust is nearly half oxygen, and the friend may ask: half of the mass or half of the atoms? It is a fair question, for the two answers are different.

::: example ex:wtc-mass-or-atoms (How much of the crust is oxygen?)
*Turn the shares by mass into shares by atoms.*

Take 100 g of crust. Divide each mass by the mass of one mole:

| | Mass in g | Molar mass in g/mol | Amount in mol |
| :--- | ---: | ---: | ---: |
| O | 46.4 | 16.00 | 2.900 |
| Si | 28.15 | 28.09 | 1.002 |
| Al | 8.23 | 26.98 | 0.305 |
| Ca | 4.15 | 40.08 | 0.104 |
| Na | 2.36 | 22.99 | 0.103 |
| Fe | 5.63 | 55.85 | 0.101 |
| Mg | 2.33 | 24.31 | 0.096 |
| K | 2.09 | 39.10 | 0.053 |
| Ti | 0.57 | 47.87 | 0.012 |

The nine lines have 99.9 g and 4.676 mol. All other elements together have a tenth of a gram, and we leave them out. The share of oxygen by atoms is

$$ \frac{\qty{2.900}{}}{\qty{4.676}{}} = \qty{0.620}{} . $$

So the crust is 46 percent oxygen by mass and 62 percent by atoms. Of iron it has 5.6 percent by mass and only 2.2 percent by atoms, for an iron atom is heavy.

*Test it.* The crust has 2.9 atoms of oxygen for one of silicon. Quartz has 2, and a rock has other metals too, and each of them brings some oxygen. So a little more than 2 is right.
:::

Now do the same with all eight, as in @fig:wtc-eight.

::: figure fig:wtc-eight {fig=e4-01-crust-in-eight-elements width=1 interactive=crust-in-eight-elements}
The eight most common elements of the crust, by mass and by atoms. On the web you go from the one to the other, and then to the chondrite.
:::

Neither of the two is "the true one". Use the mass when you weigh and when you make a balance, because mass is kept. Use the atoms when you ask how a crystal is built. And write down which one you took.

## How sure is a value? {#sec:wtc-how-sure}

Look at the table again. It says "tin, 2 ppm", if you look into the full list. Who has measured this? Nobody can put the crust into a mill. Somebody took many rocks, had them analysed, and made a mean. There are two places where this can go wrong: *in the analysis* and *in the choice of the rocks*. The collection of 1967 is honest about both, for it prints six columns side by side [@parker1967]. In @fig:wtc-two-columns you see two rows of it.

::: figure fig:wtc-two-columns {fig=e4-01-two-columns-one-crust width=1}
Tin and tungsten in the crust, by five authors in the order of their years. The crust did not change between 1937 and 1964. The analyses did [@parker1967].
:::

*The analysis.* In 1937 Goldschmidt gave 40 ppm for tin and 69 for tungsten. In 1964 Taylor gave 2 and 1.5. That is a factor of 20 and one of 46. How can you find out whether a laboratory works well? Send the same powder to many of them. A granite from Rhode Island was ground, and the powder went out. For the strontium in it, four laboratories of high rank gave between 120 and 900 ppm in 1951. Even after 1954 the answers went from 200 to 350 [@parker1967]. For one powder! So for the traces, an old value can be wrong by far more than its last digit says.

*The choice.* For iron all columns lie between 4.65 and 5.63 percent. This is more than a mistake in the analysis. Here the authors do not agree on the mixture. Taylor took one part of dark rocks and one part of light ones, and Vinogradov took one part and two [@parker1967]. Dark rocks have more iron. Two people can both measure without a mistake and still get two crusts.

What do you do with it? You take *one* column, you name it, and you keep the others in mind. For the common elements we shall trust two digits. For the traces we trust the power of ten, and hardly more. This is still enough. The 150 of the nickel can be 100 or 200, and it can never be 1.

::: check chk:wtc-percent-of-what
@fig:wtc-check-of-what shows four sentences. In each of them something is missing.

1. Say what is missing in each sentence.
2. Write the first two so that they are complete, with numbers from this section.
3. Is 0.004 ppm of gold more or less than 0.004 percent? By which factor?

::: figure fig:wtc-check-of-what {fig=e4-01-check-percent-of-what width=1}
Four sentences, for the check.
:::
:::

You can now read a table of elements and say how sure it is. And you have a riddle. The iron, the nickel and the gold of the building material are missing in the rocks around you. *We know a place where something heavy is hidden.*
