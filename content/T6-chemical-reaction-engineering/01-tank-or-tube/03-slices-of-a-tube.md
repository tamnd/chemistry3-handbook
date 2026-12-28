---
title: Slices of a tube
---

A train of a thousand short wagons goes through a long tunnel. In each wagon sits a little water with a dye that fades. You stand at one lamp in the tunnel and look into each wagon that passes. What do you see after an hour, and what has changed since the first minute?

## A batch that travels {#sec:tnk-travels}

You see always the same colour. Each wagon comes past your lamp with the same age, so it has faded by the same amount. Walk along with one wagon, and you see the colour fade. The tube is steady, and still everything in it changes. It depends on whether you stand or walk.

A tube is such a train. Each slice is a small batch, shut in between its two neighbours, and the pump pushes it along.

::: figure fig:tnk-time-is-place {fig=t6-01-time-is-place width=1}
The same reaction in a batch and in a tube. In the batch the curve is written by the clock. In the tube it is written by the metre. Here the water runs one metre in a minute.
:::

So you need no new law. What a batch does in the time $t$, a tube does in the space time $\tau$. And a tube can be read like a film: ten metres of pipe show the whole life of a batch at the same moment, the young end at the inlet and the old one at the outlet.

## The balance of one slice {#sec:tnk-one-slice}

The walls between the wagons are only in our heads. Let us write the balance for one thin slice that stands still, while the water runs through it.

::: figure fig:tnk-one-slice {fig=t6-01-one-slice width=1}
One slice of the tube with its three terms. What goes out is a little less than what came in, so $\mathrm{d}c$ is a negative number.
:::

::: derivation der:tnk-tube-equation (The equation of the tube) {lean="none: a balance of a thin slice and an integral"}
The slice has the volume $\mathrm{d}V$. It is steady. In come $\dot Vc$, out go $\dot V(c + \mathrm{d}c)$, and $r\,\mathrm{d}V$ is used up:
$$ 0 = \dot Vc - \dot V(c + \mathrm{d}c) - r\,\mathrm{d}V , \qquad \text{so} \qquad -\mathrm{d}c = r\,\frac{\mathrm{d}V}{\dot V} . $$ {#eq:tnk-slice}
Write $c = c_0(1-X)$. Then $-\mathrm{d}c = c_0\,\mathrm{d}X$, and one slice needs the time $c_0\,\mathrm{d}X/r$. Add up all slices from the inlet, where $X = 0$, to the outlet:
$$ \tau = c_0\int_0^X \frac{\mathrm{d}X}{r} . $$ {#eq:tnk-tube}
For a batch the clock takes the place of the way, and the same formula gives its time $t$.
:::

Put @eq:tnk-tank and @eq:tnk-tube side by side. Both have $c_0$ and $X$ and $r$. In the tank $r$ is one number, the one at the end. In the tube it is all numbers that $r$ takes on the way. This is the whole difference between the two vessels, and the rest of the chapter lives from it.

## The chances of a tube {#sec:tnk-chances-of-a-tube}

For a reaction of first order, $r = kc_0(1-X)$, the sum in @eq:tnk-tube is $\ln\bigl(1/(1-X)\bigr)/k$. Solved for the conversion it reads
$$ X = 1 - \mathrm{e}^{-k\tau} . $$ {#eq:tnk-tube-first}
With two chances this is $1 - 0.135 = 0.865$, the number of the opening.

::: figure fig:tnk-slice-that-travels {fig=t6-01-slice-that-travels width=1 interactive=tnk-slice-that-travels}
A slice with a hundred molecules at four places of the tube. After half a chance 61 molecules are still A, after one chance 37, after two 14. Each half chance takes the same share of what is left, and not the same number.
:::

What does 0.135 mean? You gave each molecule two chances on average, and 14 of a hundred used none of them. That happens. When a letter comes to your house twice a week on average, there are weeks without any letter.

In the tank it is worse. There some molecules get ten chances and some get a tenth of one. The one with ten chances can react only once, so nine of them are lost. In the tube all chances are dealt out evenly. *The tube does not work harder. It shares better.*

::: figure fig:tnk-tank-and-tube {fig=t6-01-tank-and-tube width=1}
Both vessels with the same number of chances. The tube is never behind. At small conversions the two curves run together, and later the gap opens.
:::

## A tube on a sheet of paper {#sec:tnk-on-paper}

The formula @eq:tnk-tube-first exists because the rate was simple. Most rates are not. Then you do by hand what the integral means: you go through the tube slice by slice.

::: example ex:tnk-tube-in-ten-steps (A tube in ten slices)
*What we know.* A reaction of first order with $k\tau = 2$. We cut the tube into ten slices of 0.2 chances.

*One step.* A slice begins with the share $s$ of A. If the rate stayed as it is at the start of the slice, $0.2\,s$ would react, and $0.8\,s$ would be left.

| slice | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| start | 1 | 0.800 | 0.640 | 0.512 | 0.410 | 0.328 | 0.262 | 0.210 | 0.168 | 0.134 | 0.107 |
| end | 1 | 0.833 | 0.694 | 0.579 | 0.482 | 0.402 | 0.335 | 0.279 | 0.233 | 0.194 | 0.162 |

*The first row* takes the rate of the start of each slice. It gives $X = 0.893$. This is too much, because within a slice the rate falls and we did not let it.

*The second row* takes the rate of the end of each slice. Then what is left is $s/1.2$, and the last slice ends with $X = 0.838$. This is too little.

*Look back.* The truth, 0.865, lies between them. Two wrong answers with known signs are worth more than one that looks right. If the gap is too wide for you, take thinner slices.
:::

::: figure fig:tnk-table-of-slices {fig=t6-01-table-of-slices width=1}
The two rows of the table and the smooth curve between them. The upper row is ten small tanks, one after the other.
:::

Look at the second row once more. A slice that works at the rate of its own end is a small stirred tank. So the upper points of @fig:tnk-table-of-slices are a chain of ten tanks, and it converts 84 percent where one large tank of the same volume converts 67. A row of tanks is a road from the tank to the tube. Chapter 3 walks along it.

::: pitfall pit:tnk-steps (Too wide a step)
With two slices of one chance each, the first row says that everything is gone after the first slice. With one slice of two chances it says that more than everything has reacted. A step must be so short that the rate changes only a little in it.
:::

::: check chk:slices-of-a-tube
1. A batch brings a reaction to 80 percent in 30 minutes. A tube should do the same with a flow of 2 L/min. How many litres must it have?
2. In @fig:tnk-slice-that-travels, how many of the hundred molecules react in the first half chance, and how many between one chance and two?
3. The pump runs twice as fast. The tube stays the same. What happens to $k\tau$, and is less product made in an hour?
:::
