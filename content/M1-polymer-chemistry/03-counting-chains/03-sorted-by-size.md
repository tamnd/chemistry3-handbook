---
title: Sorted by Size
---

An average is one number for a crowd. It would be nicer to see the crowd itself. So let us line up the chains by their size, and look who stands where.

## The large ones come first {#sec:avg-large-ones-first}

Take a tube and fill it with small beads of a gel. The beads are full of holes of many sizes. A liquid runs slowly through the tube, round the beads. Now put a drop of a solution of chains on top. What happens to them?

In a good solvent a chain is no straight rod. It is a loose coil, as if somebody had dropped a thread. A long chain makes a wide coil, a short chain a small one (@fig:avg-bead).

::: figure fig:avg-bead {fig=m1-03-bead-with-holes width=1}
One bead of the gel, cut open. The small coil finds many holes that it can enter. The large coil fits into none and is carried past. Drawn, not to scale.
:::

A coil wanders about without a plan. When it meets a hole that is wide enough, it may wander in. The liquid inside the hole stands still, and so the coil rests there until it happens to wander out. A small coil makes many such visits, and it comes out of the tube late. A coil that is too large for any hole stays in the stream and comes out first (@fig:avg-column).

::: figure fig:avg-column {fig=m1-03-column-in-four-moments width=1}
Four moments of one run. Two sorts of coils start together. The large ones leave first, because they have no holes to rest in. Drawn.
:::

This surprises most people. In a sieve the small ones fall through and the big ones stay behind. In a crowd at the door the slim ones slip out first. Here it is the other way round, because the small ones are not stopped by anything. They just have more places to visit. If you know the thin layer of @sec:tlc-on-the-strip, then you see a second difference. There a substance is late because it *sticks* to the layer. Here nobody sticks. If a chain sticks to the gel, the method has failed.

::: definition def:avg-sec (Size-exclusion chromatography) {lean="none: a method and no statement"}
**Size-exclusion chromatography** sorts dissolved molecules by the space that they fill. They run through a column of beads with holes. The larger the molecule, the fewer holes can take it in, and the earlier it leaves. When the beads are a gel and the solvent is an organic one, the method is also called *gel permeation chromatography*, GPC.
:::

Try it one step at a time in @fig:avg-sort. Before each step say which colour will be ahead.

::: figure fig:avg-sort {fig=m1-03-sort-the-crowd interactive=sort-the-crowd width=1}
Chains of three lengths on their way through a column, step by step. At each step a chain may rest in a hole, and the small ones rest most often. The way of each chain is drawn by lot by a program.
:::

The idea came from a hospital. In 1955 Grant Lathe and Colin Ruthven in London sorted large and small molecules on grains of swollen starch. In 1959 Jerker Porath and Per Flodin brought in gels of dextran, a polymer of sugar. For plastics one needs a gel that bears an organic solvent. J. C. Moore had it in 1964: beads of polystyrene, tied into a net [@wikipediasec2026]. Before that, Ross and Frolen write, the sorting of a polymer was "a tedious, time-consuming task" [@ross1972]. People split a sample into many fractions and measured each one with the methods of @sec:avg-one-push and @sec:avg-light. With the gel one sample took less than a day.

## From the clock to the mass {#sec:avg-calibration}

At the end of the column a detector watches the liquid. It sees how much polymer passes at each moment. So the paper on the recorder shows a hill: at the left the first and largest chains, at the right the last and smallest.

But the axis under the hill is a *volume*. It says how much liquid has left the column since the start. The old instrument had a small siphon at its end that filled and emptied itself, 5 mL each time, and each emptying made a mark on the paper. So the people of 1972 spoke of *counts*. "Count 34" means that 170 mL had passed.

Which chain leaves at count 34? No theory tells you with enough trust. You must send chains whose mass you know, and look when they come. This is the calibration of @sec:cal-where in another dress (@fig:avg-calibration).

::: figure fig:avg-calibration {fig=m1-03-calibration-curve width=1}
The calibration of 1972: the line that Ross and Frolen give, drawn from their three constants. The marks on it stand at the masses of the eleven substances that fixed it. The paper shows the measured points only in a picture, so their small distances from the line are not drawn here.
:::

Ross and Frolen used eleven substances. Two were pure hydrocarbons with 36 and with 94 carbon atoms, and here the molar mass is simply counted from the formula: 506 and 1320 g/mol. Nine were narrow fractions of polyethylene. Their masses came from the osmotic pressure and from the light, one method beside the other. Through all of this they laid the curve

$$ \log M = \qty{7.4}{} + \qty{0.106}{}\,v - \qty{0.0051}{}\,v^2 , $$ {#eq:avg-calibration}

with $v$ in counts and $M$ in g/mol [@ross1972].

::: example ex:avg-count-to-mass (Two counts)
*Count 34.* $\log M = 7.4 + 3.604 - 5.896 = 5.108$, so $M$ is $10^{5.108}$, about 128,000 g/mol.

*Count 40.* $\log M = 7.4 + 4.24 - 8.16 = 3.48$, so $M$ is about 3020 g/mol.

Six counts, 30 mL of liquid, and the mass has fallen by a factor of 42.
:::

The curve is steep, and this has a price. Near count 36 one count more divides the mass by 1.85. So an error of a tenth of a count, half a millilitre, changes the mass by 6 percent. All the skill of the method sits in a pump that runs evenly and in a column that does not change. Ross and Frolen report that their curve stayed the same through about a year of running. Only after each start the columns needed two days to calm down.

What about a chain that comes at count 28, before every known substance? You could put 28 into @eq:avg-calibration, and out comes a number. But nobody has tested the curve there. The first known chains, with 688,000 g/mol, come near count 31. Left of them the curve is a hope and no measurement (@fig:avg-outside). The same is true on the right of count 42.

::: figure fig:avg-outside {fig=m1-03-outside-the-calibration width=1}
Between the known substances the line is a bridge. Outside them it hangs in the air. Computed from the same three constants.
:::

## Size is not mass {#sec:avg-size-not-mass}

There is a trap in the name of the method. It sorts by *size*. We want the *mass*. For chains of one kind the two go together, because a longer thread makes a wider coil. But take two chains with the same mass, one straight and one with many branches (@fig:avg-size-not-mass). The branched one is more compact, like a bush beside a vine. It finds more holes, it comes later, and the calibration of the straight chains reads it as *lighter* than it is.

::: figure fig:avg-size-not-mass {fig=m1-03-size-not-mass width=1}
Two chains with the same number of units. The branched one fills less space, and so it leaves the column later. Drawn.
:::

The same trap waits if you calibrate with polystyrene and then send polyethylene. Equal mass does not mean equal coil. This is why Ross and Frolen went to the trouble of making fractions of polyethylene. And this is why a good report always says what the column was calibrated with. If a paper gives you a molar mass from a gel and does not say this, you may ask.

Is the hill itself honest? Not fully. If you send chains that are all alike, they do not leave in one drop. Some have made a few more visits than others, so even they give a narrow hill. Each measured hill is therefore a little wider than the crowd. Ross and Frolen looked at this too. Their fractions were much narrower than the sample, and they judged that they could leave it out.

Why the coils grow with their length as they do, and how one computes the holes, belongs to Volume M4.

::: check chk:avg-who-comes-first
@fig:avg-check-first shows a hill with two tops.

1. Which top belongs to the longer chains?
2. How many times heavier are they than the others? Use @eq:avg-calibration.
3. The first top is lower. Does this mean that there are fewer long chains than short ones, or less mass in them, or both?
:::

::: figure fig:avg-check-first {fig=m1-03-check-who-comes-first width=1}
What the detector drew. The sample is invented, and the axis is that of the old instrument.
:::
