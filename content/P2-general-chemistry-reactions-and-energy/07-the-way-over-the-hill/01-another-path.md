---
title: Another path
---

What can yeast change in a glass of peroxide? Chapter 6 left us few choices. The rate constant is $k = A\,e^{-E_\mathrm{a}/RT}$, and it holds three quantities. The temperature is not the answer: the glass gets warm only after the foam has started, and by 20 K at most. Ten degrees make a reaction a few times faster. From a year to a minute is a factor of half a million.

That leaves $A$ and the activation energy. The activation energy stands in an exponent, so a small change of it does much. Let us look at the hill first.

## The hill in pure water {#sec:cat-hill-alone}

For a molecule of peroxide to fall apart by itself, its two oxygen atoms have to come apart. This takes 210 kJ/mol. The authors who give this number draw a hard conclusion from it: a pure solution of peroxide should be completely stable at room temperature [@petersson2026]. How stable is that?

::: estimate est:cat-alone (How long would it last?)
We need a pre-exponential factor. For one molecule that breaks in two we take the value of $\ce{N2O5}$ from Chapter 6, about $\qty{4e13}{1/s}$. This is a guess. At 25 °C,
$$ k = \qty{4e13}{1/s} \times e^{-210/\qty{2.479}{}} = \qty{6e-24}{1/s}, $$
and the half-life $\ln 2/k$ is about $\qty{1e23}{s}$, or $3 \times 10^{15}$ years. The guess may be wrong by a factor of a thousand. The answer stays the same: no bottle has ever lost its peroxide in this way.
:::

@fig:cat-how-long puts this time on one line with three others of this chapter.

::: figure fig:cat-how-long {fig=p2-07-how-long width=1}
Half-lives at room temperature. Each step along the line is a factor, not a sum. The 20 s for yeast are only an example, because they depend on how much yeast you take. The two times for cane sugar belong to @sec:enzymes.
:::

But real bottles do lose it, slowly. In 1991 five chemists pumped pure water with peroxide through hot tubes. In a tube of stainless steel the peroxide fell apart about 100 times faster than in a tube of Teflon [@lin1991, abstract]. The water was the same. So the reaction does not happen in the water. It happens at the wall.

This changes the question. The molecules in the bottle do not climb the hill of 210 kJ/mol a little faster. They go another way.

| Where the peroxide falls apart | Activation energy (kJ/mol) | Source |
|:--|--:|:--|
| in the water, when the $\ce{O-O}$ bond breaks | 210 | [@petersson2026] |
| on the wall of a steel tube, 100 to 280 °C | 62 | [@lin1991, abstract] |
| in water with iodide ions | 56 | [@dolhun2012] |
| in catalase, the enzyme of a mould | 12.9 ± 0.7 | [@milek2018] |

*Four paths for one reaction. The number for iodide is second-hand: a teaching text gives it after a book of 1947.*

@fig:cat-four-hills draws them to one scale. The last bar is $RT$, the measure of the energy that molecules have from the heat of the room.

::: figure fig:cat-four-hills {fig=p2-07-four-hills width=1}
The four activation energies, and beside each how many times $RT$ it is. The part of the meetings with enough energy is $e$ to the minus this number.
:::

The same text gives 75 kJ/mol for peroxide "without a catalyst", and you will meet this number in other books. It is much less than the bond costs. So in that liquid, too, the molecules hardly went over the hill of 210 kJ/mol by themselves. Something helped, perhaps the wall of the vessel, and nobody had put it there on purpose.

The last line leads back to the yeast. [Catalase]{.idx} is an [enzyme]{.idx}, a protein that a living cell makes to speed up a reaction. Peroxide forms in cells as a by-product and harms them, and nearly all cells that live in air have catalase against it. Baker's yeast has two kinds of it [@martins2019]. @fig:cat-three-views-peroxide shows the yeast in three views.

::: figure fig:cat-three-views-peroxide {fig=p2-07-three-views-peroxide width=1}
Yeast in peroxide. The brown body stands for one molecule of catalase. In truth it is thousands of times heavier than a molecule of peroxide.
:::

::: definition def:cat-catalyst (Catalyst) {lean="none: a definition in words"}
A **catalyst** is a substance that takes part in a reaction, makes it faster, and is there again at the end in the same amount.
:::

The catalyst stands over the arrow of an equation, not on its sides. It enters, and it leaves.

## The same ends {#sec:cat-same-ends}

Now draw the hills. @fig:cat-profile-peroxide has three of them to scale, and one pair of ends.

::: figure fig:cat-profile-peroxide {fig=p2-07-profile-peroxide width=1}
Three paths from hydrogen peroxide to water and oxygen, for 1 mol of peroxide. The heights are those of the table. The curves between them are drawn, and each path shows only its highest hill.
:::

A path with a catalyst starts from the same molecules and ends at the same molecules. So $\Delta H$ is the same, whatever happens on the way. That is what a state function means.

::: example ex:cat-heat-same (The same heat, a year or a minute)
A cup with 100 g of 3 percent peroxide holds 0.0882 mol of it (@ex:hea-peroxide). Both ways it gives out
$$ \qty{0.0882}{mol} \times \qty{94.66}{kJ/mol} = \qty{8.35}{kJ}. $$
With yeast this heat comes in a minute or so, and the cup gets warm. Suppose the same cup needs a year, which is $\qty{3.16e7}{s}$. Then it gives out
$$ \qty{8350}{J} / \qty{3.16e7}{s} = \qty{2.6e-4}{W}. $$
This is a quarter of a milliwatt. The cup loses it to the room as fast as it comes, and no thermometer in the kitchen shows it.
:::

Power times time is heat, so in a graph of the power the heat is an area (@fig:cat-same-heat).

::: figure fig:cat-same-heat {fig=p2-07-same-heat width=0.8}
The heat of the same cup in one, two and four minutes. The blocks have the same area. With 1 cm for each minute, the block for a year would be 5.3 km long, and far too low to draw.
:::

So yeast does not make heat, and it gives no energy to the molecules. A molecule on the low path gets the energy for its small hill where molecules always get it: from its neighbours, which bump into it.

## Two roads are open {#sec:cat-two-roads}

::: model mod:cat-lower-barrier (A second path beside the first) {lean="none: a model"}
With a catalyst a reaction has two paths side by side. Each path has its own $A$ and its own activation energy. The rates of the paths add. The old path stays as it was.
:::

You will often read that "a catalyst lowers the activation energy". It is a short way to speak, and it can mislead. Nothing pushes the old hill down. A new way opens, and its highest point is lower. @fig:cat-pass-and-tunnel compares it with a road.

::: figure fig:cat-pass-and-tunnel {fig=p2-07-pass-and-tunnel width=0.8}
Two villages and a mountain. The tunnel does not make the mountain lower, and it does not move the villages. The pass is still open, but few people take it.
:::

The picture has its limits. A driver chooses the tunnel. A molecule chooses nothing: it is pushed about, and it gets over a low hill more often because more pushes are strong enough. The hill is a hill of energy and not a place in the glass. And a tunnel could be flat, while the new path of a reaction nearly always has a hill of its own.

How many more pushes are strong enough? @fig:cat-fraction-over shows the part $f = e^{-E_\mathrm{a}/RT}$ on a logarithmic axis, for each height of the barrier. The line is straight, so equal steps down the hill give equal factors.

::: figure fig:cat-fraction-over {fig=p2-07-fraction-over width=0.8 interactive=fraction-over}
The part of the meetings that have at least the activation energy, at 25 °C. With 50 instead of 80 kJ/mol it is 180,000 times as large.
:::

::: derivation der:cat-ten-times (How much lower for ten times faster?) {lean="none: one line of algebra"}
Two paths with the same $A$ have the ratio
$$ \frac{k'}{k} = e^{(E_\mathrm{a} - E_\mathrm{a}')/RT}, $$ {#eq:cat-factor}
where $k'$ and $E_\mathrm{a}'$ belong to the new path. The ratio is ten when $E_\mathrm{a} - E_\mathrm{a}' = RT \ln 10$. At 25 °C this is \qty{5.71}{kJ/mol}.
:::

So at room temperature each 5.7 kJ/mol gives a factor of ten. This is a small amount of energy. A single $\ce{O-H}$ bond has about eighty times as much. So a small change in the way a molecule is held can change a rate by powers of ten.

::: example ex:cat-factor (Iodide against catalase)
The activation energy is 56 kJ/mol with iodide and 12.9 kJ/mol with catalase. If $A$ were the same for both, catalase would be faster at 25 °C by
$$ \exp\left(\frac{\qty{56000}{J/mol} - \qty{12900}{J/mol}}{\const[4]{R} \times \qty{298.15}{K}}\right) = \qty{3.6e7}{}. $$
:::

Is $A$ the same? Hardly. In $A$ stands how often the molecules meet the catalyst and how well they must be turned. It also holds the amount of the catalyst: twice the yeast gives twice the meetings, and so twice the $A$. One should therefore read a factor like $10^7$ as "millions of times" and not as "36 million".

## Where the old path wins {#sec:cat-crossing}

Is the path with the low hill always the fast one? Look at the two lines of Arrhenius in @fig:cat-arrhenius-two-lines, one for steel and one for the molecules by themselves.

::: figure fig:cat-arrhenius-two-lines {fig=p2-07-arrhenius-two-lines width=0.8}
Peroxide in water, on a steel wall and by itself. The thick part was measured in a tube 4 mm wide [@lin1991, abstract]. The dashed line has the measured barrier of 210 kJ/mol and the $A$ that we guessed above. Water is not a liquid at the crossing. The lines are extended only to show the idea.
:::

The low hill gives the flat line. Toward the left, where it is hot, the steep line gains on it, and at some temperature it overtakes. There most molecules have enough energy for any hill, and the values of $A$ decide. The wall has few places and the water has many molecules, so the wall loses.

This is a general trait. Catalysts matter most where it is cool. A living body at 37 °C can use no flame, so it needs enzymes for nearly all of its reactions. In a flame a catalyst has little to do.

One thing is still open. Suppose the reaction can also go backward, uphill from water and oxygen. Does the tunnel help in that direction too?

::: check chk:another-path
1. A friend says: "The yeast gives the peroxide the energy that it needs." What would you see after the tenth portion of fresh peroxide if this were true?
2. A catalyst lowers the highest barrier from 80 to 57 kJ/mol, with the same $A$, at 25 °C. How many times faster is the reaction? Use the rule of 5.7 kJ/mol.
3. Why does the steel tube not end the reaction in the water itself? What became of that path?
4. Two catalysts give the same rate at 25 °C. One has an activation energy of 30 kJ/mol, the other 70. Which one is better at 60 °C?
:::
