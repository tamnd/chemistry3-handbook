---
title: Four answers to one floor
---

The fall itself is over after less than half a second. On stone, the stop takes about two thousand times less. All that is interesting happens in the stop, so let us look at it with numbers.

## How hard does a phone hit? {#sec:phn-how-hard}

When the phone leaves the pocket, it has energy because it is high up. On the way down this turns into energy of motion. At the floor all of it has to go somewhere, and this takes a force along a way. The way is short: the corner gives a little, the floor gives a little, and then the phone stands still.

Call the way of stopping $d$ and the mean force on this way $F$. Force times way is the energy that is taken out. So $Fd = mgh$, and

$$ F = \frac{mgh}{d}. $$ {#eq:phn-stop}

*Read it.* The mass and the height stand on top, and you know them. The way $d$ stands below, and it is small. That is where the trouble comes from.

::: example ex:phn-fall (One phone, two floors)
*The question.* A phone of 190 g falls 1.0 m. On stone it stops within 0.50 mm, and on a thick carpet within 10 mm. How large is the mean force in each case? Mass, height and ways are our own choice.

*The energy.* $E = mgh = 0.190 \times 9.81 \times 1.0 = \qty{1.86}{J}$. The speed at the floor is $\sqrt{2gh} = \qty{4.4}{m/s}$, the speed of a slow run.

*Stone.* $F = 1.86/0.00050 = \qty{3.7e3}{N}$.

*Carpet.* $F = 1.86/0.010 = \qty{1.9e2}{N}$.

*Check.* The phone weighs 1.86 N. Put $mg$ for the weight into @eq:phn-stop, and you see that the force is $h/d$ times the weight. On stone this is $1000/0.5 = 2000$ times, and on the carpet 100 times. The mass has dropped out of the factor.
:::

Two thousand times its own weight. For a moment the corner carries as much as five grown-up people weigh. And this is only the mean. The force begins at zero and climbs, so its highest value is larger, often about twice the mean.

::: figure fig:phn-way-to-stop {fig=m3-01-way-to-stop width=1}
Mean force against the way of stopping, by @eq:phn-stop, for 190 g and 1.0 m. The three ways for stone, wood and carpet are our own choice. Both axes have powers of ten, so the curve becomes a straight line.
:::

Look at the line in @fig:phn-way-to-stop. Ten times more way makes ten times less force. A cover of soft plastic around a phone does nothing else. It does not make the glass stronger. It gives two or three millimetres of way.

We left out something small. While the phone stops, it sinks by $d$ more, so the height should be $h + d$. For the carpet this is one percent, and for the stone far less.

## Where does the energy go? {#sec:phn-where-energy-goes}

Now 1.86 J have to be spent. A phone can spend them in three ways, and each of our materials has its own.

*It can crack.* A crack makes two new surfaces, and this costs energy, because bonds are cut. In window glass a fresh crack costs about 8 J for each square metre. (Chapter 4 shows how one gets this number. We computed it from a toughness of 0.75 MPa m$^{1/2}$ [@wikipediafracturetoughness2026] and a modulus of 70 GPa.) Say the star has 50 cm of cracks through a pane of 0.6 mm. The area is $0.50 \times 0.0006 = 3.0 \times 10^{-4}$ m². The star costs $\qty{2.4}{mJ}$.

*It can get a dent.* To push metal aside, you need its yield strength, and you need it for each bit of volume. A usual alloy for light frames is the aluminium alloy 6061-T6, with 241 MPa [@wikipediatensilestrength2026]. That is 241 N on each mm². To push away one cubic millimetre costs at least 241 N times 1 mm, or $\qty{0.24}{J}$.

*It can spring back.* Then the energy is not spent at all. The part gives it back a moment later, and the phone jumps. If it jumps 20 cm high, 0.37 J are on their way up again.

::: figure fig:phn-where-energy-goes {fig=m3-01-where-the-energy-goes width=1}
Three ways to spend 1.86 J. The bars are drawn to one scale. The cost of the whole star is a line that you can hardly see. The sizes of star, dent and jump are our own choice.
:::

Compare the first two numbers. A dent as large as a grain of sugar takes a hundred times more energy than the whole star of cracks. This turns the usual thought round. The glass did not break because it got so much energy. *It broke because it can take so little.* The metal has a way to spend a quarter of a joule in one small corner. Glass has not. For it the star is cheap, and so the star comes.

## Why can metal give way? {#sec:phn-why-give-way}

You know the reason from the bonds. In a metal the electrons belong to all atoms (@sec:bon-pool). One row can glide over the next, and after the step each atom has neighbours of the same kind as before. The dent is many such steps.

In glass each silicon atom has its own four partners. If two parts want to glide, bonds must break first, and no new partner stands ready. So glass stays as it is, stays as it is, and then it is in two.

In the plastic long chains lie in a tangle. When they are pulled, the bends in them open. When they are let go, the chains crumple again. Volume M1 told you how (@sec:hrd-coils-and-knots). That is why nothing can be seen on the cover.

And the phone still rings, because nothing that it needs for ringing was carried to its limit. The corner had taken the force.

::: note {for=teachers}
The four parts did not get the same force, although we speak of one fall. The corner touched first, and the glass was bent at the place where the frame was pushed in. A fall flat on the back would have given another picture. The question "which material is best in a fall?" has no answer until one says where the thing hits. Let the class find this objection.
:::

::: check chk:four-answers-to-one-floor
1. Read from @fig:phn-check-floor: which mean force belongs to a way of 2 mm? How many times the weight of the phone is this?
2. A second phone has twice the mass and stops on the same way. What happens to the force? What happens to the factor "times its own weight"?
3. Somebody says: "The glass broke because all the energy of the fall went into it." Which two numbers of this section speak against it?
:::

::: figure fig:phn-check-floor {fig=m3-01-check-which-floor width=1}
For the check question 1. The same line as in @fig:phn-way-to-stop, with a finer grid and no floors.
:::
