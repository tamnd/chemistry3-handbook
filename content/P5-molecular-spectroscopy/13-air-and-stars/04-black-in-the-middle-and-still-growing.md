---
title: Black in the Middle, and Still Growing
---

## A good objection {#sec:sky-good-objection}

"In the middle of the band no light of the ground gets through. A black window does not get blacker with a second coat. So more carbon dioxide can do nothing."

Take this objection seriously, because its first sentence is true. In the middle the optical depth of the whole air is about 1100 in our model. Of the light of the ground nothing arrives. And in Chapter 10 you saw a line that was black in the middle and did not get deeper with more gas.

But you also saw what the line did in its place. It got wider.

## Wings that fall evenly {#sec:sky-wings}

How strong is the band at some distance from its middle? One finds the answer by smoothing the thousands of lines of the bend. The strength falls to both sides, and it does so in a simple way: *for each step of 8 cm⁻¹ it falls to one half* [@jeevanjee2020]. Eight steps out, at 64 cm⁻¹ from the middle, it is 256 times as weak. On a scale of equal factors this is a tent with straight sides (@fig:sky-wings).

::: figure fig:sky-wings {fig=p5-13-wings-that-fall-evenly width=1}
The optical depth of the whole air for the bend of carbon dioxide, smoothed, for 420 ppm. One mark of the upright scale is a factor of ten. Where the tent stands above the line of one, the ground is hidden. Calculated with the numbers of our small model [@jeevanjee2020].
:::

Why evenly? A line that stands far from the middle belongs to a molecule that turns fast, or to one that bends already before the light comes. Such molecules are rare in cold air, and the factor of Boltzmann makes them rarer by equal factors for equal steps of energy. The real band is rougher than a tent. It has side bands and gaps between the lines, but the sides are straight in the mean.

Now double the gas. Every optical depth is twice as large. On a scale of factors the whole tent moves up by the same small piece, and *its feet move outward, by 8 cm⁻¹ on each side*. Double again, and they move by 8 once more (@fig:sky-each-doubling).

::: law law:sky-wings-and-logarithm (Wings and the logarithm) {evidence=lab:sky-last-stop lean="none: the derivation is in the text"}
When the strength of a band falls by equal factors for equal steps away from its middle, its black part grows by the same piece for each doubling of the gas. If the strength falls to $1/\mathrm{e}$ within $\ell$, the edge lies at
$$ \Delta_\text{edge} = \ell\,\ln\tau_0 , $$ {#eq:sky-edge}
where $\tau_0$ is the optical depth of the whole air in the middle of the band.
:::

::: derivation der:sky-logarithm (From even wings to a logarithm) {lean="none: solving an equation with one exponential"}
At the distance $\Delta$ from the middle the whole air has the optical depth $\tau_0\,\mathrm{e}^{-\Delta/\ell}$. The edge is where this is one:
$$ \tau_0\,\mathrm{e}^{-\Delta/\ell} = 1, \quad\text{so}\quad \Delta = \ell\ln\tau_0 . $$
$\tau_0$ goes in step with the amount of the gas. Put $2\tau_0$ in its place:
$$ \ell\ln(2\tau_0) = \ell\ln\tau_0 + \ell\ln2 . $$ {#eq:sky-doubling}
The new piece is $\ell\ln2$, and the old amount has gone out of it. For the bend of carbon dioxide $\ell$ is 11.5 cm⁻¹, and $\ell\ln2$ is 8.0.
:::

::: figure fig:sky-each-doubling {fig=p5-13-each-doubling-one-step width=1}
The edge of the black part against the amount of carbon dioxide. Below, a normal scale: the curve gets flatter. Above, a scale of doublings: it is a straight line. Calculated with @eq:sky-edge.
:::

Where does the logarithm come from? Not from the climate and not from a fit. It comes from the shape of the wings. A gas with other wings has another law. And a gas of which there is so little that $\tau_0$ is far below one has no black part at all. There twice the gas takes twice the light. This is one reason why a rare gas with a band in the window counts so much for each molecule.

## The middle also moves {#sec:sky-middle-moves}

Until now we asked only: ground or no ground? But inside the black part the last stop moves as well. Take our small model and look where $\tau$ = 1 lies, for a mean day.

| Distance from the middle in cm⁻¹ | 280 ppm | 420 ppm | 560 ppm |
| ---: | --- | --- | --- |
| 0 | 22.4 km, 219 K | 23.7 km, 220 K | 24.7 km, 221 K |
| 40 | 11.4 km, 217 K | 12.7 km, 217 K | 13.6 km, 217 K |
| 60 | 5.5 km, 253 K | 6.9 km, 243 K | 7.9 km, 237 K |
| 70 | 2.1 km, 274 K | 3.7 km, 264 K | 4.8 km, 257 K |
| 80 | the ground, 288 K | 0.2 km, 287 K | 1.4 km, 279 K |

Read each line from left to right. *Everywhere* the last stop climbs. On the flanks, at 60 to 80, it climbs into colder air, and less light leaves. At 40 it climbs through air that has one temperature, and nothing changes. In the middle it climbs in the high air, where it gets warmer with the height, and a little *more* light leaves.

So the person with the black window is right about a piece of the band from about 20 to 40 cm⁻¹ on each side. Exactly in the middle the effect even goes the other way. All that counts happens on the flanks, and the flanks move on (@fig:sky-change-amount).

::: figure fig:sky-change-amount {fig=p5-13-change-the-amount width=1 interactive=change-the-amount}
The temperature of the last stop around 667 cm⁻¹ for a mean day, with 420 ppm. In the moving figure you choose the amount: the bite does not get deeper, it gets wider. Calculated with a small model that has only carbon dioxide in it, no water, no ozone and no clouds.
:::

::: figure fig:sky-saturated {fig=p5-13-saturated-is-not-finished width=1}
The right side of the bite for 280 and for 560 ppm. The shaded piece between the two curves is what a doubling changes. In the flat bottom there is none. Calculated with the same model.
:::

The objection is common. Jean-Louis Dufresne and three colleagues say so in the abstract of a paper of 2020, and they call it wrong. They computed the parts, too: about nine tenths of what more carbon dioxide does today comes from the *height* from which the light leaves, and only the small rest from light that was let through before [@dufresne2020].

## What this chapter does not say {#sec:sky-belongs-to-e2}

You now have a width in cm⁻¹, heights and temperatures. How many watts a square metre loses less, what the ground does then, how water and clouds answer, and what people have to do with the 420 ppm: these are other questions, with other data and other doubts. E2 Chapter 6 goes through them one by one. From the molecule you get the first link of the chain, and it is a firm one. *Each doubling counts about the same.* The paper of Romps and two others gives the same reason for it, in the title and in the text [@romps2022].

::: check chk:sky-half-or-double
@fig:sky-check-amount shows the bite for three amounts of carbon dioxide, calculated with the same model. Curve B belongs to 280 ppm.

1. Which curve belongs to the largest amount?
2. The edges of A and B are 8 cm⁻¹ apart. How much gas belongs to A?
3. The edges of B and C are 16 cm⁻¹ apart. How much gas belongs to C?
4. Somebody says: "All three are equally cold at the bottom, so all three gases do the same." What do you answer?
:::

::: figure fig:sky-check-amount {fig=p5-13-check-half-or-double width=1}
For @chk:sky-half-or-double. The temperature of the last stop on the right side of the band, for three amounts.
:::
