---
title: Width, Mixture, Glass
---

So far a line had a place and a strength. It also has a width. And a real powder may hold two solids, or one that has no lines at all.

## Few planes, wide line {#sec:pdr-few-planes}

Why is a line sharp? Think of a grain with a thousand planes. Turn it a tiny bit away from the right angle. Each plane is now a tiny bit out of step with the next one, and nothing seems lost. But the errors add up. Somewhere deep in the grain there is a plane that is half a wave late, and it puts out the first one. The more planes a grain has, the sooner this happens. So large grains give sharp lines, and small grains give wide ones.

::: derivation der:pdr-width (How wide is a line of a small grain?) {lean="none: an estimate; the constant 0.9 is a number from a computer sum"}
Let the grain have the thickness $L$ at right angles to the planes. At the right angle the extra way over the whole grain is $2L\sin\theta$, a whole number of waves. Turn it until this way has changed by one wave. Then for each plane in the upper half there is one in the lower half that is late by half a wave more, and everything is put out:
$$ 2L\cos\theta\,\Delta\theta = \lambda \qquad\text{so}\qquad 2\Delta\theta = \frac{\lambda}{L\cos\theta}. $$
This is the angle from the top of the peak to its first zero, on the scale of $2\theta$. The width at half the height is a little smaller than this, by a factor of 0.89 for a grain with flat faces.
:::

::: law law:pdr-width (The rule of Scherrer) {evidence=lab:pdr-salt-and-potash lean="none: an estimate; the derivation is in the box before it"}
Small grains with the thickness $L$ give lines whose full width at half height, on the scale of $2\theta$ and in radians, is about
$$ \beta \approx \frac{\qty{0.9}{}\,\lambda}{L\cos\theta}. $$ {#eq:pdr-width}
The rule is an *estimate*. The number 0.9 depends on the shape of the grains.
:::

::: figure fig:pdr-width-and-grain {fig=m2-05-width-and-grain width=1}
The line 200 of salt for grains of three sizes, by @law:pdr-width. All three are drawn with one height. The arrow is the full width at half height for 20 nm.
:::

::: example ex:pdr-width (Grains of 20 nm)
How wide is the line of salt at 31.7° when the grains are 20 nm thick? Here $\theta = 15.85^\circ$ and $\cos\theta = 0.962$.
$$ \beta = \frac{\qty{0.9}{} \times \qty{0.15406}{}}{20 \times \qty{0.962}{}} = \qty{0.00721}{}\ \text{rad} = \qty{0.41}{}^\circ. $$
For 10 nm it is 0.83°, and for 100 nm it is 0.08°.
:::

Three warnings belong to this rule. Every instrument has a width of its own. If yours has 0.1°, then grains above 100 nm all look alike. Strain in the grains also widens lines, because some of them have a slightly larger edge than others. And the result is the thickness of a piece that scatters in step. A grain that you see in a microscope can be built of many such pieces.

## Two in one powder {#sec:pdr-two-in-one}

Mix salt with potassium chloride. What happens to the pattern? Each grain answers for itself, so the two patterns lie on top of each other. No new line appears, and none moves.

::: figure fig:pdr-two-in-one-powder {fig=m2-05-two-in-one-powder width=1}
A mixture and two cards. Each line of the mixture belongs to one of the cards. The curve is the sum of the two measured tables, so this mixture is made on paper.
:::

This is how most patterns are used in daily work. A laboratory has a file with a card for each solid, today in a computer. It compares the pattern with the cards. A solid is *in* the powder when all its strong lines are there, at their places. When lines are left over, a second card is needed.

Can you also read from it how much there is of each? Not from the heights directly. The strongest line of $\ce{CsI}$ is about five times as strong as that of $\ce{NaCl}$, for equal masses in the ray, because caesium and iodine have so many electrons. We computed this from the structure factors, and we left out how much each solid swallows. So a line that is twice as high does not mean twice as much. People measure mixtures with a known amount first, and then they compare.

And a card can be wrong. One old card for silver had three lines that no silver has. They came probably from a compound of silver and bismuth. The card said "bismuth rich" at first. When it was printed again in 1950, the edge of pure silver was added, and now it looked like a card for the pure metal [@swanson1953a]. With @sec:pdr-squares-that-add you can find such lines yourself: they do not fit into the row 3, 4, 8, 11, 12.

## A hump and no lines {#sec:pdr-a-hump}

Quartz and window glass are both made mostly of silicon and oxygen. Each silicon has four oxygens around it in both. Compare the patterns of quartz and of pure silica glass.

::: figure fig:pdr-glass-has-a-hump {fig=m2-05-glass-has-a-hump width=1}
Above, the pattern of quartz, computed by us from an open record [@cod9013321]. Below, a sketch of the pattern of silica glass. Only the place of its top is from a measurement, 411 pm, which we turned into an angle [@benmore2021].
:::

The glass has no lines. It has a hump. In a glass the near neighbours are in order and the far ones are not. No plane goes through the whole grain, so nothing can put out the waves beside the right angle. You can say it with the rule of Scherrer: a line that is about 8° wide would belong to pieces of 1 nm. For so few atoms the word "plane" has lost its sense.

A hump says two things. There is a favourite distance, and there is no repeat. It does *not* say that nothing is there.

## What a pattern cannot say {#sec:pdr-cannot-say}

::: figure fig:pdr-what-a-pattern-cannot-say {fig=m2-05-what-a-pattern-cannot-say width=1}
Four things that hide. A small part that is lost in the noise. Left or right. Light atoms beside heavy ones; here the area of a disc goes with the square of the electrons. A glass under the lines of a crystal. All four pictures are sketches.
:::

- *A trace.* The count is never smooth. A solid with a share of a tenth of a percent has lines that are lost in the noise.
- *The hand.* A crystal and its mirror image have the same distances and the same strengths in this kind of measurement.
- *Light atoms.* Hydrogen has one electron and iodine has 53. In the sum the hydrogen makes almost no difference.
- *A glass beside a crystal.* The sharp lines catch the eye, and the hump looks like a bad ground line.

"I see no line" is therefore a weak sentence. It says that no crystal of this solid is there in an amount that this measurement could see.

::: check chk:width-mixture-glass
Somebody shows you a pattern with sharp lines. All of them are on the card of salt. The sentence below says: "The sample is pure salt." Name three things that could be in the powder all the same.
:::
