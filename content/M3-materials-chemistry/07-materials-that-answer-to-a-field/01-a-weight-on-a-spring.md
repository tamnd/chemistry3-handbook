---
title: A weight on a spring
---

Close your eyes and tilt your head. You know at once that it is tilted. In your inner ear small crystals of calcium carbonate lie on a bed of fine hairs. When the head tilts, the crystals pull the hairs to one side, and the nerves report it [@wikipediaaccelerometer2026]. A phone does the same. It has a small weight, a spring, and something that notices how far the spring gives way.

## What the phone has to know {#sec:fie-what-to-know}

Hang a stone on a rubber band. The band gets longer, and it hangs *down*. Turn the room around the stone, and the band still shows where down is. That is all that a phone needs to turn its picture. It does not have to know where it is, or how fast it goes.

The part that does this is called an accelerometer. The name says more than we need. Lying on a table it shows 9.81 m/s², the pull of the earth on each kilogram. When it falls freely it shows zero, for the weight and its frame fall together and the spring has nothing to hold [@wikipediaaccelerometer2026]. Many devices use it to choose between an upright and a wide picture. One of the first to do so was a small computer from India, the Simputer, in 2004 [@wikipediaaccelerometer2026].

*How large is such a weight?* Machines of this kind have parts between one and a hundred thousandths of a millimetre, and most are made from silicon [@wikipediamems2026]. The weight and its springs are one piece. We have not found a source with the sizes of a sensor in a phone. So we choose round numbers, say that they are chosen, and see if they could work.

## How far does it move? {#sec:fie-how-far}

::: figure fig:fie-mass-between-plates {fig=m3-07-mass-between-plates width=1 interactive=mass-between-plates}
A weight on springs between two fixed plates. In the moving figure you tilt the frame. The weight comes nearer to one plate and goes away from the other. The shift is drawn 20 times too large.
:::

You would need the mass and the stiffness of the spring to compute the shift. Nobody can put such a thing on a balance. But there is a short way. Knock at a weight on a spring and it rings, with its own number of swings in a second. This number holds all that we need.

::: derivation der:fie-shift (The shift from the ring) {lean="none: two laws of mechanics joined by a division"}
*We need:* a spring that pulls back with the force $Kx$ when it is out by $x$, and nothing that rubs.

1. At rest the pull of the earth and the spring are equal: $mg = Kx$. So $x = g\,(m/K)$.
2. A weight on a spring swings with $f_0 = \frac{1}{2\pi}\sqrt{K/m}$. So $K/m = (2\pi f_0)^2$.
3. Put the second into the first. The mass and the spring fall out, and only their ring stays:
$$ x = \frac{g}{(2\pi f_0)^2} . $$ {#eq:fie-shift}

*What it says.* A slow weight goes far, and a quick one hardly moves. Ten times higher means a hundred times less.
:::

A test with something large: a weight that swings once in a second goes down by 25 cm on its spring. That fits a stone on a long rubber band.

::: figure fig:fie-shift-against-ring {fig=m3-07-shift-against-ring width=0.85}
The shift by the pull of the earth against the frequency at which the weight would ring, computed with @eq:fie-shift. Both axes go in powers of ten.
:::

## From a shift to a charge {#sec:fie-shift-to-charge}

How does a circuit see a shift that no eye can see? It makes a plate out of the weight. Two plates with the area $A$ at the distance $d$ in air or in a vacuum have the capacitance
$$ C = \frac{\varepsilon_0 A}{d} , \qquad \varepsilon_0 = \qty{8.854e-12}{F/m} . $$ {#eq:fie-plates}
The constant $\varepsilon_0$ is the permittivity of empty space. The formula is good when the distance is much smaller than the plates are wide. Large plates have room for more charge. A small distance makes a large field from a small voltage, and it is the field that holds the charge.

::: example ex:fie-up (Which way is up?)
*The question.* A weight would ring at 3 kHz. It stands beside a fixed plate of 0.2 mm², 2 µm away. By how much does the capacitance change when the phone goes from level to upright? The sizes are chosen by us.

*The shift.* From @eq:fie-shift, $x = 9.81/(2\pi \times 3000)^2 = \qty{27.6e-9}{m}$, or 27.6 nm. This is a hundred atoms side by side.

*The capacitance before.* $C = 8.854 \times 10^{-12} \times 0.2 \times 10^{-6}/(2 \times 10^{-6}) = \qty{8.85e-13}{F}$, or 0.885 pF.

*The change.* The distance shrinks from 2000 to 1972.4 nm, so $C$ grows by 1.4 percent. That is 12.4 fF.

*Look back.* Is this much? At 1 V it means $1.24 \times 10^{-14}$ C, and that is 77 000 electrons. A single electron is hard to count. Seventy-seven thousand are easy. When you turn the phone from upright to upside down, the weight goes from one side to the other, and the change is twice as large.
:::

So the third guess in "Predict" was the right one. One degree of tilt from level moves the weight by half a nanometre, and the change is 0.2 fF. Even this is more than a thousand electrons at one volt.

## Two plates are better than one {#sec:fie-two-plates}

There is a trap. The capacitance also changes when the phone gets warm in your pocket, for the plates and the springs grow a little. A phone that turns its picture because the sun shines on it would be no pleasure.

Look at @fig:fie-mass-between-plates again. The weight stands between *two* plates. When it moves, one distance shrinks and the other grows. When everything gets warmer, both change in the same way. So the circuit takes the difference of the two. The tilt counts twice in it, 24.5 fF in place of 12.4, and most of the warmth falls out. You will find this trick wherever something small has to be measured beside something large that wanders.

One pair of plates still does not know enough. It feels only the part of the pull that goes along its own axis. Near level, one degree moves the weight by 0.48 nm. Near upright, the last degree moves it by 0.004 nm, a hundred times less. A phone has three weights, or one weight with three pairs of plates, for left and right, for up and down, and for front and back. Where one is blind, another one sees best.

## Why not a softer spring? {#sec:fie-soft-spring}

A weight that rings at 300 Hz would move by 2.8 µm. That is a hundred times more signal for free. Why does nobody want it?

It would hit the plate, which is only 2 µm away. A step on the stairs would shake it for a long time. And when the phone falls on the floor, the springs would have to stand far more than one time the pull of the earth. A stiff spring is quick and strong, and it answers little. A soft one answers much, and it is slow and breaks easily. *What is the job?* To turn a picture, a few degrees are good enough, and a stiff spring will do. To feel an earthquake far away, one takes a large, slow weight and keeps it in a cellar.

And the material? You know the reason for silicon from Chapter 4. A spring of silicon comes back to its old length, or it breaks. A spring of soft copper can do a third thing: it can stay bent. Then the phone would think that the floor had moved.

::: figure fig:fie-check-up {fig=m3-07-check-which-way-is-up width=1}
For the check questions. The weight and the two plates of one sensor, in three positions of a phone. Drawn, with shifts that are much too large.
:::

::: check chk:fie-a-weight-on-a-spring
1. In which of the three positions in @fig:fie-check-up does the axis of the sensor lie level? In which one is the top of the drawing up?
2. A second weight rings at 6 kHz. By how much does it shift, and which of the two is better when the whole thing is shaken hard?
3. The phone falls off the table. Where does the weight stand between the two plates on the way down?
4. Somebody says "the sensor measures how fast I walk". What is wrong with that?
:::
