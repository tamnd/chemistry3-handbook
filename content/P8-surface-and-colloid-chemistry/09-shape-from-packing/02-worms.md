---
title: Worms
---

Tip a bottle of shampoo and turn it upright again. A bubble inside rises so slowly that you can count to ten. Yet the bottle holds mostly water, and there is often no gum in it that would make it thick. What makes water behave like this?

## A rod has two ends {#sec:pck-ends}

Take our guide and add table salt. The salt hides the charges of the heads from each other (@sec:mcl-salt). They come closer, $a$ gets smaller, and $p$ goes up. When $a$ falls from 0.60 to 0.50 nm², $p$ rises from 0.35 to 0.42. We are among the rods.

But how *long* is a rod? The packing number does not say. It speaks of the middle part only, and each piece of the middle is as good as the next. The ends are different (@fig:pck-rod-caps). There the rod must close with half a ball, and in a half ball each head has 0.63 nm² of room, more than it wants now. So an end costs something, and *each rod has two of them, whatever its length*.

::: figure fig:pck-rod-caps {fig=p8-09-rod-has-two-caps width=1}
Two short rods and one long rod with the same molecules. The long one has saved two caps. In the caps the heads stand too far apart, and oil looks out.
:::

Join two rods end to end, and two caps are gone. That saves the energy $E$, the price of two caps together. But now there is one free thing in the water in place of two, and the disorder of the mixture has lost something. So the rods grow until the two are in balance. Mass action gives the result, and you can derive it in @exr:pck-worm-length:
$$ \bar N \approx \sqrt{X}\;\mathrm{e}^{E/2k_\mathrm{B}T} . $$ {#eq:pck-worm}
Here $\bar N$ is the mean number of molecules in a rod, and $X$ is the share of the soap among all molecules of the solution.

::: example ex:pck-worm (Ten knocks more)
*The question.* One molecule in a thousand is soap, $X = 0.001$. How long are the rods when two caps cost 20 or 30 $k_\mathrm{B}T$? A rod with the radius 1.67 nm holds 25 molecules in each nanometre.

*The way.* $\sqrt{0.001} = 0.0316$. With $E = 20\,k_\mathrm{B}T$ we get $\bar N = 0.0316 \times \mathrm{e}^{10} = 700$, a rod of 28 nm. With $E = 30\,k_\mathrm{B}T$ it is $0.0316 \times \mathrm{e}^{15} = 103{,}000$, and that is 4100 nm, or 4 µm.

*Look back.* The price of the caps went up by half, and the rods became 150 times as long. *A length that hangs on an exponent is a tender thing.* A little salt, a little warmth or a drop of perfume changes it by a factor and not by a percent.
:::

A rod of 4 µm that is 4 nm thick has the proportions of a cooked noodle two metres long. It is not stiff either. Such threads bend after some tens of nanometres [@amin2015], so they coil like worms. Their name is **wormlike micelles**.

## Thick, and thin again {#sec:pck-salt-hill}

Short rods pass by each other. Long worms cannot. Above some length they lie across one another, a net without knots (@fig:pck-worms-tangle). If you want to pour the liquid, each worm must slip out of the tangle of its neighbours. That takes time, and what takes time feels thick.

::: figure fig:pck-worms-tangle {fig=p8-09-worms-tangle width=1}
More and more salt. Balls, short rods, a net of long worms, and worms that have grown together at joints. The amount of soap is the same in all four.
:::

So more salt, thicker liquid? Up to a point. In a mixture of two soaps like that in a shampoo the thickness went up until there were 250 mmol of table salt in a litre. Beyond that it fell again, all the way to 500 [@amin2015]. @fig:pck-salt-hill shows such a hill.

::: figure fig:pck-salt-hill {fig=p8-09-salt-hill width=1}
Thickness against salt. The curve is our own drawing of the course. Only the place of the top, 250 mmol/L for one mixture of two soaps, is from a measurement.
:::

Why does it go down? The heads come still closer, and $p$ moves on from the rods towards the sheets. Now an end is too dear, but a *joint*, a place where three arms meet, is getting cheap. In a joint a part of the surface is nearly flat. A worm with joints is no longer stuck. *The joint itself can slide along*, and the tangle opens faster than a worm can creep out. There is a second story: the worms could simply get shorter again. For their mixture the authors of the study find the joints more likely, and they say that flow measurements by themselves cannot decide it [@amin2015]. We leave it there, too.

This is the reason why a maker of shampoo weighs the salt with care. A little too much, and the liquid runs out of the bottle like water.

## A net that mends itself {#sec:pck-mends}

A jelly from the kitchen has a net, too. In gelatine it is made of long chains that hold on to each other, and it stays as you made it. Pull on it for an hour, let go, and it springs back.

The net of worms is another thing. Its threads are held by nothing but the wish to hide oil. A worm breaks somewhere, and its two new ends join with others. No glue, no bond, and in a second it is another net (@fig:pck-worm-breaks).

::: figure fig:pck-worm-breaks {fig=p8-09-worm-breaks-and-joins width=1}
A stretched net of worms. One breaks, its ends find new partners, and the pull is gone. The number of worms stays nearly the same.
:::

So it depends on *how fast* you ask. Turn the glass with a jerk, and the liquid springs back a little: the net had no time to mend. Turn it slowly, and it flows. Between the two is a time $\tau$, in which the net forgets a pull. If $G$ is the stiffness of the net to a quick jerk, the thickness is roughly
$$ \eta \approx G\,\tau $$ {#eq:pck-maxwell}
[@malodemolina2017]. *A thick liquid is a net that takes long to forget.*

::: example ex:pck-spring (Stiffness and time make the thickness)
*The question.* A liquid of worms has a stiffness of 100 Pa and forgets a pull in half a second. How thick is it? (Our own round numbers.)

*The way.* $\eta \approx 100 \times 0.5 = \qty{50}{Pa.s}$. Water has 0.001 Pa·s, so this is 50,000 times as thick.

*Look back.* A jelly of gelatine would have the same stiffness and a $\tau$ of days. Its $\eta$ is so large that we stop calling it a liquid. The difference between the two is a time and not a substance.
:::

::: check chk:pck-worms
1. Why does the energy of a rod have a part that does not depend on its length?
2. The price of two caps falls from 30 to 24 $k_\mathrm{B}T$ because the liquid gets warm. By which factor do the worms get shorter?
3. Two bottles of the same shampoo are too thin. The first needs more salt, and the second needs less. How can that be?
4. A worm liquid stands in a tilted glass for a minute. What do you see? What do you see if you jerk the glass?
:::
