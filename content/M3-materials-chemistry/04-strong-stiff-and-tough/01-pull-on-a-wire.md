---
title: Pull on a wire
---

A thin wire tears in your hands. A thick one of the same metal does not. Is thick copper stronger than thin copper? Everybody feels that this is the wrong question. We begin by asking a better one.

## Share the force {#sec:tou-share-the-force}

Look at the thick wire as a bundle of thin ones, side by side. The load is shared between them. If the wire has twice the cross section, there are twice as many thin wires in it, and each one gets half.

So the force by itself says little. What each square millimetre has to bear says a lot.

::: definition def:tou-stress (Stress) {lean="none: a definition of a measured quantity"}
A bar with the cross section $A$ is pulled at both ends with the force $F$. Its **stress** is
$$ \sigma = \frac{F}{A} . $$ {#eq:tou-stress}
We take $A$ as it was before the pull. A pull counts as positive and a push as negative.
:::

The unit is the pascal, as for a pressure. In this chapter we meet megapascals all the time, and it helps to have a picture for them: *one megapascal is one newton on each square millimetre*. An apple of 100 g, hung on a thread of one square millimetre, makes about 1 MPa.

::: figure fig:tou-force-to-stress {fig=m3-04-force-to-stress width=1 interactive=tou-force-to-stress}
The same load on two wires. The right one has twice the width and four times the area, so each square millimetre bears a quarter. Each blue dot stands for an equal piece of the cross section, and a larger dot means a larger stress. On screen you can change the load and the width.
:::

Did you see the trap in @fig:tou-force-to-stress? Twice as wide is not twice as strong. It is four times, because the area goes with the square of the width.

## Share the stretch {#sec:tou-share-the-stretch}

Now the second half. You hang a load on a wire, and it gets a little longer. How much longer? A wire of two metres stretches twice as much as a wire of one metre, for each metre of it does the same. Again we want a number that does not know how long the wire is.

::: definition def:tou-strain (Strain) {lean="none: a definition of a measured quantity"}
A bar of the length $L$ becomes longer by $\Delta L$. Its **strain** is
$$ \varepsilon = \frac{\Delta L}{L} . $$ {#eq:tou-strain}
:::

A strain has no unit. It is a share, and we often write it in percent. A strain of 1 percent sounds small, and for a metal it is huge. You will see that most metals have left the good part of their life long before.

## A straight line {#sec:tou-a-straight-line}

Hang one weight on a steel wire, then a second and a third. Each one makes the wire longer by the same amount. Take them off, and the wire is as short as before. This is true for nearly every solid, as long as the strain is small.

::: law law:tou-hooke (The law of Hooke) {lean="none: a law from measurements"}
For small strains the stress grows in step with the strain:
$$ \sigma = E\,\varepsilon . $$ {#eq:tou-hooke}
When the load goes, the strain goes too.
:::

::: definition def:tou-young-modulus (Young's modulus) {lean="none: a definition of a measured quantity"}
The number $E$ in @eq:tou-hooke is **Young's modulus** of the material. It is the slope of the line of stress against strain at the start. A material with a large $E$ is *stiff*.
:::

What does the number mean? Put $\varepsilon = 1$ into the equation. $E$ is the stress that would make the bar twice as long, *if* it could stand that and if the line went on. No metal can. So $E$ is a slope and not a limit, and it is given in gigapascals.

::: example ex:tou-wire (How much longer?)
*The question.* A load of 10.0 kg hangs on a steel wire that is 1.00 mm thick and 2.00 m long. The modulus of steel is about 200 GPa [@wikipediayoungsmodulus2026]. By how much does the wire get longer?

*The force.* $F = 10.0\times9.81 = \qty{98.1}{N}$.

*The stress.* The area is $\tfrac{\pi}{4}\times1.00^2 = \qty{0.785}{mm^2}$. So $\sigma = 98.1/0.785 = \qty{125}{MPa}$.

*The strain.* $\varepsilon = \sigma/E = 125/200{,}000 = 0.00062$, or 0.062 percent.

*The way.* $\Delta L = 0.00062\times\qty{2.00}{m} = \qty{1.25}{mm}$.

*Look back.* A full bucket of water hangs on a wire as thin as a pencil lead, and the wire gives by a millimetre. That is why nobody notices that steel is a spring.
:::

## The springs behind the spring {#sec:tou-springs-behind}

Where does $E$ come from? Go down to the atoms. In a solid each atom sits at the place where pull and push of its neighbours balance. Move it a little, and a force brings it back. This force grows in step with the way, so each bond is a tiny spring (@def:ifr-force-constant).

::: figure fig:tou-springs-between-atoms {fig=m3-04-springs-between-atoms width=1}
A row of atoms before and during a pull. Model. The stretch is drawn a hundred times too large. Each gap opens by the same share as the whole bar.
:::

::: derivation der:tou-modulus-from-springs (The modulus from the springs)
Take a crystal in which the atoms sit at the corners of cubes with the edge $r_0$. The bar is a bundle of rows, and each row has a cross section of $r_0^2$.

*The stretch.* Let each gap open by $x$. A row with $N$ gaps gets longer by $Nx$, and it was $Nr_0$ long. So the strain is $\varepsilon = x/r_0$. The number of the gaps has gone, and that is why a long bar and a short one have the same strain.

*The force.* In a row the springs hang behind each other, so each of them carries the whole force of the row, $k_\mathrm{f}\,x$.

*The stress.* One such force stands on each area $r_0^2$:
$$ \sigma = \frac{k_\mathrm{f}\,x}{r_0^2} = \frac{k_\mathrm{f}}{r_0}\cdot\frac{x}{r_0} = \frac{k_\mathrm{f}}{r_0}\,\varepsilon . $$

Compare with @eq:tou-hooke:
$$ E = \frac{k_\mathrm{f}}{r_0} . $$ {#eq:tou-modulus-from-springs}
:::

*Read it.* Stiff bonds that stand close together make a stiff solid. Nothing in the equation tells when a bond breaks. So a modulus says nothing about strength, and you should remember this when the two words get mixed up.

Try it backwards. In iron the neighbours are 0.25 nm apart (@ex:ccp-same-atoms-other-stack), and $E$ of steel is 200 GPa. The spring between two atoms has about $200\times10^{9}\times0.25\times10^{-9} = \qty{50}{N/m}$. That is a spring that you could use in a kitchen scale. For rubber the same sum gives a spring two hundred thousand times weaker. No chemical bond is that soft. So a rubber band does not stretch its bonds at all. It pulls coils straight (@sec:hrd-coils-and-knots).

Real crystals do not have simple cubes, and an atom also feels its second neighbours. @eq:tou-modulus-from-springs gets the size right and not the second digit.

## A ladder of stiffness {#sec:tou-a-ladder}

::: figure fig:tou-ladder-of-moduli {fig=m3-04-ladder-of-moduli width=1}
Young's modulus of twelve materials. Each step to the right is a factor of ten. Data from [@wikipediayoungsmodulus2026], and for the rubber our own reading of a measured curve [@holthusen2026].
:::

Take the places on this ladder as an orientation. They come from one table in an encyclopedia, and another sample or another treatment can move a dot a little. For the steps between the groups this does not matter.

@fig:tou-ladder-of-moduli goes from rubber to diamond, and the last is a million times stiffer than the first. The groups lie as the bonds let you expect. In polymers the chains hold each other by weak forces only. Metals share their electrons. In diamond each atom is held by four strong bonds.

Two neighbours on the ladder may surprise you. Glass is as stiff as aluminium. And mother of pearl, the lining of a shell, is as stiff as both. Yet you would not make a hammer out of glass. Whatever makes a hammer, it is not on this ladder.

One more thing: the ladder knows the *material*, and almost no treatment changes it. The bars of steel 4130 in the class held 452 and 486 MPa. After another treatment with heat the same alloy holds 1,110 MPa [@wikipediatensilestrength2026]. Its modulus stays where it was, because the bonds are the same.

::: figure fig:tou-check-which-wire {fig=m3-04-check-which-wire width=1}
For check question 1. Three wires of the same steel and the same length, with their loads.
:::

::: check chk:tou-pull-on-a-wire
1. In @fig:tou-check-which-wire, which wire has the largest stress, and which one gets longest?
2. A wire is replaced by another one of the same steel. It is twice as long and twice as wide, and the load is the same. By what factor do the stress, the strain and the stretch change?
3. A friend says: "Steel is stiff. So a steel wire does not get longer when I hang a cup on it." What do you answer?
:::
