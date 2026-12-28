---
title: Which vessel for it?
---

The last section was about a film thinner than a hair. This one is about vessels as high as a house. The bridge between them is short: *a slow reaction needs liquid, and a fast one needs surface.*

## Four vessels {#sec:bub-four-vessels}

::: figure fig:bub-four-vessels {fig=t6-12-four-vessels width=1}
Four ways to bring a gas and a liquid together. Model drawings, not to scale. In the first two the gas is in pieces, and in the last two the liquid is.
:::

@fig:bub-four-vessels shows four families. In the *stirred tank* a stirrer cuts the gas into bubbles. In the *bubble column* the gas makes its own way up and stirs the liquid as it goes. In the *packed column* the liquid runs as a thin skin over rings or sheets of metal, and the gas flows through the gaps. In the *spray* the liquid falls as drops.

The great divide is between the second and the third. In a bubble column nine tenths of the space may be liquid. In a packed column it is more like a twentieth, and the rest is gas and packing. So the first is a vessel full of liquid with a little surface. The other is a vessel full of surface with a little liquid.

## Much liquid or much surface {#sec:bub-much-of-what}

::: figure fig:bub-much-liquid-much-surface {fig=t6-12-much-liquid-much-surface width=1}
Two models of one cubic metre. The bubble column has much liquid and less surface, the column with a film has it the other way round. The numbers are invented.
:::

Take the two models of @fig:bub-much-liquid-much-surface. The bubble column has 0.90 m³ of liquid and 200 m² of surface in each cubic metre. The film column has 0.050 m³ of liquid and 500 m² of surface. Which one makes more?

- *A slow reaction* takes place in all of the liquid, and the liquid is full of gas. The rate goes with the volume of the liquid. The bubble column has 18 times more of it, and it wins by a factor of 18.
- *A fast reaction* takes place in the film. By @eq:bub-fast the rate is $a\,c_\mathrm{s}\sqrt{kD}$. The volume does not matter at all. The film column wins with 500 to 200.

Between the two, the curves must cross.

::: figure fig:bub-choice-by-ha {fig=t6-12-choice-by-ha width=1 interactive=bub-choice-by-ha}
Rate in one cubic metre of vessel for the two models, against the Hatta number. The surface is the same kind of film in both, with $k_\mathrm{m}$ = 1.0 × 10⁻⁴ m/s. They cross at Ha = 0.34. On screen a slider changes the Hatta number, and two bars show the rates.
:::

They cross at Ha = 0.34 (@fig:bub-choice-by-ha). That is near the value where the film begins to work, and this is no accident. Below it the liquid of the film column is so little that the gas has nowhere to react. The exact number depends on the two models. The rule does not:

| Ha | where | what to buy | what brings nothing |
| :--- | :--- | :--- | :--- |
| below 0.3, bulk full | whole liquid | liquid, time, heat, catalyst | more surface |
| below 0.3, bulk empty | whole liquid | surface, thinner film, richer gas | catalyst |
| above 3 | film | surface, richer gas | liquid, stirring |

## The gas and the liquid have two clocks {#sec:bub-two-clocks}

In Chapter 7 a vessel had one curve of residence times. Here it has two. In a bubble column the bubbles run straight to the top, one after the other. After some seconds they are out. The liquid is stirred by them and goes round in large eddies. A part of it leaves soon, and another part stays for hours.

::: figure fig:bub-gas-curve-liquid-curve {fig=t6-12-gas-curve-liquid-curve width=1}
One bubble column, two curves of residence time, each on its own clock. The liquid is close to a stirred tank (@der:rtd-tank-curve), the gas is close to a tube (@sec:rtd-row). A model.
:::

So for the liquid you compute with the equation of the tank, and for the gas with that of the tube. In a packed column both are close to a tube, and they run against each other. This is why it can clean a gas so far (@sec:abx-each-nine). A fully stirred liquid cannot do that, for its outflow is as rich as all the rest of it.

The gas brings a third question. A bubble that reaches the top has oxygen left in it. In our sums the gas did not get poorer on the way, and $c_\mathrm{s}$ was one number. In a high tank, or with a hungry liquid, this is not true. Then $c_\mathrm{s}$ falls from the bottom to the top, and you compute slice by slice.

::: figure fig:bub-check-choose {fig=t6-12-check-choose width=1}
Three tasks, P, Q and R, with the Hatta number and the state of the bulk. All are invented.
:::

::: check chk:which-vessel-for-it
1. Choose a vessel for each task of @fig:bub-check-choose, a bubble column or a column with a film.
2. A reaction has Ha = 6. The firm wants to double the output by filling the bubble column higher, with the same air. The number of bubbles stays as it was. What will happen?
3. Why does the film column of our model lose so badly at small Ha, though it has more surface?
:::
