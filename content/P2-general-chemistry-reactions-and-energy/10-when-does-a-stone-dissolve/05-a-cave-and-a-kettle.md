---
title: A cave and a kettle
---

Clean rain has a pH of 5.6, and Chapter 8 told you why: it holds a little carbon dioxide from the air. This is a thin acid. With the protons that it has, a litre of it could take about a tenth of a milligram of limestone. Yet water has made holes in mountains in which a church would fit. Where does so much acid come from?

It comes from the soil. Roots breathe, and so do the small living things that eat dead leaves. Their carbon dioxide cannot get out quickly between the grains. So the air in soil can hold 1 percent of it, more than twenty times as much as the air over the grass. Rain that goes down through this air takes the gas up, and meets the limestone below.

::: reaction rxn:sto-cave (Limestone, water and carbon dioxide)
$$
\ce{CaCO3(s) + CO2(g) + H2O(l) <=> Ca^2+(aq) + 2HCO3-(aq)}
$$
:::

Read it to the right, and you have the birth of a cave. The proton that the carbonate takes comes from carbon dioxide and water. The gas does not leave, as it did over the vinegar. It goes *in*, and it stays as hydrogencarbonate.

Read it to the left, and you have a stalactite. The drop comes out of its crack into a hall where the air has less carbon dioxide. Gas goes out of the drop. The reaction turns round, and stone comes back. No water has to dry up for this. @fig:sto-cave-map follows one drop on its way.

::: figure fig:sto-cave-map {fig=p2-10-cave-map width=1 interactive=cave-map}
A drop on its way through a hill, with the pressure of carbon dioxide around it, its pH, and the limestone that a litre of such water holds. The values are computed below for 25 °C, and the air in this cave is as fresh as the air outside. The pH of 4.9 in the soil comes only from the gas, like that of clean rain in Chapter 8.
:::

## Six facts for six unknowns {#sec:sto-six}

How much stone does the drop carry? In water with limestone and carbon dioxide there are $\ce{CO2}$, $\ce{HCO3-}$, $\ce{CO3^2-}$, $\ce{Ca^2+}$, $\ce{H3O+}$ and $\ce{OH-}$. Six unknown concentrations look like a wall. But you know a fact about each of them, and all six can be written with one unknown, $h$. @fig:sto-six-facts shows which fact leads to which ion.

::: figure fig:sto-six-facts {fig=p2-10-six-facts width=1}
The six facts as a map. The numbers are those of the derivation below. The gas gives the first concentration, and each arrow gives the next one. Then the charge has to agree, and this fixes $h$.
:::

::: derivation der:sto-calcite-co2 (Limestone under carbon dioxide)
The gas has the pressure $p$, in bar, and does not run out. All concentrations are divided by \qty{1}{mol/L}.

1. The gas and the water: $[\ce{CO2}] = K_\mathrm{H}\,p$, with $K_\mathrm{H} = 10^{-1.47}$.
2. The first proton: $[\ce{HCO3-}] = K_\mathrm{a1}[\ce{CO2}]/h$, with $10^{-6.35}$.
3. The second proton: $[\ce{CO3^2-}] = K_\mathrm{a2}[\ce{HCO3-}]/h$, with $10^{-10.33}$.
4. The stone: $[\ce{Ca^2+}] = K_\mathrm{sp}/[\ce{CO3^2-}]$, with $10^{-8.48}$.
5. The water: $[\ce{OH-}] = K_\mathrm{w}/h$, with $10^{-14.00}$.
6. The charge: the water has no charge as a whole, so
$$ 2[\ce{Ca^2+}] + h = [\ce{HCO3-}] + 2[\ce{CO3^2-}] + [\ce{OH-}]. $$ {#eq:sto-balance}

Put the first five into the sixth. When $h$ grows, the left side grows and the right side falls. So the two are equal for one value of $h$ and no other.
:::

::: lean der:sto-calcite-co2
**A computer checked this.** Lean took the six facts, with any constants above zero and any pressure above zero, and checked that exactly one $h$ above zero fits all of them. So the gas decides the pH, and with it how much stone dissolves. Lean did not check that a drop in a cave has the time to reach this point.
:::

The factors 2 in the last line are the charges. A calcium ion counts twice, because it carries two. Chapter 2 has checked the water of a river in the same way.

::: example ex:sto-cave (The water under the soil)
Take $p = 0.010$, soil air with 1 percent of carbon dioxide. The first fact gives $[\ce{CO2}] = 10^{-1.47} \times 0.010 = 3.39 \times 10^{-4}$. Now test values of the pH, as in Chapter 8. If there is too much plus, the pH must be higher.

| Try pH | plus, mol/L | minus, mol/L | so the pH is |
| --- | --- | --- | --- |
| 7.00 | $9.35 \times 10^{-3}$ | $1.52 \times 10^{-3}$ | higher |
| 8.00 | $9.36 \times 10^{-5}$ | $1.53 \times 10^{-2}$ | lower |
| 7.50 | $9.36 \times 10^{-4}$ | $4.80 \times 10^{-3}$ | lower |
| 7.20 | $3.72 \times 10^{-3}$ | $2.40 \times 10^{-3}$ | higher |
| 7.30 | $2.35 \times 10^{-3}$ | $3.03 \times 10^{-3}$ | lower |
| 7.26 | $2.83 \times 10^{-3}$ | $2.76 \times 10^{-3}$ | higher |
| 7.27 | $2.70 \times 10^{-3}$ | $2.82 \times 10^{-3}$ | lower |

So the pH is 7.26, and a little more. At 7.263 the two sides agree, and there $[\ce{Ca^2+}] = 1.39 \times 10^{-3}$. With \qty{100.09}{g/mol} this is 139 mg of limestone in each litre.

Do the same for the air outside, $p = 4.2 \times 10^{-4}$. You find pH 8.18 and $[\ce{Ca^2+}] = 4.88 \times 10^{-4}$, or 49 mg in a litre.
:::

The difference is what the hill loses and the cave wins: $139 - 49 = 90$ mg from each litre that drips. @fig:sto-cave-balance has the two sides of the charge as curves. Where they cross, the drop has its pH.

::: figure fig:sto-cave-balance {fig=p2-10-cave-balance width=1}
The charge of the plus ions falls with the pH, and that of the minus ions rises. They are equal at one place only. Left the water under the soil, right the water in outside air.
:::

Is that true for real water? We left out the crowd of ions and the pairs, as for gypsum. The U.S. Geological Survey has a program that counts them. In one example of its manual, calcite sits in water under a carbon dioxide pressure of $10^{-2}$ atm at 25 °C. That is our drop. The program finds pH 7.29 and 1.657 mmol of calcite in a litre, or 166 mg [@parkhurst2013, Table 16]. We have 7.26 and 139 mg. So the pH is good, and our stone is a sixth too small.

The error always goes that way. The simple model lets each ion feel no other, and so it gives *too little* stone. It is about 10 percent too low for outside air, and about 18 percent for a soil with 3 percent of carbon dioxide. We found this with the formulas for the crowd and the pairs of the same report as our constants [@ball1991]. With them the drop leaves about 110 mg from each litre, and not 90. All numbers for limestone in the rest of this section come from the simple model. Read them as a little too low.

## Eight times the gas, twice the stone {#sec:sto-cube}

A table of guesses gives a number and hides the pattern. Look at the drop at pH 7.26 again. Nearly all of the plus is calcium, and nearly all of the minus is hydrogencarbonate. So $[\ce{HCO3-}] = 2[\ce{Ca^2+}]$, as @rxn:sto-cave says. Its constant is
$$ K = \frac{[\ce{Ca^2+}]\,[\ce{HCO3-}]^2}{p} = \frac{K_\mathrm{sp}\,K_\mathrm{a1}\,K_\mathrm{H}}{K_\mathrm{a2}} = 10^{-\qty{5.97}{}} = \qty{1.07}{} \times 10^{-6}. $$
One ion and twice another, squared: this is the count of calcium fluoride once more. It gives
$$ [\ce{Ca^2+}] = \sqrt[3]{\frac{K p}{4}}. $$ {#eq:sto-cube}
For $p = 0.010$ the root is $1.39 \times 10^{-3}$, the same as from the table.

A cube root is slow. Eight times the carbon dioxide dissolves twice the stone, and not eight times. @fig:sto-against-co2 has the whole curve. It also settles your first prediction. A bottle of sparkling water has a few bar of carbon dioxide over it. At 1 bar a litre can hold 645 mg of limestone, thirteen times as much as in outside air. An open glass loses its gas, and then the stone comes back.

::: figure fig:sto-against-co2 {fig=p2-10-calcite-against-co2 width=1}
The limestone in a litre of water at 25 °C against the pressure of carbon dioxide, on log axes. The line rises by one step for each three steps to the right. Computed from @der:sto-calcite-co2.
:::

The air in a real cave is not as fresh as the air outside. In the cave in Gibraltar of the chapter's first page it had 2496 parts in a million, six times the outside air [@baker2014]. The water keeps 88 mg there and leaves 51. When wind blows through a cave, its stones grow faster.

::: simulation sim:sto-cave-drip (Your own cave) {sim=cave-drip}
The program solves the six facts for one litre three times: in the rock, in the cave when the gas has just left, and in the cave after the stone has come out. Without any change it takes the hill of @fig:sto-cave-map.

- Give the soil eight times the gas, with `-below 0.08`. The water carries twice the stone. Does it also leave twice the stone in the cave? Guess first.
- Close the cave until its air is like that in Gibraltar, with `-above 0.0025`. How much stone does each litre leave now?
- Let the water take its gas in the soil and meet the limestone later, far from any air, with `-closed`. What does this drop do to the walls of the cave?
:::

## Two full waters make a hungry one {#sec:sto-mixing}

Now something odd. Take water from under a thin soil, with $p = 0.0010$. It is full of limestone, with 65 mg in a litre. Take water from under a thick forest soil, with $p = 0.10$. It is full too, with 299 mg. Neither of them can dissolve another grain. Pour one litre of each together. What can the mixture do?

You might say: full and full is full. Look at the curve of @fig:sto-mixing. The mixture lies on the straight line between the two points, halfway. But the curve bends, and the line runs *under* it. With the carbon dioxide that the mixture has, the water could hold 238 mg, and it has 182. It is hungry.

::: figure fig:sto-mixing {fig=p2-10-mixing-corrosion width=1}
Calcite against the carbon dioxide that is dissolved in the water. Two full waters lie on the curve. Their mixture lies on the straight line between them, below the curve. It dissolves stone and uses up carbon dioxide on the way, until it reaches the curve again.
:::

It does not get 238, because the new stone costs carbon dioxide. When you follow all six facts in a closed mixture, each litre dissolves 37 mg more. So two streams that have done their work can start again where they meet, inside the rock and far from any soil. Water that hides in a crack for a long time has become harmless. A second crack that crosses the first wakes it up. The manual with our drop has such a case too. Ground water that is full of calcite and sea water that is more than full become hungry when they mix [@parkhurst2013, Table 16].

This is the lesson of every bent curve: the mean of two points on it is not on it.

## The stone that heat throws out {#sec:sto-kettle}

The second prediction was about cold and warm water. Sugar dissolves better in hot water, and so do most salts of the kitchen. Limestone does the reverse. When it dissolves, it gives off a little heat, \qty{9.6}{kJ/mol} at 25 °C [@ball1991, Table 2]. By the rule of Chapter 5, warmth then pushes the reaction back. From 25 to 90 °C the solubility product falls to less than a quarter. And carbon dioxide does what every gas does: it leaves warm water. @fig:sto-warm has both together.

::: figure fig:sto-warm {fig=p2-10-warm-less-soluble width=1}
Left, the solubility product of calcite from 0 to 90 °C. Right, the limestone in a litre of water, with the carbon dioxide of soil and with that of outside air. The constants at each temperature come from the formulas in the report of the U.S. Geological Survey [@ball1991, Table 2]. The ions ignore each other.
:::

Now you can read a kettle (@fig:sto-kettle). Cold tap water from a limestone country comes in with, say, 139 mg in a litre. It heats up, and boiling carries the gas away with the steam. At 90 °C, with no more carbon dioxide than outside air has, a litre can hold 20 mg. The other 119 mg have to go somewhere, and most of them go where the water is hottest, to the heater. That is the crust. It is the same stone as the stalactite. The cave loses gas. The kettle loses gas and gets hot.

::: figure fig:sto-kettle {fig=p2-10-kettle width=1}
A kettle as a cave. Gas leaves with the steam, the water gets hot at the heater, and limestone settles there. The two bars have the limestone that a litre can hold before and after.
:::

A spoon of vinegar or citric acid takes the crust away again, by the leak of @sec:sto-leak. Do it in a cold kettle with the plug out, because hot vinegar stings in the eyes and the nose. Take no other cleaner with it, and rinse the kettle well before the next tea. This also explains the egg. Hot water does not take the shell, it is the worst water for that. Cold vinegar does.

## One layer in ten seconds {#sec:sto-years}

A stalactite of one metre hangs in many show caves. How old is it? The theory of its shape has the numbers of a typical one [@short2004]. It gets about 1 cm longer in a century, and its radius is near 5 cm. Some \qty{40}{cm^3} of water run over it in each hour.

::: example ex:sto-stalactite (What stays of the drop)
*The new stone.* A disc of 5 cm radius and 1 cm height has $3.14 \times 5^2 \times 1 = \qty{79}{cm^3}$. Calcite has \qty{2.71}{g/cm^3}, so this is 0.21 kg in a century.

*The water.* A century has 877,000 hours. At \qty{0.040}{L} in an hour, 35,000 L run past.

*The offer.* With 90 mg from each litre, the water could leave $35{,}000 \times 0.090 = 3200$ g.

So only about 7 percent of the offer stays on the stalactite (@fig:sto-seven). The rest drips off with the water, and a stalagmite grows below. At 1 cm in a century, one metre takes ten thousand years.
:::

::: figure fig:sto-seven {fig=p2-10-seven-of-a-hundred width=0.95}
One century at the tip of a stalactite, from the numbers of the example. Each small square is a hundredth of the stone that the water could leave.
:::

A stalagmite can be much faster. The one in Gibraltar grew by 0.9 mm each year. Can you see that as atoms? In a crystal of calcite, layers of calcium ions and layers of carbonate ions follow each other, 142 pm apart (@fig:sto-calcite). So a pair of layers is 284 pm high. In one year $0.9 \times 10^{-3}/(284 \times 10^{-12}) = 3.2$ million pairs of layers came down. A year has 32 million seconds. If the crystal grew along this direction, one pair of layers was finished every ten seconds, for fifty years.

::: figure fig:sto-calcite {fig=p2-10-calcite-3d width=1 interactive=calcite-3d}
A piece of a calcite crystal from the side, drawn from the entry 7020139 of the Crystallography Open Database [@cod7020139]. The layers of calcium and carbonate lie flat. The flat carbonate ions turn by half a turn from one layer to the next.
:::

Stone that comes and goes with a gas is nearly the whole story of limestone on the Earth. The sea holds far more of it than all caves, and Chapter 13 goes there.

::: check chk:a-cave-and-a-kettle
1. The carbon dioxide in a soil goes from 0.5 to 4 percent when summer comes. How does the limestone in the water change?
2. A stalactite grows in a cave where the air is full of water vapour. Why does this not stop it?
3. Your friend fills a kettle with rain water. After a year there is no crust. Why?
4. In @eq:sto-balance, which two terms can you leave out at pH 7.26 without a change in the third digit? Test it with the numbers of @ex:sto-cave.
:::
