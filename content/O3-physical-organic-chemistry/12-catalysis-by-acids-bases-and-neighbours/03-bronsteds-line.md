---
title: Brønsted's Line
---

A stronger acid gives its proton away more easily. So it should also be the better helper. But how much better? If one acid is a thousand times as strong as another, does it work a thousand times as fast?

Almost never. It works thirty times as fast, or a hundred times. In this section you learn to read a place on the pass from this number, and then you learn four reasons to mistrust it.

## Five acids on one line {#sec:nbr-five-acids}

Take the lower reaction of @fig:nbr-two-mechanisms, where the proton goes to carbon in the slow step. Do the buffer test with one acid and you have one constant $k_\mathrm{HA}$. Do it with five acids, and you can draw them against their strength.

::: figure fig:nbr-bronsted-line {fig=o3-12-bronsted-line width=1}
Three compounds and five acids in water at 25 °C. Up: the logarithm of the constant $k_\mathrm{HA}$. To the right: the p$K_\mathrm{a}$ of the acid, so strong acids are on the left. The compounds are α-methoxystyrene and two of its relatives with a guest on the ring, opposite the double bond. Open points: $\ce{H3O+}$, which the lines leave out. Data: Table 1 of [@richard2007].
:::

The five acids of @fig:nbr-bronsted-line are, from right to left, ethanoic acid and four relatives of it with one or two electron-poor guests. Each of them has its own warning. Chloroethanoic acid is poisonous when it is swallowed, breathed in or gets on the skin, and it burns. Dichloroethanoic acid burns too and is poisonous through the skin, and cyanoethanoic acid burns. The fifth, methoxyethanoic acid, burns and may harm fertility or an unborn child [@pubchem2026]. We need nothing of them but ten numbers in a table.

::: law law:nbr-bronsted (Brønsted relation) {lean="none: a regularity of measurements, not a theorem"}
For one reaction with a family of similar acids, at one temperature, the points lie near a straight line, the **Brønsted relation**:
$$ \lg k_\mathrm{HA} = -\alpha\,\mathrm{p}K_\mathrm{a} + C. $$ {#eq:nbr-bronsted}
For bases that take a proton, the line goes up with the p$K_\mathrm{a}$ of the acid that they turn into: $\lg k_\mathrm{B} = \beta\,\mathrm{p}K_\mathrm{a} + C'$.
:::

You know this kind of law. It is Hammett's equation with another ruler (@law:ham-equation). Both compare a rate with an *equilibrium*. Here the equilibrium is the loss of the proton to water.

For the plain compound the slope is $\alpha = 0.74 \pm 0.03$ from five points. With the methoxy guest it is $0.67 \pm 0.04$, and with the nitro guest $0.78 \pm 0.03$.

::: example ex:nbr-alpha (What a slope is worth)
*From strength to rate.* An acid has a p$K_\mathrm{a}$ that is 3 units lower, and $\alpha$ is 0.5. Then $\lg k$ grows by $0.5 \times 3 = 1.5$, and the rate constant by $10^{1.5} = 32$. The acid is a thousand times as strong and helps 32 times as well.

*A forecast.* An acid that nobody has tried has p$K_\mathrm{a}$ 3.0. What will it do to plain α-methoxystyrene? The line has $\alpha = 0.739$ and $C = 2.488$. So $\lg k_\mathrm{HA} = 2.488 - 0.739 \times 3.0 = 0.271$, and $k_\mathrm{HA}$ is about 1.9 L/(mol s).

*How good is it?* The five points lie within about 25 percent of their line. So say "between 1.4 and 2.4", and do not write 1.87.
:::

## A place on the way {#sec:nbr-alpha-place}

Why is $\alpha$ between 0 and 1? Think of the energy. Take a stronger acid, and the *end* of the road, where the proton is over, goes down by some amount. The start stays where it was. The pass lies somewhere between, and it feels a share of the change. If the proton is hardly on its way at the pass, the pass feels almost nothing. If the proton is nearly over, the pass feels almost all of it. The share is $\alpha$.

::: figure fig:nbr-alpha-place {fig=o3-12-alpha-as-a-place width=1}
Three model passes. The end of the road goes down by 10 kJ/mol, and the pass goes down by a third, a half and two thirds of it. Above each hill you see where the proton stands on its way from the acid A to the carbon atom.
:::

So a slope of 0.74 is read as "at the pass the proton is about three quarters over". In @fig:nbr-alpha-place you see what that means and what is only a picture. The numbers 1/3, 1/2 and 2/3 are shares of an *energy*. That they are also shares of a *distance* is a belief. Richard and Williams write this in plain words: how the two hang together is not known, and people assume that they grow in step.

::: figure fig:nbr-alpha-three {fig=o3-12-alpha-zero-half-one width=1}
Three model lines with the slopes 0, 0.5 and 1. Under each one stands what the rate does when the acid gets a hundred times as strong.
:::

The two ends of @fig:nbr-alpha-three are odd. With $\alpha = 0$ each acid is as good as any other. With $\alpha = 1$ something else happens. The strongest acid that can live in water is $\ce{H3O+}$. When the constants grow as fast as the strengths, $\ce{H3O+}$ beats all the others together, although there is so little of it. Your four flasks then show a flat line. You will derive this in @exr:nbr-slope-one. So a *general* catalysis with a slope near 1 looks *specific*. The buffer test does not see the difference.

Now look at the three slopes of the data again. The compound with the nitro guest is the slowest one, and it has the largest slope. The one with the methoxy guest is the fastest, with the smallest slope. You have met this rule in Chapter 6: when the step gets harder, the pass moves toward its end (@law:tsx-along-and-across). The three slopes agree with it. But look at their errors, $\pm 0.03$ and $\pm 0.04$. The two outer ones differ by a little more than two errors, and that is not much for a big sentence.

## Two things at once {#sec:nbr-map}

Often a proton comes while another bond breaks. Then one number is not enough, and you need the map with two directions (@def:tsx-more-o-ferrall-jencks).

::: figure fig:nbr-proton-map {fig=o3-12-proton-on-the-map width=1}
A model map. To the right the proton goes from the acid to an oxygen atom. Upward the bond between this oxygen atom and carbon breaks. The road goes from the lower left corner to the upper right one. A stronger acid pulls the whole right side down, and the pass moves from the full point to the open one.
:::

In @fig:nbr-proton-map the pass moves in two ways at once. *Along* the road it goes back toward the start, for the whole step has become easier. *Across* the road it slides down toward the corner at the lower right, where the proton is over and the bond is still whole. In the upward direction the two shifts add. So with a stronger acid the bond is less broken at the pass. In the direction of the proton they work against each other, and it can happen that $\alpha$ hardly moves at all.

::: figure fig:nbr-move-acid {fig=o3-12-move-the-acid width=1 interactive=move-the-acid}
The map with three acids, weak, middle and strong. In the reader you change the acid by yourself and read both places at the pass. The map is a model with a round pass, and nothing in it was measured.
:::

## Count the protons {#sec:nbr-count}

A small matter first, and then three large ones. Some acids have two protons to give that are equal. Such an acid is hit twice as often, and nobody would call it cleverer for that. Its base, on the other hand, can have several places that take the proton back. Before you compare, you divide by these numbers.

::: figure fig:nbr-count-protons {fig=o3-12-count-the-protons width=1}
Four acids with their equal protons, $p$, and the equal places of the base, $q$. The last two columns say what is drawn instead of $\lg k_\mathrm{HA}$ and instead of p$K_\mathrm{a}$. R stands for a chain that does nothing.
:::

The five acids of @fig:nbr-bronsted-line all have one proton to give and two oxygen atoms in the base. The correction is the same for all five. It moves the line and leaves the slope as it is. That is one reason to choose them. $\ce{H3O+}$ has three protons and only one place. It also has a charge, which the others do not have, and other company in the water. With a p$K_\mathrm{a}$ of −1.74 it lies 40 to 70 times below the three lines. So nobody should put it into the fit to make the row longer.

## Three warnings {#sec:nbr-alpha-warnings}

*The line can bend.* When a proton goes from one oxygen atom to another, the hop is often fast, and the slow part is the meeting. Nothing goes faster than meeting (@def:cro-diffusion-limit).

::: figure fig:nbr-bend-at-limit {fig=o3-12-line-that-bends-at-the-limit width=1}
A model line that runs into the speed of meeting. For weak acids the slope is 0.7. For strong acids each meeting is a success, and the slope goes to 0. Here the slope says nothing about the place of the proton.
:::

So a slope near 0 in @fig:nbr-bend-at-limit does not mean "a pass right at the start". It can mean "no pass for the proton at all". You know the question from Chapter 7: when a line bends, ask whether another *step* has become the slow one (@law:ham-bends).

*The slope can lie outside.* There is a family of carbon acids with a nitro group whose slope against hydroxide ion is *negative*: of two such acids the stronger one loses its proton more slowly [@kresge1974]. No place on a road is less than zero. In these molecules the electrons move to their new places late, long after the proton has gone. So the pass does not feel what the end feels. What $\alpha$ measures is a share of energy. The place is our reading of it.

*The family can be mixed.* Take acids of different kinds together, some with a charge and some without, and you get a cloud. With luck the cloud has a slope, and it means nothing.

After all this you may ask what $\alpha$ is still good for. It is good for a forecast inside the family. It is good for a comparison, because a change of $\alpha$ says more than its value. And it rules out something: a slope of 0.74 with a clean line rules out that the proton is only a guest who sits there before the slow step, and that nothing else helps. The twin of Section 2, a proton before and a base during the slow step, also gives a slope between 0 and 1.

## Before you go on {#sec:nbr-check-three}

::: figure fig:nbr-check-bronsted {fig=o3-12-check-slope-of-bronsted width=1}
Two model reactions, each with six acids.
:::

::: check chk:nbr-bronsted
1. Read the two slopes of @fig:nbr-check-bronsted. In which reaction is the proton farther over at the pass, if you believe the usual reading?
2. In one of the two, one point lies far below the line. Which question do you ask first about this acid?
3. A new acid has p$K_\mathrm{a}$ 12. All six acids lie between 2 and 7. Would you give a number for it?
4. A friend finds $\alpha = 0.02$ and says: "The proton has not started to move." Give him a second explanation.
:::
