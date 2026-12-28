---
title: A better solvent
---

The least amount of solvent hangs on one number, $K$. So the best way to save solvent is not a better tower. It is a better solvent.

## Water for a farm {#sec:abx-water-for-a-farm}

::: example ex:abx-biogas (Biogas and water)
Biogas has 40 percent of carbon dioxide and 60 percent of methane. It shall leave with 2 percent. How much water does one cubic metre of it need, at 25 °C and 10 bar?

*The agreement.* At 25 °C and 1 bar water holds $3.4\times10^{-4}$ mol/m³ of carbon dioxide for each pascal [@sander2023]. A cubic metre of water has 55,300 mol. So
$$ K = \frac{\qty{5.53e4}{}}{\qty{3.4e-4}{}\times10^{5}} = 1630 $$
at 1 bar, and 163 at 10 bar.

*What must go over.* Count per mole of methane, since much gas is lost on the way. Then 0.667 mol of carbon dioxide comes in and 0.0204 mol may stay. So 0.646 mol goes into the water.

*The least water.* At best the water at the bottom agrees with 40 percent: $x = 0.40/163 = 0.00245$. For 0.646 mol this takes $0.646/0.00246 = 262$ mol of water. (The 0.00246 is the ratio $X$, @eq:abx-ratios.)

*In litres.* One cubic metre of biogas, counted at 0 °C and 1 bar, has 44 mol, and 26.4 mol of it is methane. So the water is $262\times26.4 = 6900$ mol, or 125 L.

*Look back.* At 1 bar it would be 1250 L, more than a cubic metre of water for a cubic metre of gas. So such plants work under pressure. They also cool the water, usually below 10 °C [@wikipediabiogas2026]. At 10 °C the least amount falls from 125 to 83 L.
:::

The water also takes a little methane, some percent of it. This is lost money, and methane in the air warms the climate. So a wash has to be judged by two numbers: what it takes, and what it takes *by mistake*.

## A solvent that reacts {#sec:abx-amines}

Water holds carbon dioxide only by weak forces, and it takes as much as the pressure presses in. Some solvents hold it in another way. They have molecules that react with it.

::: figure fig:abx-solvent-shapes {fig=t2-10-solvent-shapes width=1}
Two amines that are used in water to wash gases. On the left 2-aminoethanol, called MEA. On the right N-methyldiethanolamine, called MDEA. The nitrogen atom does the work, and the OH groups keep the molecule in the water.
:::

An amine is a base, with a nitrogen atom that has a free pair of electrons (@fig:abx-solvent-shapes). In water it takes up carbon dioxide and makes ions, which cannot fly away. Now the amount depends less on the pressure and more on the number of amine molecules. With MEA, one molecule of carbon dioxide needs about two of the amine. With MDEA it is about one, but the reaction is slower [@wikipediaaminegas2026; @wikipediamdea2026].

Two things change in the tower. The curve of the agreement bends, because the amine fills up. So you draw it, and you do not use a formula. And in the film of water the gas meets the amine after a short way. This makes $k_\mathrm{w}$ larger, which is what carbon dioxide needs (@ex:abx-side). Volume O2 explains the reaction and Volume T6 its speed. What such a wash costs at a power plant stands in Volume T21.

## It has to give back {#sec:abx-give-back}

After one pass the solvent is full. If you poured it away, you would need a river. So each wash has a second tower that empties the solvent, and the two stand in a loop (@fig:abx-amine-loop).

::: figure fig:abx-amine-loop {fig=t2-10-amine-loop width=1}
Flow sheet of a wash with a loop. On the left the solvent takes in, cool and under pressure. On the right it gives back, hot or without pressure. The solvent goes round and is not used up.
:::

To empty it, turn both knobs back. Let the pressure go, and water gives its gas back. Heat it, and an amine lets go. Then the line lies below the curve, and the second tower strips.

Here is a law of the trade: *the firmer the grip, the dearer the release.* A solvent with a strong bond needs little flow, but each molecule has to be boiled out again. For MEA this heat can be up to 70 percent of the running costs [@wikipediaaminegas2026]. A solvent with a weak grip is easy to empty, and you have to pump a lot of it. No solvent wins on both sides.

One part of the heat can be saved. The solvent must be cool in the first tower and hot in the second, and it goes round all day. So let the hot stream warm the cold one, in a heat exchanger in counter-flow, as in Chapter 7 (@fig:abx-heat-back-in-the-loop).

::: figure fig:abx-heat-back-in-the-loop {fig=t2-10-heat-back-in-the-loop width=1}
The exchanger in the loop, with our round numbers. The empty solvent comes from the second tower with 120 °C and leaves with 50 °C. The full one comes with 40 °C and leaves with 110 °C.
:::

Without it, each kilogram of solvent would have to be heated by 80 K, from 40 to 120 °C. With it, 10 K are left. So seven eighths of this heat goes round and round. The heat that breaks the bond is not saved.

## A liquid instead of a gas {#sec:abx-liquid}

Now let the *feed* be a liquid too. An acid is dissolved in water, thin, and you want it out. To boil off all the water would cost much heat. So bring a second liquid that does not mix with water and holds the acid better. This is an extraction (@def:dis-extraction), and all the tools of this chapter fit.

::: figure fig:abx-acid-in-two-liquids {fig=t2-10-acid-in-two-liquids width=1}
An acid between water and a second liquid, after shaking and settling. The ratio is 2, and the volumes are equal. So of 30 molecules 20 are above and 10 below. Counted by hand.
:::

The agreement is again one number. Let $\kappa$ be the concentration in the solvent divided by the concentration in the water, at rest (@fig:abx-acid-in-two-liquids). Volume F2 calls it $K$. We need another letter, because our $K$ belongs to a gas and goes the other way round: a *large* $\kappa$ is a good solvent. With the volumes $V_\mathrm{S}$ of solvent and $V_\mathrm{W}$ of water the wash factor is
$$ \Phi = \kappa\,\frac{V_\mathrm{S}}{V_\mathrm{W}} , $$ {#eq:abx-extraction-factor}
and it says the same as before: what the solvent can hold, over what comes. With this $\Phi$ @thm:abx-kremser holds for two liquids too.

::: example ex:abx-acid (One litre of solvent, three ways)
One litre of water has some acid in it. You have one litre of solvent, and $\kappa$ = 2. How much of the acid stays in the water?

*All at once.* $\Phi = 2$, so $1/(1 + 2) = 33.3$ percent stays.

*Three times with fresh thirds.* For each third $\Phi = 2/3$, and $1/(1 + 2/3) = 0.6$ stays. After three times it is $0.6^3 = 21.6$ percent. This way is called [crossed]{.idx}.

*Three stages in counter-flow.* The whole litre goes through each stage: $1/(1 + 2 + 4 + 8) = 6.7$ percent.

*Look back.* It is the same litre in all three. With five stages the crossed way leaves 18.6 percent and the counter-flow 1.6.
:::

::: figure fig:abx-cross-and-counter {fig=t2-10-cross-and-counter width=1}
Two ways to use one litre of solvent in three stages. Crossed: each stage gets a fresh third, and three thin streams leave. Counter-flow: the whole litre meets each stage once, and it leaves rich.
:::

::: figure fig:abx-counter-wins {fig=t2-10-counter-wins width=1}
What stays in the water, against the number of stages, for the litre of solvent of @ex:abx-acid. The crossed way comes to rest at 13.5 percent. The counter-flow does not stop. Computed.
:::

In the crossed way each fresh third meets water that has already lost much, and it leaves half empty (@fig:abx-cross-and-counter). In counter-flow the solvent meets richer and richer water, and it leaves nearly full.

But counter-flow has a limit. It still needs a wash factor above 1.

::: example ex:abx-weak (A weak solvent)
Now let $\kappa$ be 0.9, with one litre of solvent for one litre of water, and five stages in counter-flow. Then
$$ \frac{1}{1 + \qty{0.9}{} + \qty{0.9}{}^2 + \qty{0.9}{}^3 + \qty{0.9}{}^4 + \qty{0.9}{}^5} = 21 \text{ percent} $$
stays. With a hundred stages 10 percent would stay, because $\Phi$ is below 1. Take *two* litres of solvent, and $\Phi$ is 1.8. Now five stages leave 2.4 percent.

*Look back.* A look at $\Phi$ tells you which knob to turn. Below 1 turn the tap, above 1 add stages.
:::

## Shake, then wait {#sec:abx-mixer}

Gas and water part by themselves in a moment. Two liquids do not. So a stage of an extraction often is a pair of boxes: a small one with a stirrer, the *mixer*, and a large calm one, the *settler* [@wikipediamixersettler2026]. Many such pairs stand in a row, and the two liquids go through the row in opposite directions (@fig:abx-mixer-and-settler).

::: figure fig:abx-mixer-and-settler {fig=t2-10-mixer-and-settler width=1}
Three stages in a row, each with a mixer and a settler. In the mixer the two liquids agree. In the settler they part. The water goes to the right and the solvent to the left.
:::

How hard should the mixer stir? Small drops have much surface, and the acid crosses fast. But small drops also rise slowly. By @eq:vsc-settling the speed goes with the *square* of the width. Take oil in water, with 200 kg/m³ between the densities. A drop of 0.1 mm rises 10 cm in 1.5 minutes. A drop of 10 µm takes 2.5 hours, and one of 1 µm ten days.

::: figure fig:abx-drops-too-small {fig=t2-10-drops-too-small width=1}
The same two liquids after a gentle and after a wild stirring. On the left the drops have joined and there are two layers. On the right the drops are so small that they hang in the water.
:::

So a stirrer that is too strong makes a white milk that does not part, an *emulsion* (@fig:abx-drops-too-small). Everything has gone over, and you cannot get at it. *The best drop is small enough to be quick and large enough to leave.*

## Four questions to a solvent {#sec:abx-solvent-card}

::: figure fig:abx-solvent-card {fig=t2-10-solvent-card width=1}
A card for every solvent. Four questions, and the number or the word that answers each. The last column says what goes wrong when the answer is no.
:::

Before you compute a tower, ask the solvent four questions (@fig:abx-solvent-card).

1. *Does it take much?* Look at $K$ or at $\kappa$. This sets the least flow.
2. *Does it take only this?* Methane in the water, or water in the solvent, is lost or has to be won back.
3. *Does it give back?* The loop runs a thousand times, and each round pays for the release.
4. *Does it harm nobody?* Some of it always gets away, into the gas, into the water, or through a leak. Then it matters if it burns, if it is poisonous, and if it stays in a river. Volume T3 has more on this.

Water gets a poor mark for the first question and full marks for the last. This is why people try it first.

::: figure fig:abx-history-coal-gas {fig=t2-10-history-coal-gas width=1}
Story. A gas works of the 1800s, with its washing towers. Coal was heated without air, and the gas was cooled, washed and sent into the lamps of the town. Drawn by us.
:::

They tried it early. In the 1800s towns burned gas that was made from coal. It had ammonia in it, and ammonia can corrode pipes. So the gas works let it rise through tall towers with bricks or trays inside, while water trickled down (@fig:abx-history-coal-gas). The water with the ammonia was no waste. Some works made ammonium sulfate from it and sold it as a fertilizer [@wikipediagashistory2026]. Here the wash earned money with what it took out.

::: check chk:a-better-solvent
1. A wash of biogas runs at 5 bar in the place of 10. By which factor does the least water change?
2. Which two changes empty a solvent, and what does each of them do to the line and the curve?
3. An acid has $\kappa$ = 4. You use half a litre of solvent for each litre of water, in two stages in counter-flow. How much stays?
4. Somebody stirs ten times as hard and gets a milk. Which two of the drops' properties have changed, and which one is now the trouble?
:::
