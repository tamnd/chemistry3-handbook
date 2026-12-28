---
title: Momentum walks sideways
---

Between the two plates each layer is a little faster than the one below it. The lower plate feels a pull, although nobody touches it. How does the pull get through a liquid?

## People between two trains {#sec:vsc-two-trains}

Two long trains roll side by side on two tracks, without motors and without friction. One is faster than the other. The doors are open, and people jump across all the time, as many to one side as to the other. (Do not try this. It is a picture.)

::: figure fig:vsc-coins-between-two-trains {fig=t2-02-coins-between-two-trains width=1}
Two trains, and people who change over. Whoever comes from the fast train is too fast for the slow one, and pushes it on. Whoever comes from the slow train is too slow, and holds the fast one back.
:::

A person who comes from the fast train lands on the slow one with too much speed. Her shoes push the floor forward, and the slow train gets a little faster. A person who comes from the slow train lands on the fast one with too little speed. The floor must pull him along, and the fast train gets a little slower. No train touches the other. No motor runs. And still the slow train is dragged along and the fast train is held back.

::: example ex:vsc-two-trains (How strong is the drag of the jumpers?)
The trains move with 6 m/s and 4 m/s. In each second ten people of 60 kg jump over to each side. How large is the force on the slow train? Each person who arrives brings $60\times6 = 360$ kg m/s, and each person who leaves takes $60\times4 = 240$ kg m/s away. So the slow train gains 120 kg m/s for each pair. In a second this is 1200 kg m/s, and that is a force of 1200 N forward. On the fast train the same force acts backward.

*Look back.* The mass of each train stays the same, since as many come as go. What went over in the net is only momentum. And the force is proportional to the difference of the speeds, 2 m/s. With equal speeds people still jump, and there is no force.
:::

## Layers that trade molecules {#sec:vsc-layers}

Put molecules in place of people and layers in place of trains. In a gas the molecules fly from layer to layer. In a liquid a molecule pushes and pulls its neighbours in the next layer, and now and then it changes over. In both cases the fast layer loses momentum and the slow layer gains it (@fig:vsc-momentum-crosses-the-slice).

::: figure fig:vsc-momentum-crosses-the-slice {fig=t2-02-momentum-crosses-the-slice width=1}
A fast layer and a slow layer. As many molecules go down as go up. The ones that go down are faster, so momentum goes down.
:::

So momentum has a *flux*, just like the sugar of Chapter 1. How much crosses one square metre in one second? The unit is kg m/s for each square metre and each second. Work it out: this is one newton on one square metre, a pascal. The shear stress and the flux of momentum are the same number with two names.

::: pitfall pit:vsc-no-stream (No liquid goes from the plate to the table)
"Momentum flows down, so the syrup flows down." No. The syrup moves only along the plates, to the right. What goes down is momentum to the right. Two directions belong to this flux: the direction of the speed that is carried, and the direction in which it is handed on. In all our figures the arrow in blue-grey shows the second one.
:::

## Newton's law {#sec:vsc-the-law}

Draw the speed $u$ against the place $x$. In this chapter $x$ always goes *across* the layers. In a small gap the curve is straight, and its slope is the difference of the speeds divided by the gap. In general the curve bends, and at each place it has its own slope.

::: law law:vsc-newton (Newton's law of viscosity) {lean="none: a law of nature with limits, found by measuring"}
In a smooth flow, momentum goes from the fast layers to the slow ones. Its flux is proportional to the slope of the speed:
$$ \tau_\mathrm{s} = -\eta\,\frac{\mathrm{d}u}{\mathrm{d}x} . $$ {#eq:vsc-newton}
It holds for gases, for water, and for oils and solutions of small molecules. It does not hold for many liquids with long chains or many grains in them (@sec:vsc-four-curves).
:::

The minus sign belongs to the words "from fast to slow", as in Fick's law. Where the speed falls with $x$, the slope is negative and the momentum goes in the direction of $x$. In @eq:vsc-plates we had only sizes in mind and left the sign away.

::: figure fig:vsc-three-laws-first-card {fig=t2-02-three-laws-first-card width=1}
A card with three places. What crosses, what has the slope, and which number belongs to the material. Two places are filled now. Fill in the third when you have read Chapter 3.
:::

Put the law beside Fick's law, as on the card. In Fick's law the slope of the concentration stands, and $D$ in front. Here the slope of the speed stands, and $\eta$ in front. To compare them, ask in both cases how fast a difference evens out. For sugar this is $D$, in m²/s. For momentum it is $\eta/\rho$, and this is in m²/s, too. So momentum has a clock like that of Chapter 1, with $\eta/\rho$ in the place of $D$:

| | $\eta/\rho$ in m²/s | time over 1 mm | time over 1 cm |
| --- | ---: | ---: | ---: |
| water, 20 °C | $1.0\times10^{-6}$ | 0.5 s | 50 s |
| air, 20 °C | $1.5\times10^{-5}$ | 0.03 s | 3 s |
| syrup, 60 % sugar | $4.5\times10^{-5}$ | 0.01 s | 1.1 s |

Look at the first line. Sugar needs 16 minutes for one millimetre of water, and momentum needs half a second. How can that be, when it is carried by the same molecules? In a liquid a molecule need not go over to hand on its momentum. It pushes its neighbour. A push goes through a crowd much faster than a person does.

## The balance in four lines {#sec:vsc-shell}

Now comes the tool of the whole volume. Cut a thin slice out of the liquid, along the layers. Write down what brings momentum to it and what takes it away.

::: definition def:vsc-shell-balance (Shell balance) {lean="none: a definition of a method"}
A **shell balance** is the balance of momentum, heat or a substance for one thin slice of a flow. In a steady flow it says: what comes in through one face, plus what is made inside, goes out through the other face.
:::

For momentum the forces on the slice "make" it. A weight that pulls the slice down gives it downward momentum in each second. A pressure that pushes it does the same.

::: figure fig:vsc-shell-in-four-lines {fig=t2-02-shell-in-four-lines width=1}
The slice and its four lines: in, made inside, out, and the sum. Here a weight pulls, as in the film of the next section.
:::

1. *In:* through the left face comes $\tau_\mathrm{s}(x)$, for each square metre.
2. *Made inside:* the weight of the slice for each square metre, $\rho g\,\Delta x$.
3. *Out:* through the right face goes $\tau_\mathrm{s}(x+\Delta x)$.
4. *Steady:* $\tau_\mathrm{s}(x+\Delta x) - \tau_\mathrm{s}(x) = \rho g\,\Delta x$.

Divide the last line by $\Delta x$ and let the slice get thin. Then $\mathrm{d}\tau_\mathrm{s}/\mathrm{d}x = \rho g$: the flux grows by the weight that it has collected on the way. That is all. The rest is an integral.

When nothing is made inside, the flux is the same at all places. Then the slope is the same, too, and the curve of the speed is a straight line. This is why the profile between the two plates was straight. We had only claimed it before.

::: figure fig:vsc-check-which-way {fig=t2-02-check-which-way width=1}
For the check questions. Three gaps with their profiles. Which way does the momentum go in each?
:::

::: check chk:momentum-walks-sideways
1. In which direction does the momentum go in A, B and C of @fig:vsc-check-which-way? In which gap is the flux zero?
2. The two trains have the same speed. People go on jumping. Is there a force?
3. A gap of 2 mm has a straight profile from 0 to 0.4 m/s. How large is the flux of momentum for water?
4. Which of the four lines of the balance would be zero, if the film hung in a space station where nothing has weight?
:::
