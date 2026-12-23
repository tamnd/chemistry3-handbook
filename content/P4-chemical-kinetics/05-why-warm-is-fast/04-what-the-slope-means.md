---
title: What the slope means
---

You have a flask with a gas that falls apart, and your line says 50 kJ/mol. Point at one molecule in the flask. Does it have an activation energy of 50 kJ/mol?

It has *an* energy, and this energy changes each time it meets another molecule. Now it may be 1 kJ/mol, and later 9. It has no temperature, no line and no slope. The 50 came from many flasks at many temperatures, each with an endless crowd of molecules. So the number says something about crowds. What does it say?

::: figure fig:war-one-molecule {fig=p4-05-one-molecule-has-no-slope width=1}
Three things that are easy to mix up. An energy belongs to one molecule at one moment. A barrier belongs to one step, as a height on its path. An activation energy belongs to a sample, as a slope of measured constants.
:::

## Define what you measure {#sec:war-define}

We need a definition that does not depend on any picture of a hill. Take what you can measure, the change of $\ln k$ with the temperature, and give it a name.

::: definition def:war-measured-slope (The activation energy as a slope) {lean="none: a definition of a measured quantity"}
The **activation energy** of a reaction at the temperature $T$ is
$$ E_\mathrm{a} = RT^2\,\frac{\mathrm{d}\ln k}{\mathrm{d}T} = -R\,\frac{\mathrm{d}\ln k}{\mathrm{d}(1/T)}. $$ {#eq:war-measured-slope}
:::

If the line is straight, this is the $E_\mathrm{a}$ of @law:war-arrhenius, the same at every temperature. If it bends, @eq:war-measured-slope still works. It gives the slope of the tangent, and this slope has another value at another $T$. So from now on "the activation energy" needs a temperature beside it, as a speed needs a moment.

::: figure fig:war-slope-is-local {fig=p4-05-slope-is-local width=0.85}
A line that bends a little, and two tangents. The slope is 65 kJ/mol at 300 K and 73 at 400 K. Computed for $k \propto T^{10}\,\mathrm{e}^{-E_0/(RT)}$ with $E_0$ = 40 kJ/mol, an invented case with a strong bend.
:::

## Two means {#sec:war-two-means}

Now the question of this section. Sort the molecules of the sample by their energy. Those with the energy $E_i$ make up the share $p_i$ of all, and let each of them react with its own rate constant $\kappa_i$. For a lazy molecule $\kappa_i$ is zero, and for a rich one it is large. The constant that you measure is the mean over all of them:
$$ k = \sum_i p_i\,\kappa_i. $$ {#eq:war-mean-of-constants}

What does the temperature do here? In this picture it does nothing at all to a single molecule. A molecule with 60 kJ/mol does not know if the flask is warm. The temperature only sets how many molecules have 60 kJ/mol. The shares move, and the $\kappa_i$ stay.

::: law law:war-tolman (The activation energy is a difference of two means) {lean="none: a sum of exponentials, differentiated term by term; the assumption about the constants is stated and not proved"}
Let the shares follow $p_i \propto \mathrm{e}^{-E_i/(RT)}$, and let the $\kappa_i$ not change with the temperature. Then
$$ E_\mathrm{a} = \overline{E}_\text{react} - \overline{E}_\text{all}. $$ {#eq:war-tolman}

It is the mean energy of the molecules *that react*, minus the mean energy of *all* molecules.
:::

::: derivation der:war-tolman (Where the two means come from) {lean="none: a sum of exponentials, differentiated term by term"}
1. The shares add up to one, so $p_i = \mathrm{e}^{-E_i/(RT)}/q$ with $q = \sum_j \mathrm{e}^{-E_j/(RT)}$.
2. Take the logarithm and differentiate. The first part gives $E_i/(RT^2)$. For the second part, $\mathrm{d}\ln q/\mathrm{d}T = \sum_j p_j E_j/(RT^2)$, and this sum is the mean energy of all molecules. So
$$ \frac{\mathrm{d}\ln p_i}{\mathrm{d}T} = \frac{E_i - \overline{E}_\text{all}}{RT^2}. $$ {#eq:war-share-moves}
Shares of molecules richer than the mean grow, and the others shrink.
3. Differentiate $k = \sum p_i\kappa_i$ and divide by $k$:
$$ RT^2\,\frac{\mathrm{d}\ln k}{\mathrm{d}T} = \frac{\sum p_i\kappa_i\,(E_i - \overline{E}_\text{all})}{\sum p_i\kappa_i} = \frac{\sum p_i\kappa_i E_i}{\sum p_i\kappa_i} - \overline{E}_\text{all}. $$
4. In the last fraction each energy counts with $p_i\kappa_i$. This is how often molecules with this energy react. So the fraction is the mean energy of those that react.
:::

Richard Tolman wrote about this meaning in 1920 [@tolman1920], and the statement has his name. We have seen the title of his paper, and not the paper.

Try it on the simplest case. The energies are spread as in P2, with the density $\frac{1}{RT}\mathrm{e}^{-E/(RT)}$ (@eq:fas-energy-of-meetings). A molecule reacts if it has at least $E_0$ = 50 kJ/mol, and all of those react equally well.

- All molecules: the mean energy is $RT$, which is 2.5 kJ/mol at 25 °C.
- Those that react: they are the tail above 50. The tail of this curve has the same form as the whole curve, only moved. So their mean is $E_0 + RT$, or 52.5 kJ/mol.
- The difference is $E_0$: 50 kJ/mol.

::: figure fig:war-those-that-react {fig=p4-05-energies-of-those-that-react width=1}
All molecules, and those that react, each group drawn with the same area. The two means are 2.5 and 52.5 kJ/mol at 25 °C. In the sample the second group is one in $6 \times 10^8$. The axis is cut between 20 and 45.
:::

This is a surprise to many people. The mean molecule that reacts does *not* have 50 kJ/mol. It has more. The slope is 50 because the crowd has something too, and the slope measures the *distance* between the two.

::: figure fig:war-distance {fig=p4-05-distance-of-two-means width=0.85}
Both means against the temperature. They rise together, so their distance stays at 50 kJ/mol. In this model the line of Arrhenius is straight.
:::

::: figure fig:war-move-the-crowd {fig=p4-05-move-the-crowd width=1 interactive=move-the-crowd}
Warm the gas. The curve gets broader, and both means move to the right. Look at the distance between them, and at the share that is ready.
:::

## When the meetings count too {#sec:war-root-of-t}

In a real gas the meetings also get a little more frequent, with $\sqrt{T}$. Does the slope see it?

::: example ex:war-root-of-t (A factor of the root of T)
Let $k = B\sqrt{T}\,\mathrm{e}^{-E_0/(RT)}$. What is $E_\mathrm{a}$, and would the five points of 1921 show the root?

$\ln k = \ln B + \tfrac12 \ln T - E_0/(RT)$. By @eq:war-measured-slope,
$$ E_\mathrm{a} = RT^2\left(\frac{1}{2T} + \frac{E_0}{RT^2}\right) = E_0 + \tfrac12 RT. $$ {#eq:war-root-of-t}
At 25 °C $\tfrac12RT$ is 1.2 kJ/mol, and in the middle of the range of 1921 it is 1.3.

*The five points.* Fit both forms. The plain line gives $E_\mathrm{a}$ = 103.6. With the root in front, the same points give $E_0$ = 102.3 kJ/mol. The two curves differ nowhere between 25 and 65 °C by more than about 0.05 percent, and the points scatter by 4 percent.
:::

::: figure fig:war-root {fig=p4-05-root-of-t width=0.85}
The two forms, fitted to the same points, and divided one by the other. The scale of the axis is a tenth of a percent. The scatter of the measured points would be forty times the height of this picture.
:::

Nobody can see the root in such data. So the data do not tell you if 103.6 or 102.3 is "the height of the hill". And they do not have to. $E_\mathrm{a}$ is what you measured. $E_0$ belongs to a model, and another model gives another $E_0$ from the same points. The differences are of the size of $RT$, some 1 to 5 kJ/mol. For a fast estimate they do not matter. When you compare a measured slope with a computed barrier, they do.

::: pitfall pit:war-top-of-the-hill (The slope is not the top of a hill)
"The activation energy is the least energy that a molecule needs." This sentence stands in many texts, and for a first year it is good enough. It fails in three ways. A slope is a mean over a crowd and not a limit for one molecule. It differs from the height of a barrier by a few kJ/mol. And if several steps work together, it need not be near the height of *any* barrier. The next section has slopes that are smaller than zero, and no hill is lower than its own foot.
:::

::: check chk:what-the-slope-means
1. A flask has a measured slope of 80 kJ/mol at 300 K. All molecules have the mean energy of 10 kJ/mol. What is the mean energy of the molecules that react?
2. You warm the flask by ten degrees. What happens to a molecule that has 60 kJ/mol at this moment? What happens to the number of such molecules?
3. In a reaction, every molecule reacts equally well, rich or poor. What is its activation energy?
4. Which of the sentences in @fig:war-check-means are right?
:::

::: figure fig:war-check-means {fig=p4-05-check-what-it-means width=1}
For the check question 4. Three sentences about the activation energy.
:::
