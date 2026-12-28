---
title: How Long Will It Last?
---

"Phosphorus runs out in 80 years." You can find this sentence, or one with another number, on many pages. In @sec:pho-years and @sec:cri-runs-out you saw that such a number is a division, and that it is no date. Now we look at what moves it.

## What a price can do to a rock {#sec:ore-reserve}

Think of all phosphate rock in the ground, and sort it by what it costs to dig it. On the left stands the rock that lies open and rich. On the right is thin rock under the sea. Now draw a line at the price of today. What is on its left is the *reserve*: it can be sold at a profit. What is on its right is there, too. It is part of the *resource*. It only does not pay.

::: figure fig:ore-price {fig=t4-08-reserve-over-use width=1 interactive=reserve-over-use}
A model of the rock of the world, sorted by cost. Only two of its points come from a source: 74 billion tonnes at about 100 dollars, and more than 300 billion in all [@usgsphosphate2025]. The curve between them is ours. On the website you can move the price and find new rock.
:::

Push the price up in @fig:ore-price, and the reserve grows, though nobody has found a stone. Push it down, and rock that was a reserve yesterday turns into simple rock. Nothing in the ground has changed.

So the number of years has three parents: what is known, what it costs, and how fast we use it. Two of them tend to help. When something gets scarce, its price rises, and then more of it pays. But the third one can do harm, and people forget it.

::: example ex:ore-growth (The same rock, three times faster)
In 2024 the reserve was 74,000 Mt, and 240 Mt were dug [@usgsphosphate2025]. The division gives 308 years. It holds only if the use stays the same. But between 1999 and 2024 it grew from 138 to 240 Mt, which is 2.2 percent a year. How long would the same reserve last if this went on, let us say with 2 percent?

Call the reserve $S$, the use of the first year $u$ and its growth in a year $g$. After the time $t$ the use is $u\,\mathrm{e}^{gt}$. All that has been dug until then is the area below this curve:

$$ \int_0^t u\,\mathrm{e}^{g t'}\,\mathrm{d}t' = \frac{u}{g}\left(\mathrm{e}^{gt} - 1\right) = S, \qquad\text{so}\qquad t = \frac{1}{g}\,\ln\!\left(1 + \frac{gS}{u}\right). $$ {#eq:ore-growth}

With $S/u = 308$ years and $g = 0.02$ a year this is $\ln(7.17)/0.02 = 98$ years.

*Look back.* For a very small $g$ the logarithm becomes $gS/u$, and we get the simple division back, as we should. And the test for sense: a use that grows by 2 percent is seven times as large after 98 years. Would anybody spread seven times as much on the fields? Hardly. So 98 is no date either. It shows how much the answer hangs on a guess.
:::

::: figure fig:ore-went-up {fig=t4-08-reserves-went-up width=1}
The reserve as it was printed in four years, and beside it all the rock that was dug between the first and the last. Data: [@usgsphosphate2000; @usgsphosphate2020; @usgsphosphate2022; @usgsphosphate2025]. The rock that was dug is our sum from the yearly numbers.
:::

::: check chk:ore-end-dates (A date that runs away)
In @fig:ore-check-end each sheet of the office has been turned into a "last year of rock".

1. How would the points lie if the number of years were a real countdown?
2. Between two sheets the date jumped by more than 250 years. What do you know about this jump from @sec:pho-years?
3. Can such a date also move closer? Name two ways.
:::

::: figure fig:ore-check-end {fig=t4-08-check-date-of-the-end width=1}
For the check. The year in which the rock would be gone, computed from each sheet as its reserve divided by its use. Data: the sheets of the U.S. Geological Survey from 2000 to 2025, in the data set of @sec:pho-years.
:::

## A one-way street {#sec:ore-one-way}

The better question is another one. Where is the phosphorus afterwards?

An atom of phosphorus is not used up (@sec:cri-not-used-up). From the mine it goes to a field, into a plant, onto a plate, through a body, into a sewer, a river and the sea. There it sinks into the mud, and after many millions of years it may be rock again. Each step is chemistry that you know. Nothing on this way brings it back in the time of a human life.

::: figure fig:ore-one-way {fig=t4-08-phosphorus-one-way width=1}
Phosphorus on its way, in million tonnes in a year. Of 17.5 that are dug, people eat 3. Numbers: [@cordell2010], who calls some of them uncertain. The width of the bands is to scale where a number stands.
:::

Look at the bands. A large part never reaches a plate. It lies in the heap of the works, it stays in the soil, or rain washes it off the field into a lake, where it does harm (@sec:pho-lake). So a farmer who gives his field only what the plants take up saves rock and helps the lake at the same time. This is the cheapest mine there is.

## A mine in the sewer {#sec:ore-sewage}

What people eat they give back. All of this phosphorus arrives at one place in each town, the sewage works. Is it an ore?

Sometimes it makes itself known. In the pipes of a sewage works grows a hard white crust that can close them. It is *struvite*, $\ce{MgNH4PO4.6H2O}$: magnesium, ammonium and phosphate, one of each [@wikipediastruvite2026]. If one lets it grow in a tank and not in the pipe, one has a fertilizer in place of a repair. Another way is to burn the sludge and to win the phosphorus from the ash.

The phosphorus is there. Then why is it not all won back? Rock costs 100 dollars a tonne at the mine [@usgsphosphate2025], and at this price the sewer cannot compete yet [@wikipediaphosphorus2026]. You know this picture. The sewer stands on the right of the line in @fig:ore-price. It is a resource, not a reserve.

A price can move this line, and so can a law. In Germany sludge with 20 g of phosphorus or more in each kilogram of dry matter must give it back from 2029 on [@ubasludge2026]. And one can keep it out from the beginning. Since 2013 a washing powder for the home may have at most half a gram of phosphorus for one main wash in the European Union [@euphosphorus2012].
