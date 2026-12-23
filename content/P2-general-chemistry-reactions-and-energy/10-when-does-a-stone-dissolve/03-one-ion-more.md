---
title: One ion more
---

In a laboratory a chemist shakes silver chloride with water and lets it settle. The water over the white solid is clear. Some of it goes into a clean glass. Now a pinch of table salt falls into it, and the clear water turns faintly cloudy.

Table salt dissolves well, so the cloud is not salt. The only other thing in the glass was silver chloride, and nobody added silver. Something that dissolves went in, and something else fell out.

## The product must stay {#sec:sto-common}

Look at the map again, now for silver and chloride. The glass was on the curve. The salt brings chloride, and only chloride, so the point moves straight to the right and leaves the curve. Now the product is too large. More ions come back to the solid than leave it, each silver ion with one chloride ion, and the point slides down at 45 degrees until it is on the curve again (@fig:sto-common-ion-slide).

::: figure fig:sto-common-ion-slide {fig=p2-10-common-ion-slide width=1}
Silver chloride after a pinch of salt. Both axes are in millionths of a mole in a litre. The added chloride moves the glass to the right, and the solid that falls brings it back to the curve, at a place with less silver.
:::

There the water holds more chloride than before, so it has to hold less silver. This is the [common-ion effect]{.idx}: an ion that a salt has in common with the water makes the salt less soluble.

::: derivation der:sto-common-ion (The solubility with one ion there already)
The water holds the concentration $x$ of chloride before any silver chloride dissolves. Then $s$ dissolves. The silver is $s$ and the chloride is $x + s$, both as pure numbers:
$$ s\,(x + s) = K_\mathrm{sp}. $$ {#eq:sto-common}
The positive solution is
$$ s = \frac{-x + \sqrt{x^2 + 4K_\mathrm{sp}}}{2}. $$
Test the ends. For $x = 0$ it gives $\sqrt{K_\mathrm{sp}}$, as before. When $x$ is much larger than $\sqrt{K_\mathrm{sp}}$, the little $s$ in the bracket does not count, and
$$ s \approx \frac{K_\mathrm{sp}}{x}. $$ {#eq:sto-excess}
This short formula is a little too large always, because it leaves $s$ out of the bracket.
:::

::: lean der:sto-common-ion
**A computer checked this.** Lean checked that the equation has one positive solution, the one that you see here. It also checked that more of the ion $x$ always means less of the salt, and that $K_\mathrm{sp}/x$ is always too large. It took as given that nothing else takes the ions away. The rest of this section shows where that goes wrong.
:::

::: example ex:sto-agcl-salt (Silver chloride in salt water)
Take $x = 1.0 \times 10^{-4}$, about 6 mg of table salt in a litre. Then
$$ s = \frac{\qty{1.8}{} \times 10^{-10}}{\qty{1.0}{} \times 10^{-4}} = \qty{1.8}{} \times 10^{-6}. $$
In pure water it was $1.3 \times 10^{-5}$. A trace of salt makes the silver seven times less.
:::

This settles a promise of Chapter 2. In @ex:sol-chalk there were 2.50 mmol of calcium left in 75 mL, so $x = 0.0333$. How much carbonate can stay beside it? With the constant of this chapter it is $3.3 \times 10^{-9}/0.0333 = 1.0 \times 10^{-7}$. The computer of Chapter 2 found $1.5 \times 10^{-7}$ with the older constant. An excess of one ion drives out the other, because the product must stay.

Chemists use it when a solid must not get lost. To wash a precipitate on a filter, take water that holds one of its ions already.

But do not trust @eq:sto-excess without end. It says that with enough salt the silver goes to nothing. @fig:sto-common-ion-curve has the computed curve up to the salt of the sea. At first the silver falls as the formula says. Then it falls less, then it turns round, and in salt water like that of the sea *more* silver is dissolved than in pure water. Something in that water takes silver ions away. @sec:sto-chloride finds it.

::: figure fig:sto-common-ion-curve {fig=p2-10-common-ion-curve width=0.95}
All the dissolved silver over silver chloride, against the chloride in the water. The dashed line is @eq:sto-excess. The full line has also what chloride does to a silver ion, computed with the constants of the U.S. Geological Survey [@ball1991].
:::

## Will it fall? {#sec:sto-will-it-fall}

Two clear liquids stand on the table. Before you pour them together you want to know: will it turn white? In Chapter 2 you had a table with "yes" and "no". Now you can ask how much.

Compute the product of the ions as if nothing had happened, right after the mixing. This is the reaction quotient $Q_\mathrm{r}$ of Chapter 5. Divide it by the constant:
$$ \Omega = \frac{Q_\mathrm{r}}{K_\mathrm{sp}}. $$ {#eq:sto-omega}
This [saturation ratio]{.idx} $\Omega$ says how many times too full the water is. @fig:sto-q-over-k shows how to read it.

::: figure fig:sto-q-over-k {fig=p2-10-q-over-k width=1}
The saturation ratio on a log axis. Below 1 the solid dissolves, at 1 it is at equilibrium, above 1 it can form. The points are liquids of this chapter, and the two rivers come in @lab:sto-rivers.
:::

::: example ex:sto-tap-test (One drop for the chloride in tap water)
A glass has 10 mL of tap water with 20 mg of chloride in a litre. One drop, 0.05 mL, of silver nitrate with \qty{0.10}{mol/L} falls in. Does it turn cloudy?

*The dilution.* The drop goes into 200 times its volume, so $[\ce{Ag+}] = 0.10 \times 0.05/10.05 = 5.0 \times 10^{-4}$. The chloride hardly changes: $0.020/35.45 = 5.6 \times 10^{-4}$.

*The quotient.* $Q_\mathrm{r} = 5.0 \times 10^{-4} \times 5.6 \times 10^{-4} = 2.8 \times 10^{-7}$, and
$$ \Omega = \frac{\qty{2.8}{} \times 10^{-7}}{\qty{1.8}{} \times 10^{-10}} = \qty{1.6}{} \times 10^{3}. $$
The water is too full by a factor of more than a thousand. It turns cloudy.
:::

Turn the question round, and you have the limit of the test. With this drop, $\Omega = 1$ needs $[\ce{Cl-}] = 1.8 \times 10^{-10}/5.0 \times 10^{-4} = 3.6 \times 10^{-7}$, or 0.013 mg in a litre. Below this nothing can fall. The eye needs more, because so little solid does not show, and a solid need not fall as soon as it can. So a cloud tells you that there is chloride. Clear water tells you only that there is little. Silver nitrate stains and burns the skin, so this test belongs in a laboratory.

## Who falls first? {#sec:sto-first}

A solution holds chloride and iodide, \qty{0.010}{mol/L} of each. Silver ions come in, drop by drop. Both salts of silver are hardly soluble. Do they fall together?

Each of them starts when its own $\Omega$ passes 1. For the iodide that is at $[\ce{Ag+}] = 8.5 \times 10^{-17}/0.010 = 8.5 \times 10^{-15}$. The chloride waits until $1.8 \times 10^{-10}/0.010 = 1.8 \times 10^{-8}$, two million times more. So yellow silver iodide falls first, and with each drop the iodide in the water becomes less.

What is left of the iodide when the first chloride falls? Then $[\ce{Ag+}] = 1.8 \times 10^{-8}$, and
$$ [\ce{I-}] = \frac{\qty{8.5}{} \times 10^{-17}}{\qty{1.8}{} \times 10^{-8}} = \qty{4.7}{} \times 10^{-9}. $$
Of the iodide, one part in two million is still in the water. The two have parted. @fig:sto-who-falls-first follows both ions.

::: figure fig:sto-who-falls-first {fig=p2-10-who-falls-first width=0.95}
Chloride and iodide in one glass, while the free silver grows. Each ion is flat until its salt begins to fall. Computed from the two solubility products, for solids that do not mix.
:::

This is called [selective precipitation]{.idx}, and laboratories sorted metals with it long before they had instruments. The condition in the caption matters. A real crystal of silver iodide that grows in such a glass can take a few chloride ions into itself.

## Too full, and nothing falls {#sec:sto-kidney}

Is the solid always there when $\Omega$ is above 1? Look at a liquid that each of us makes every day.

Most kidney stones are calcium oxalate, a salt that hardly dissolves. Doctors measured the ions in the urine of 24 hours for some thousands of people, with and without stones, and a program computed how many times too full it was for this salt. @fig:sto-kidney has the result [@prochaska2018].

::: figure fig:sto-kidney {fig=p2-10-kidney-stone width=1}
How many times too full of calcium oxalate the urine of 24 hours was, in three large studies. Each bar goes from the lower to the upper quarter of the people, and the line in it is the middle one [@prochaska2018, Table 2].
:::

People with stones have more. But look at the people *without* stones: the middle one of them is above 1 too, in all three groups. More than half of them walk around too full, and have no stone.

$\Omega$ says what can happen, and not when. To begin, a few ions must meet and hold on until they are a crystal, and this first crystal is the hard part. In a small crystal most ions sit at the surface, where they have few neighbours to hold them. So one more ion helps the crystal only when it is large enough already. This is a hill, like those of Chapter 7, and @fig:sto-first-crystal draws it. Water that is a little too full can wait in front of it for hours or years. A scratch in the glass or a grain of dust makes the hill lower, and a crystal that is there already takes it away.

::: figure fig:sto-first-crystal {fig=p2-10-first-crystal width=1}
The hill in front of the first crystal. A crystal that is smaller than the one at the top falls apart more easily than it grows. On a grain of dust some of the surface is saved, and the hill is low. A sketch of the idea: the curves have no numbers and belong to no salt.
:::

Above 1 a solid *can* form. Far above 1, as in the glass with the drop of silver nitrate, you do not wait long.

And below 1? There is no such waiting room on that side. In water with $\Omega$ below 1 no stone lasts for ever. To drink much is the plainest use of it: twice the water halves both ions, and the product falls to a quarter.

::: check chk:one-ion-more
1. You add sodium nitrate to a saturated solution of silver chloride, and not table salt. What do you expect?
2. Barium sulfate is in water with \qty{0.010}{mol/L} of sodium sulfate. How much barium is dissolved?
3. $\Omega$ of a water is 0.2 for calcite. A grain of calcite falls in. What happens? What happens in a water with $\Omega = 5$ that has no grain?
4. Twice the water takes $\Omega$ of calcium oxalate, $\ce{CaC2O4}$, to a quarter. What does it do for calcium fluoride, $\ce{CaF2}$?
:::
