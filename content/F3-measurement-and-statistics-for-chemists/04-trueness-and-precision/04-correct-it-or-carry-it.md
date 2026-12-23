---
title: Correct it or carry it
---

You have found the coin. It adds 7.5 g to each display. What do you do now? You could lift the card and take the coin away, and that is best. If you cannot, subtract 7.5 g from each display from now on. The apple that showed 157.5 g has a mass of 150.0 g.

That is a [correction]{.idx}: the bias with the opposite sign. It sounds so simple that one may ask why this section is needed. But a correction is a measured number too, so it has its own doubt. And there are biases that you know of without knowing their size. Let us take a case that sits on every balance of the world.

## The air holds it up {#sec:tru-air}

A stone feels lighter under water, because the water carries a part of its weight. Air does the same, only far less. A body of 1 litre has to push 1 litre of air out of its place. This air weighs about 1.2 g, and by so much the body seems lighter.

So a litre of water on a scale should show 1.2 g too little? Nearly. The scale has been set with a steel weight, and the air holds up the steel too. But a kilogram of steel takes only an eighth of a litre (@fig:tru-air-holds-up).

::: figure fig:tru-air-holds-up {fig=f3-04-air-holds-up width=0.9}
One kilogram of water and one kilogram of steel. Each is held up by the weight of the air whose place it takes. The two cubes are drawn to the same scale, and the arrows are not.
:::

::: derivation der:tru-air (What the balance shows, and what is there) {lean="none: one equation solved for the mass"}
A body has the mass $m$ and the density $\rho$. The balance shows $D$. The air has the density $\rho_\mathrm{air}$ and the steel of the weights $\rho_\mathrm{steel}$.

1. The body takes the volume $m/\rho$. So it pushes away air of the mass $m\,\rho_\mathrm{air}/\rho$, and the pan feels only $m\,(1 - \rho_\mathrm{air}/\rho)$.
2. The display $D$ means: the pan feels the same as under a steel weight of the mass $D$. A steel weight is held up too, and the pan feels $D\,(1 - \rho_\mathrm{air}/\rho_\mathrm{steel})$.
3. Both are equal, and we solve for the mass:
$$ m = D\,\frac{1 - \rho_\mathrm{air}/\rho_\mathrm{steel}}{1 - \rho_\mathrm{air}/\rho}. $$ {#eq:tru-air}
:::

If the body is made of steel, the fraction is 1 and the display is right. @fig:tru-air-correction has the other cases. Light things show too little, and gold shows a little too much.

::: figure fig:tru-air-correction {fig=f3-04-air-correction width=0.85}
What you must add to a display of 100 g, in milligrams, for bodies of different density. The air has 1.2 kg/m³. The density axis is logarithmic.
:::

::: example ex:tru-air (An oil on a good balance)
A balance shows \qty{50.000}{g} for an oil with the density \qty{910}{kg/m^3}. How much oil is it?
$$ m = \qty{50.000}{g} \cdot \frac{1 - \qty{1.2}{}/8000}{1 - \qty{1.2}{}/910} = \qty{50.059}{g}. $$
The balance shows 59 mg too little. Its last digit is 1 mg, so the bias is 59 times as large as the smallest step that it can show, and no repeating will ever show it.
:::

A second way to the same number: the oil takes 55.0 mL, and that is 66 mg of air. The steel takes 6.25 mL, and that is 7.5 mg of air. The difference is about 59 mg.

On a kitchen scale you may forget all this, for 0.06 g is far below its last digit. In a laboratory it depends on the question, and F2, Chapter 4 has more about balances and the air. Lord Rayleigh could not forget it. To find the volume of his globe he weighed the water that fills it, 1833.99 g, and for the air he added 2.31 g [@rayleigh1893]. Without this step the volume would have been wrong by 0.13 percent.

## The doubt that stays {#sec:tru-doubt-of-correction}

We put in 1.2 kg/m³ for the air. Is that right for your room today? When the air is warm or the barometer is low, it may be 1.15, and on a cold day with a high barometer 1.25. Say that we know it to $\pm 0.02$ in our room. Then the correction of 59 mg is known to $\pm 1$ mg.

This is what a correction does. It takes the 59 mg away and leaves 1 mg of doubt. @fig:tru-correct-or-carry shows the difference for the oil.

::: figure fig:tru-correct-or-carry {fig=f3-04-correct-or-carry width=0.9}
Three ways to report the oil. The dashed line is its mass. The first report has a short bar and is wrong. The second one admits that it may be wrong by 59 mg. The third has the correction and its doubt.
:::

The second way is honest, but it wastes what you know. The international guide to uncertainty asks for the third [@jcgm2008, 3.2.3 and 3.2.4]: correct for each effect that you know and that matters, and take the doubt of the correction into the uncertainty.

So write down both, the display and the correction. A report that gives only the end result leaves an ugly question open. Has the air been taken into account, or not yet? If two people correct the same thing one after the other, the bias is back, with the other sign.

## When you cannot correct {#sec:tru-cannot-correct}

Go back to the label of the rod. The second round is lower than the first by 0.0022 percent. Can we correct for that, and add 0.0022 to each result of the second round?

For the comparison of the spots, yes. There we need only that both rounds are brought to the same level, and it does not matter which level that is. But for the label it matters. We do not know which round is right. We could equally well take 0.0022 from the first round. A correction needs a known value or a known cause, and here we have neither.

What we do know is this. If one of the rounds is right, then the mean of all 100 results, 0.0678 percent, is wrong by half of the shift, 0.0011 percent. This goes into the uncertainty of the label (@fig:tru-label-of-the-rod). It is nearly four times the 0.0003 percent that the scatter gave us in Chapter 3. The scatter told us how well the mean of these 100 readings is known. It said nothing about the magnesium in the rod.

::: figure fig:tru-label-of-the-rod {fig=f3-04-label-of-the-rod width=0.85}
The label of the rod. Above are the means of the two rounds. In the middle is the mean of all with the uncertainty from the scatter: neither of the two rounds fits it. Below is the same mean with half of the shift.
:::

Is 0.0011 percent enough? If both rounds are wrong in the same direction, it is not, and these 100 results cannot tell. How to turn such a guess into a number that you can add to the scatter is the subject of Chapter 5.

One more warning. A result that does not please you is no reason for a correction. If the laboratory next door finds 0.070 percent, you may search for a bias in your work, and also in theirs. You find it with a test, and not by moving your number until it fits.

## Best of all, let it cancel {#sec:tru-cancel}

A bias that you never let in needs no correction. Think of the weighings of the gas once more. A globe of nearly 2 litres pushes 2.2 g of air away, and the gas in it has a mass of about 2.3 g. So the push of the air is as large as the thing itself. And it is never the same for long. When the barometer rises by 1 percent, the push grows by 22 mg. Rayleigh was after tenths of a milligram.

Should he measure the pressure, the temperature and the dampness of the air each day, and correct? He did it in another way, which he had from Regnault. On the other arm of the balance he hung a second globe with the same outer volume [@rayleigh1893]. He called it the dummy (@fig:tru-dummy-globe).

::: figure fig:tru-dummy-globe {fig=f3-04-dummy-globe width=0.8}
Two globes of the same outer volume on one balance. The air holds both up equally, on a day with a high barometer and on a day with a low one. What is left is the gas in the left globe.
:::

Now the air pushes on both sides, and it may change from day to day. No number for the density of the air appears in the result. He even wiped both globes before each weighing, so that neither of them could get slowly heavier in the course of the weeks.

You have met this idea several times now. The blank goes through the same work as the sample. Ball A is weighed before and after ball B. Each spot of the rod is in each round. The fault may stay unknown, as long as it is the same on both sides of a difference.

So here is the order in which to deal with a bias. Take the cause away if you can. If not, arrange the work so that the bias cancels. If that is not possible, measure it, correct, and keep the doubt of the correction. And if you know only that there may be one, say so with a wider uncertainty.

::: check chk:correct-it-or-carry-it
1. A thermometer shows 0.6 °C in melting ice and 100.2 °C in steam that should have 100.0 °C. It shows 50.4 °C in a bath. What would you report, and what do you assume?
2. A balance is set with steel weights. You weigh a piece of steel, a cork and a gold ring. For which of the three does the display need no correction for the air, and for which is it too high?
3. You weigh an empty flask, fill it with 20 g of oil and weigh it again. Does the air under the flask itself matter?
4. A student finds 9.2 percent of fat in a cheese whose label says 10 percent. She adds 0.8 to all later results. What is wrong with this?
:::
