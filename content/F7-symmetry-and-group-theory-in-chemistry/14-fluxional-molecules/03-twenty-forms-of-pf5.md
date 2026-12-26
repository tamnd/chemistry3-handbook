---
title: Twenty forms of phosphorus pentafluoride
---

Back to the five fluorine atoms. The magnet finds one kind. So each atom must be now on the axis and now in the triangle. How does an atom come from the one place to the other? The first idea of most people is that an atom goes away, and comes back at another place. The spectrum of this chapter's first figure speaks against it, and you can read this from one small thing.

The one signal of $\ce{PF5}$ is not one line. It is split into two, and the phosphorus atom does it (@fig:flx-opening). Each phosphorus atom is a small magnet that points either with the big magnet or against it, and the fluorine atoms bound to it feel this. If an atom left its phosphorus and went to another one, it would feel now this and now that, and the two lines would become one, by the rule of @prop:flx-shutter. They stay two. **The fluorine atoms change their places without leaving their phosphorus atom.**

## The way of Berry {#sec:flx-berry}

In 1960 R. Stephen Berry proposed how this can go [@berry1960]. No bond breaks. Two angles do all the work.

Choose one atom of the triangle. It will stay where it is, and we call it the *pivot*. Let it point at you. Now four atoms are left, two on the axis and two in the triangle, and the two pairs stand crosswise.

- The two atoms on the axis have an angle of 180° between them. Bend them away from you, until the angle is 120°.
- The two atoms in the triangle have an angle of 120° between them. Spread them at the same time, until the angle is 180°.

Look again. There is a straight axis, and there is a triangle. You see the old shape, but it is lying on its side. *The two atoms of the axis are now in the triangle, and two atoms of the triangle are now on the axis.*

::: figure fig:flx-two-places {fig=f7-14-two-places-in-pf5 width=1 interactive=two-places-in-pf5}
The shape at rest. Two atoms stand on the axis, and three stand in the triangle.
:::

::: figure fig:flx-berry {fig=f7-14-way-of-berry width=1 interactive=way-of-berry}
The way of Berry. Atom 3 is the pivot. The angle between 1 and 2 closes from 180° to 120°, and the angle between 4 and 5 opens from 120° to 180°.
:::

Halfway both angles are 150°. Then the four atoms cannot be told apart, and the shape is a pyramid on a square, with the pivot at its top. Its group is $\mathrm{C_{4v}}$. This is the highest point of the way. A calculation puts it only about 15 kJ/mol above the shape at rest [@cass2005]. Each of the four bonds makes an angle of 105° with the bond at the top (@fig:flx-halfway).

::: figure fig:flx-halfway {fig=f7-14-halfway-is-a-pyramid width=1 interactive=halfway-is-a-pyramid}
Halfway. The turn by 90° belongs to this shape, and it does not belong to the shapes at the two ends of the way.
:::

There is a reason why this way is cheap. The atoms move little. Each of the four turns by only 30° about the phosphorus atom, and no two of them have to pass each other.

## How many forms are there? {#sec:flx-count}

Give the five atoms the numbers 1 to 5. Now you can tell apart what the magnet cannot. Did you write down a number at the beginning of the chapter?

::: derivation der:flx-count-of-forms (Counting forms) {lean="none: the lean role ties it later"}
A shape has $n$ places, and you have $n$ atoms with numbers. There are
$$ n! = n \times (n-1) \times \dots \times 2 \times 1 $$
ways to put the atoms on the places. The first place has the choice of $n$ atoms, the second place has the choice of the $n-1$ that are left, and so on.

This counts too much. Let the shape have $t$ turns, with $E$ as one of them. Take one way to put the numbers, and turn it. You get $t$ pictures of the same thing. All $t$ are different, because a turn that leaves every number at its place is $E$. So the $n!$ ways fall into heaps of $t$, and no way lies in two heaps, as with the rows of a subgroup in @der:mtb-lagrange. The number of forms is
$$ \frac{n!}{t} . $$ {#eq:flx-forms}
Only *turns* count here. You cannot do a mirror with a molecule in your hand. If the shape has mirrors, a form and its mirror image are two forms, except when a turn makes the one from the other.
:::

::: example ex:flx-twenty-forms (Twenty forms)
*The ways.* Five atoms and five places give $5! = 120$.

*The turns.* The group $\mathrm{D_{3h}}$ has twelve moves, and six of them are turns: $E$, two turns by 120° and three half turns.

*The forms.* $120/6 = 20$.

*A name for each.* The form is given if you know which two atoms stand on the axis, and in which sense the other three go round. There are ten pairs: 12, 13, 14, 15, 23, 24, 25, 34, 35 and 45. Look at the triangle from the *smaller* number on the axis, and read the three other numbers upward. If they rise against the clock, write a plus. If they rise with the clock, write a minus. So 12+ and 12− are the two forms with 1 and 2 on the axis. They are mirror images. Ten pairs with two signs are 20, and the count agrees.
:::

If you guessed ten, you were near. You saw the two atoms on the axis, and you did not think of the hand of the triangle. If you guessed sixty, you divided by one half turn, and not by all six.

## A walk among twenty forms {#sec:flx-walk}

From each form there are three steps, because each of the three atoms in the triangle can be the pivot. So draw 20 points, and draw a line between two forms if one step leads from the one to the other.

::: figure fig:flx-map {fig=f7-14-map-of-twenty-forms width=1}
The twenty forms and the 30 steps between them. The fields 12+ and 12− are mirror images of each other.
:::

How do you read such a step without a model? Take the form 12+. The atoms 3, 4 and 5 stand in the triangle. If 3 is the pivot, then 4 and 5 go to the axis. So the new pair is 45. **The new axis pair is always the two atoms of the old triangle that are not the pivot.** The sign needs more care, and we let a program find it for all 30 steps: here it is 45−.

::: example ex:flx-steps-of-berry (How far is it?)
Begin at 12+ and count how many forms you can reach, and with how many steps at the least.

*One step.* Pivot 3 leads to 45−, pivot 4 leads to 35+, and pivot 5 leads to 34−. That is 3 forms.

*Two steps.* From each of the three there are three ways, and one of them leads back. $3 \times 2 = 6$ new forms.

*Three steps.* Again 6 new ones. There would be $6 \times 2 = 12$ ways, but now each form is reached from two sides.

*Four steps.* 3 more.

*Five steps.* One form is left. It is 12−, the mirror image.

*Check.* $1 + 3 + 6 + 6 + 3 + 1 = 20$. No form is out of reach.
:::

::: figure fig:flx-distance {fig=f7-14-forms-by-distance width=1}
How many forms are 0, 1, 2, 3, 4 and 5 steps away from the form 12+.
:::

It is surprising that the mirror image is the *farthest* of all. One can think: the shape has a mirror, so its mirror image must be near. But look at the axis pairs. The pair after a step has no number in common with the pair before it. To come from 12+ to 12− you must leave the pair 12 and come back to it. Two steps bring you back only if you undo the first one. Three steps would need three pairs, each without a common number with the other two. That makes six different numbers, and you have five. And with four steps? The first pair and the last pair before 12 would both come from 3, 4 and 5. If they are two different pairs, they use up all three of these numbers, and the pair between them must be 12 again. So you need five steps at the least (@fig:flx-five-steps).

::: figure fig:flx-five-steps {fig=f7-14-five-steps-to-the-mirror width=1}
A shortest way from 12+ to its mirror image: the pairs are 12, 45, 13, 24, 35 and 12. The pivot of each step is written on its arrow.
:::

And do the atoms get mixed well? Follow atom 1 on this way. It stands on the axis, in the triangle, on the axis, in the triangle, in the triangle, and on the axis. After many steps each atom has been at each place as often as each other one. This is what the magnet sees: five equal atoms.

::: figure fig:flx-check-step {fig=f7-14-check-one-step width=1 interactive=check-one-step}
For the check: a form before a step. The pivot is marked with a ring.
:::

## Infrared light still sees two {#sec:flx-still-two}

A molecule at room temperature makes such a step after some $4\times10^{-11}$ seconds, if the simple rule of @exr:flx-how-many-steps is good. This is a guess of the order of size and no measurement. In this time the slowest vibration of the molecule swings some 200 times. So the infrared spectrum has all the time that it needs. It sees a molecule at rest, with two kinds of places.

::: figure fig:flx-infrared {fig=f7-14-infrared-still-sees-two width=1}
The measured vibrations of $\ce{PF5}$ [@cccbdbfundamentals2022], and which of them each method may see in $\mathrm{D_{3h}}$. Below them stands what a pyramid on a square would show.
:::

Count in @fig:flx-infrared. The shape at rest needs five infrared bands, and five are there. The square pyramid needs six in the infrared and nine for the scattered light of Raman. So what infrared light sees is not the shape halfway. It is also no molecule with five equal bonds.

::: figure fig:flx-error-mean {fig=f7-14-error-average-is-a-molecule width=1}
Five equal bonds, a long one and a short one each put to their mean. No molecule of $\ce{PF5}$ has this shape at any time.
:::

::: misconception mis:flx-mean-structure (The structure is the mean)
"The magnet sees five equal atoms, so in truth $\ce{PF5}$ has five equal bonds." The mean of many pictures need not be one of the pictures. A family with 1 child and a family with 4 children have 2.5 children each on the average, and nobody has met such a family. The mean *signal* is real, and the instrument has measured it. A molecule with the mean *shape* does not stand behind it (@sec:flx-still-two). (We know of no study that counted how often people think this. We wrote it down as an easy slip.)
:::

One more molecule shows that this is no special trick of fluorine. In iron pentacarbonyl, $\ce{Fe(CO)5}$, five groups $\ce{CO}$ stand round an iron atom at the same two kinds of places. (The substance is a poisonous liquid, and only laboratories work with it.) The magnet that looks at carbon atoms finds one line, and it still finds one at −170 °C. This way is lower than the one of $\ce{PF5}$: about 10 kJ/mol. The number comes from infrared light. The jumps here are so fast that even the infrared bands get a little wider and run into each other when the temperature goes up. From the change of their form a group of chemists worked out how high the way is [@portius2019]. The magnet is far too slow for this molecule, and infrared light is almost too slow.

::: check chk:flx-berry
1. In the form of @fig:flx-check-step, atom 1 is the pivot. Which two atoms stand on the axis after the step?
2. How many steps lead from the form 25+ to 25−, at the least?
3. A model has the numbers 1, 1, 2, 3 and 4 on its atoms: two atoms are of the same kind. How many forms are there now?
4. Somebody measures the two lines of @fig:flx-opening at a higher temperature, and they have become one. What could that mean?
:::
