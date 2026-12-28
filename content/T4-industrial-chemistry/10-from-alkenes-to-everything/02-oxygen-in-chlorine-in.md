---
title: Oxygen in, chlorine in
---

Two gases in this section must never get out. Ethylene oxide burns easily and harms the DNA of a cell, and people who worked with it got cancers of the blood more often [@nciethyleneoxide2024]. Vinyl chloride burns easily too, and it can cause a rare cancer of the liver [@ncivinylchloride2024]. In the United States the law allows for each of them *one part in a million* in the air that a worker breathes, as a mean over eight hours [@cfrethyleneoxide2026; @cfrvinylchloride2026].

Why make them at all? Because they do not stay what they are. Nearly all of the ethylene oxide is used up in the next plant [@wikipediaethyleneoxide2026], and most of it goes on to coolant and to polyester [@doeethylene2000]. And nearly all of the vinyl chloride becomes PVC, which is not known or suspected to cause cancer [@ncivinylchloride2024]. They are stations on a way, like the ethene in its tube.

## A servant that costs more than the master {#sec:ole-old-way}

In 1859 Charles-Adolphe Wurtz made ethylene oxide for the first time. The first factory for it began in 1914 [@wikipediaethyleneoxide2026]. It used a detour. The oxygen did not come from the air. Chlorine and water put it in, and lime took the chlorine out again. All steps together say:

$$\ce{C2H4 + Cl2 + Ca(OH)2 -> C2H4O + CaCl2 + H2O}.$$ {#eq:ole-old-way}

Look for the chlorine on the right. There is none in the product. It came in as an element, expensive and poisonous, and it goes out as calcium chloride, a salt that few people want. The chlorine was a servant who opened the door, and he had to be paid for each molecule.

::: figure fig:ole-two-ways-to-an-oxide {fig=t4-10-two-ways-to-an-oxide width=1}
What goes into one tonne of ethylene oxide, and what comes out with it. Left the old way over chlorine, by its equation. Right the way over silver, when 80 of 100 ethene become the ring. The width of a band is its mass.
:::

## Silver {#sec:ole-silver}

In 1931 Theodore Lefort in France found that silver can do it directly, and in 1937 the first plant used it [@wikipediaethyleneoxide2026]:

$$\ce{2C2H4 + O2 -> 2C2H4O}.$$ {#eq:ole-silver-way}

No atom is left over. The chlorine, the lime and the salt are gone. How does silver do this?

Think of the surface of the metal as a field. Oxygen lands there and stays for a while, and ethene that comes by can pick up *one* oxygen atom (@fig:ole-silver-holds-one-oxygen). Silver holds oxygen strongly enough to split it and weakly enough to give it away. Which oxygen on the silver does the work, and how it sits there, is still a subject of new papers [@guosilver2024]. So take the figure as an idea and not as a photograph.

::: figure fig:ole-silver-holds-one-oxygen {fig=t4-10-silver-holds-one-oxygen width=1}
An idea of what silver does, in three frames: oxygen lands, one oxygen atom meets one ethene, and the ring leaves. Below stands the other fate, in which the ethene stays too long and burns.
:::

## Two valleys {#sec:ole-two-valleys}

Now to the question of the beginning. The heats at 25 °C come from tables [@linstrom2026]:

$$\ce{C2H4 + 1/2O2 -> C2H4O}\qquad \Delta H = -105\ \text{kJ/mol},$$
$$\ce{C2H4 + 3O2 -> 2CO2 + 2H2O(g)}\qquad \Delta H = -1323\ \text{kJ/mol}.$$

The second valley is 13 times as deep (@fig:ole-oxide-or-ash). If depth decided, there would be no ethylene oxide in the world. And the ring is not safe when it has formed. It can burn as well, and 1218 kJ/mol are still waiting.

::: figure fig:ole-oxide-or-ash {fig=t4-10-oxide-or-ash width=1}
Two ways down from one start. The depths are to scale, from the heats of the tables. The hills are drawn by hand: they show only that the way to the ring has the lower one on silver.
:::

So the answer is the second one of the three: a catalyst that makes the way to the ring *faster*. This is kinetic control, as in the cold flask of Volume O1 (@def:cjg-kinetic-control). The first answer sounds good, and it fails. When there is little oxygen, some ethene burns to the end all the same, and the rest finds nothing.

There is a price for living on a slope. The ring must leave before it burns. So the plant lets only a small part of the ethene react in one pass, between 7 and 15 percent, because more would mean a worse selectivity [@keijzer2025]. The rest goes round (@def:rec-recycle). You know this from the cracker: jump off before the end of the line.

::: example ex:ole-two-oxides (Two ways to one tonne)
*The question.* What does one tonne of ethylene oxide need by the old way and by silver, and what is left?

*The old way.* The molar masses are 28.05 for ethene, 70.90 for chlorine and 74.09 for lime, together 173.0 g. The ring weighs 44.05 g. So the atom economy is $44.05/173.0 = 25.5$ percent. For one tonne of the ring there come $110.98/44.05 = 2.52$ t of calcium chloride and 0.41 t of water.

*Silver, if all went well.* The atom economy is 100 percent. One tonne needs $28.05/44.05 = 0.637$ t of ethene and 0.363 t of oxygen.

*Silver, with a selectivity of 80 percent.* This is a round number of ours. Now $0.637/0.80 = 0.796$ t of ethene are needed. A fifth of it burns, and each of these ethene gives two $\ce{CO2}$:
$$ 2\times\frac{\qty{44.01}{}}{\qty{44.05}{}}\times\left(\frac{1}{\qty{0.80}{}}-1\right) = \qty{0.50}{}\ \text{t of carbon dioxide.} $$

*Look back.* The equation promised that nothing is left. The plant leaves half a tonne of carbon dioxide. The atom economy knows only the wanted equation. The selectivity knows the other one, too. You need both.
:::

The report of the United States government says it in one line: the way over silver has the lower yield, and it is much cheaper all the same [@doeethylene2000]. Air costs nothing, and chlorine does.

## What one percent is worth {#sec:ole-selectivity}

Let $S$ be the selectivity as a number between 0 and 1. Then one tonne of the ring needs

$$ m(\text{ethene}) = \frac{\qty{0.637}{}\ \text{t}}{S}, \qquad m(\ce{CO2}) = \qty{2.00}{}\ \text{t}\times\left(\frac1S - 1\right). $$ {#eq:ole-ethene-per-tonne}

::: figure fig:ole-selectivity-and-carbon {fig=t4-10-selectivity-and-carbon width=1 interactive=silver-percent}
Ethene and carbon dioxide for one tonne of ethylene oxide, against the selectivity. Computed from @eq:ole-ethene-per-tonne. Two points are marked, at 80 and at 90 percent.
:::

Move the point in @fig:ole-selectivity-and-carbon from 80 to 90 percent. The ethene falls from 0.796 to 0.708 t. That is 11 percent less. The carbon dioxide falls from 0.50 to 0.22 t, to less than a half. And one more thing falls: the heat. Burning gives 13 times as much heat as the wanted step. So at 80 percent the plant has to carry away 9.9 GJ for each tonne, and at 90 percent only 5.7. A better silver needs less ethene, less oxygen and a smaller cooler. That is why people still work on it after ninety years.

## Chlorine that comes back {#sec:ole-chlorine-round}

PVC is more than one half chlorine (@ex:btl-chlorine-in-pvc). So here chlorine is no servant. It is wanted in the product. The first idea has two steps. Chlorine adds to ethene, and then heat takes hydrogen chloride away:

$$\ce{C2H4 + Cl2 -> C2H4Cl2}, \qquad \ce{C2H4Cl2 -> C2H3Cl + HCl}.$$ {#eq:ole-two-steps-chloride}

Two chlorine atoms went in. One is in the vinyl chloride, and the other one leaves as hydrogen chloride, a gas that burns the skin and the eyes [@njhydrogenchloride2016]. What can one do with a mountain of it?

The answer is a second way into the same middle product. Air and hydrogen chloride together can do what chlorine does:

$$\ce{C2H4 + 2HCl + 1/2O2 -> C2H4Cl2 + H2O}.$$ {#eq:ole-oxychlorination}

::: figure fig:ole-chlorine-goes-round {fig=t4-10-chlorine-goes-round width=1}
The balanced plant for vinyl chloride. One half of the ethene meets fresh chlorine, and the other half meets the hydrogen chloride that comes back. The numbers are tonnes for one tonne of vinyl chloride, from the equations, without losses.
:::

Now fit the two together (@fig:ole-chlorine-goes-round). Two ethene take fresh chlorine, and two others take hydrogen chloride. All four become vinyl chloride, and they set free four hydrogen chloride. Just these four are what the second pair needs. The sum is

$$\ce{4C2H4 + 2Cl2 + O2 -> 4C2H3Cl + 2H2O}.$$ {#eq:ole-balanced}

All chlorine is in the product, and water is the only thing that leaves. The engineers call it the *balanced process*, and it is one of the two ways that run today [@wu2026].

::: example ex:ole-vinyl-chloride (Where is the chlorine?)
*The question.* How much chlorine does one tonne of vinyl chloride need, with and without the way back?

*The product.* Vinyl chloride weighs 62.50 g/mol, and 35.45 of it is chlorine. So 56.7 percent of the product is chlorine, 0.567 t in a tonne.

*Without the way back.* @eq:ole-two-steps-chloride takes a whole $\ce{Cl2}$ for one vinyl chloride: $70.90/62.50 = 1.13$ t. Only one half stays. The other half leaves in 0.58 t of hydrogen chloride.

*With the way back.* @eq:ole-balanced takes half a $\ce{Cl2}$: 0.567 t. That is all in the product.

*Look back.* The atom economy goes from 63 to 87 percent. The missing 13 percent are water. And a plant that has no use for its hydrogen chloride has a disposal problem of the same size as its product.
:::

The other way that runs today starts from ethyne, which the trade calls *acetylene*. Hydrogen chloride adds to its triple bond, and nothing is left over. On paper it is the better equation. But its catalyst contains mercury [@wu2026], a metal that harms the nerves [@atsdrmercury2024]. @sec:ole-graveyard comes back to it.

> **How the limit came.** Before 1974 workers in PVC plants commonly breathed air with about 1000 parts in a million of vinyl chloride. In 1974 the first cases of the rare liver cancer in such workers were reported [@wikipediavinylchloride2026]. The law of today says 1 part, as a mean over eight hours, and never more than 5 as a mean over a quarter of an hour [@cfrvinylchloride2026]. PVC is still made, in plants that are tight.

::: figure fig:ole-check-which-route {fig=t4-10-check-which-route width=0.92}
Two invented routes to one product, for question 3.
:::

::: check chk:oxygen-in-chlorine-in
1. The old way to ethylene oxide had an atom economy of 25.5 percent. Which reagent is mostly to blame, and where did its atoms go?
2. The atom economy of the silver way is 100 percent. Why does carbon dioxide leave the plant?
3. Which route in @fig:ole-check-which-route needs less raw material for a tonne of product? Compute before you decide.
4. In the balanced plant the two halves have to run at the same speed. What piles up when the half with fresh chlorine runs faster?
:::
