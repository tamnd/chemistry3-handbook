---
title: A fork after the pass
---

You know how two products come from one substance. There are two passes, the lower one wins, and the difference of the two heights gives the ratio (@def:cjg-kinetic-control). This section has one pass and two products.

## One pass, two valleys {#sec:dyn-one-pass}

::: figure fig:dyn-fork-in-the-road {fig=o3-13-fork-in-the-road width=1}
A model with invented numbers. All balls come from the left and cross the same pass. Behind it the floor of the valley rises in the middle to a ridge. The two valleys at the right are mirror images. The lines are 10 kJ/mol apart, and the heights count from the pass.
:::

Look along the middle line of @fig:dyn-fork-in-the-road. Just behind the pass this line is the bottom of a valley: a ball that leaves it a little rolls back to it. Further on the same line is the top of a ridge, and a ball that leaves it a little rolls away for good. Somewhere between them the ground across the line is flat. There the way has split, and no signpost stands there.

::: definition def:dyn-bifurcation (A fork behind the pass) {lean="none: a definition, with nothing to prove"}
At a **bifurcation of a reaction path** the way behind one pass splits into two valleys, with no second pass before them.
:::

A profile cannot show this. It has room for one line, so it draws one hill and one product (@fig:dyn-one-pass-two-products).

::: figure fig:dyn-one-pass-two-products {fig=o3-13-one-pass-two-products width=1}
Sketches without numbers. Left: two products with a pass each; the difference of the heights sets the ratio. Right: two products behind one pass. There is no difference of heights that you could put into the formula.
:::

Is there such a thing outside of our model? A ring with two double bonds and a ketene (a molecule with C=C=O) give two products, and both of them come out directly. A computer finds only *one* low pass for both [@ussing2006]. A review of the year 2008 calls such forks surprisingly common [@ess2008]. Of both papers we have read the summary, not the whole text.

::: law law:dyn-no-second-hill (No second hill decides) {lean="none: it follows from the meaning of a fork; the ratio itself needs the motion"}
If two products share the last pass, their ratio is not fixed by a difference of two passes. It is fixed by how the molecules come over the pass, and by the shape of the land behind it.
:::

The depth of the two valleys does not decide either, as long as nothing comes back out of them. The balls have chosen before they are down.

## Fifty balls {#sec:dyn-slant}

Let us answer the question of the beginning. Our program starts fifty balls on the pass of the model. They have the speeds and the small swings to the side that a warm crowd has at 25 °C. It follows each ball until it is far down in a valley.

::: figure fig:dyn-many-balls-at-the-fork {fig=o3-13-many-balls-at-the-fork width=1 interactive=slant-of-the-start}
A model: fifty starts from one pass, on one map. Left: the crowd comes straight, and 25 of 50 end in the left valley. Right: the crowd comes with a slant of 38 degrees to the left, and 39 of 50 end there. No height has changed.
:::

If the crowd comes straight over the pass, one half goes left and one half goes right. The land is a mirror image of itself, and so is the crowd. Each ball is decided by its small swing.

Now the crowd gets a slant. It still crosses the same pass, but on average it moves a little to the left while it does. Such a slant is nothing strange. On most maps the way up to the pass is not straight, and the balls keep the direction that they had. In a real molecule the two sides are seldom mirror images, and then the slant is there by itself.

::: example ex:dyn-fork (Eighty to twenty without a second hill)
*The question.* In our model the crowd comes with a slant of 38 degrees. What does this do to the ratio, and which difference of heights would do the same?

*The count.* We follow 400 balls, so that chance plays a smaller part. 319 of them end on the left, and that is 80 percent. The ratio is 80 : 20, or 4.

*The heights.* The pass is the same for all. The valleys are equally deep. The difference is 0 kJ/mol.

*If you had believed in two passes:* a ratio of 4 at 298 K needs $RT \ln 4 = 2.48 \times 1.386 = \qty{3.44}{kJ/mol}$. You would write this number into your notebook, and there is no such hill on the map.
:::

So the answer to the question of the beginning is the third one: *the way in which the balls come over the pass*. "One half and one half" is right only for a crowd without a slant. The height of the pass decides *how often* a ball comes over it. That is the rate, and it says nothing about left and right.

## What can be measured? {#sec:dyn-fork-tests}

You see products, and no map. How do you find out that a fork is behind them? Say first what each model forbids.

**Two passes.** The ratio is $\mathrm{e}^{\Delta/RT}$, with the difference $\Delta$ of the two heights. If the flask gets warmer, the ratio must come closer to 1, as long as both passes are equally wide.

**One pass and a fork.** There is no $\Delta$. In our model the shares hardly move (@fig:dyn-what-a-fork-does-to-temperature).

::: figure fig:dyn-what-a-fork-does-to-temperature {fig=o3-13-what-a-fork-does-to-temperature width=1}
Two models with invented numbers. Both give 80 percent of the left product at 25 °C. With two passes the share falls from 89 percent at 200 K to 70 percent at 500 K. With a fork and a slant of 38 degrees it stays between 79 and 80.
:::

This is a hint and no verdict. Two passes with the *same* height and different widths also give a ratio that does not move. And a real fork can have a slant that changes with the temperature. So you need a second witness.

The second witness is the isotope effect (@sec:eli-heavy). A heavy atom slows a molecule down on a pass if the bonds of this atom change there. With two passes each product has its own pass, and each product has its own effects. With a fork both products have the same pass, and the effects of the pass must be the same for both (@fig:dyn-isotope-map-with-a-fork).

::: figure fig:dyn-isotope-map-with-a-fork {fig=o3-13-isotope-map-with-a-fork width=1}
What the two models foretell for heavy atoms at two places of a molecule. The bond at place 1 is made on both ways. The bond at place 2 is made only on the way to product Q. The words are a rule of thumb and no measured values.
:::

But behind the pass there is a second choice, and heavy atoms can take part in it too. They move more slowly, and at a fork that is enough to lead more of them to one side. One case was computed with a fork that is a mirror image, for an alkene and a singlet oxygen molecule. An H and a D atom stand at equal places, and there is no hill for the one or the other. Still the H atom is taken more often than the D atom [@singleton2003]. The choice is not the only thing that happens behind a pass. For the ring and the ketene of @sec:dyn-one-pass the measured effects of carbon-13 did not fit the pass and its formula. The authors give another reason than the fork: some trajectories turn back *behind* the pass. With this, they say, the computed trajectories can bring their observations together [@ussing2006].

::: figure fig:dyn-check-hill-or-fork {fig=o3-13-check-hill-or-fork width=1}
For the questions. Four sketches of profiles, seen from above or from the side. P and Q are two products.
:::

::: check chk:dyn-fork
1. For which of the sketches in @fig:dyn-check-hill-or-fork can you compute the ratio P : Q from two heights?
2. In the model the crowd comes straight, and one valley is made deeper by 20 kJ/mol far behind the fork. What happens to the ratio?
3. A ratio is 70 : 30 at 0 °C and at 80 °C. Which model does this rule out, and which two are left?
4. Two products have the same isotope effects at all places. What does this agree with?
:::
