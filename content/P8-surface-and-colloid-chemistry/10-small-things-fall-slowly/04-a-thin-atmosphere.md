---
title: A Thin Atmosphere
---

The air has weight, and it does not lie on the ground as a thin layer. It stands over us, dense below and thin above, because its molecules never rest. A crowd of grains in a glass does the same. Only the scale is another: the air halves in 5.9 km [@williams2024], and a crowd of grains does it in some micrometres.

::: figure fig:stl-atmosphere {fig=p8-10-atmosphere-in-a-drop width=1}
Air over a mountain, and grains in a layer of water of 0.1 mm. The two pictures have one rule and two scales. The grains are simulated places by the height law, drawn larger than they are.
:::

## The price of a step up {#sec:stl-price-of-a-step}

Lift a grain by the height $z$. Its weight less the lift of the water is
$$ F = (\rho_\mathrm{p}-\rho)\,g\,\frac{\pi d^3}{6} , $$ {#eq:stl-weight}
so the price of the step is $F z$. Who pays? The warmth of the water does. In each hit it lends and takes back, and what it lends to one motion is about one $k_\mathrm{B}T$. That is $4.1\times10^{-21}$ J at 25 °C. So the question "how high?" becomes a question for a purse: *how high can one lift a grain for one $k_\mathrm{B}T$?*

::: definition def:stl-gravitational-length (Gravitational length) {lean="none: a definition"}
The **gravitational length** of a grain is the height to which one $k_\mathrm{B}T$ can lift it:
$$ l_\mathrm{g} = \frac{k_\mathrm{B}T}{F} = \frac{6\,k_\mathrm{B}T}{\pi\,(\rho_\mathrm{p}-\rho)\,g\,d^3} . $$ {#eq:stl-length}
:::

The third power stands below. Take a grain ten times smaller, and the length grows by a thousand.

::: example ex:stl-length (Four lengths)
How high does the warmth lift the four grains of quartz?

*For 1 µm.* The volume is $5.24\times10^{-19}$ m³. So $F = 1653 \times 9.81 \times 5.24\times10^{-19} = 8.5\times10^{-15}$ N, and
$$ l_\mathrm{g} = \frac{\qty{4.12}{}\times10^{-21}}{\qty{8.5}{}\times10^{-15}}\ \mathrm{m} = \qty{4.9}{}\times10^{-7}\ \mathrm{m} . $$
That is 0.49 µm.

*The others.* For 10 µm the length is 0.49 nm, for 100 nm it is 0.49 mm, and for 10 nm it is 0.49 m.

*Look back.* A grain of 10 µm can be lifted by the width of one molecule. For us, it lies. A grain of 10 nm can be lifted by half a metre, so in a glass it is simply everywhere. Between "always on the floor" and "always everywhere" there is only a factor of a thousand in size. At 0.83 µm the grain is as wide as its own length. This is a good border for the word colloid.
:::

::: figure fig:stl-length-against-size {fig=p8-10-length-against-size width=1}
The gravitational length against the size, for quartz and gold in water. From one end to the other the size changes by a thousand, and the length by a thousand millions. Computed.
:::

## The law of the heights {#sec:stl-height-law}

::: theorem thm:stl-height-law (The height law) {lean="none: follows from the Boltzmann factor, which P6 derives"}
Equal grains in a liquid at rest have found their steady state, and they are so few that they do not disturb each other. Then the number of grains in a litre at the height $z$ is
$$ n(z) = n(0)\,\mathrm{e}^{-z/l_\mathrm{g}} . $$ {#eq:stl-height}
:::

::: derivation der:stl-height-law (From the Boltzmann factor to the height law)
1. A grain at the height $z$ has the energy $\varepsilon = Fz$, more than on the floor.
2. The Boltzmann factor says how many particles stand on the higher step (@eq:bol-ratio): $n(z)/n(0) = \mathrm{e}^{-\varepsilon/k_\mathrm{B}T}$.
3. Put in the energy: $Fz/k_\mathrm{B}T = z/l_\mathrm{g}$. This is @eq:stl-height.
:::

Each step of $l_\mathrm{g}$ divides the crowd by 2.72, and each step of $l_\mathrm{g}\ln 2 = 0.69\,l_\mathrm{g}$ halves it. The law does not say where a grain *is*. It says where the crowd is. A single grain goes all the way up and down, now and then.

::: figure fig:stl-three-views {fig=p8-10-three-views-colloid width=1}
One glass in three views: what you see, what the grains do, and what the symbols say.
:::

You can find the same law without the word energy. A crowd that is dense below spreads upward by its dance, and at the same time each grain falls. In the steady state the two flows cancel at each height. Perrin told it in this way in Stockholm [@perrin1926], and you will do it in @exr:stl-two-flows.

## Perrin's ladder once more {#sec:stl-perrins-ladder}

::: figure fig:stl-ladder {fig=p8-10-ladder-of-perrin width=1}
Perrin's four counts for grains with a radius of 0.212 µm, on a scale that halves with each line. The line is our fit. Measured by Perrin [@perrin1913].
:::

::: example ex:stl-perrin (How many molecules are in a mole?)
Perrin's grains had a radius of 0.212 µm and were 0.2067 g/cm³ denser than the water. Their number halved every 29.3 µm at 20 °C [@perrin1913; @perrin1910]. Now you can weigh a molecule.

*The length.* $l_\mathrm{g} = 29.3/0.693 = 42.3$ µm.

*The pull.* One grain has $\frac{4}{3}\pi\,(0.212\times10^{-6})^3 = 3.99\times10^{-20}$ m³. So $F = 206.7 \times 9.81 \times 3.99\times10^{-20} = 8.09\times10^{-17}$ N.

*The purse.* $k_\mathrm{B}T = F\,l_\mathrm{g} = 3.42\times10^{-21}$ J, so $k_\mathrm{B} = 1.17\times10^{-23}$ J/K.

*The mole.* $N_\mathrm{A} = R/k_\mathrm{B} = 8.314/(1.17\times10^{-23}) = 7.1\times10^{23}$.

*Look back.* Today's number is 6.02, so he was 18 percent too high. The radius counts three times here: an error of 5 percent in it makes 16 percent in the result. And yet, a ruler, a balance and the counting of dots gave the number of atoms in a gram of hydrogen.
:::

::: figure fig:stl-history {fig=p8-10-history-perrin width=1}
Three steps to the law of the heights: Brown saw the dance, Einstein computed it, and Perrin counted.
:::

## When the crowd needs room {#sec:stl-crowd-needs-room}

The law holds for few grains. At the bottom of a glass they are not few. There a grain finds its place taken, and it must stand higher than the law wants. Perrin saw this too: above some percent of the volume his crowds no longer followed the simple law [@perrin1926].

::: figure fig:stl-crowded-bottom {fig=p8-10-crowded-bottom width=1}
Hard balls in a tall box, from the open data of a simulation [@macdowellnoya2026]. The weight is such that $l_\mathrm{g}$ is one diameter. The dots are means over one diameter, and the line is the simple law, drawn through the thin top. Simulated.
:::

In @fig:stl-crowded-bottom the thin top follows the law. Further down the balls are packed, and going deeper makes the crowd hardly any denser. The lowest balls even stand in rows and form a crystal. You will read $l_\mathrm{g}$ from such numbers in @lab:stl-crowded-bottom.

## Back to the bottle {#sec:stl-back-to-the-bottle}

How high would Faraday's gold stand? We do not know the size of his grains. Take 10 nm as a guess, and 19,300 kg/m³ for the gold. Then @eq:stl-length gives 4.4 cm, about half the height of a small bottle. Such grains have fallen as far as they ever will. For 20 nm the length is 5.5 mm, and the red would be a layer at the bottom. For 50 nm it is 0.35 mm.

So the first half of the answer is this: the finest gold has nothing left to fall. Its steady state is a cloud that is as high as the bottle. A bottle is also never fully still, because the room gets warmer and colder, and slow currents stir it.

But this answer has a hidden condition: the grains must stay *single*. If two of them meet and stick, the pair is heavier, and then a third one comes. Eight grains of 10 nm in one lump have the length of a grain of 20 nm. Why did they not stick, in 170 years? The dance does not explain this. It only makes it worse, since it brings the grains together. That is the question of Chapter 11.

::: figure fig:stl-check-sizes {fig=p8-10-check-two-sizes width=1}
Two glasses with grains of one stuff after a long rest. One has grains of 0.2 µm, and the other one has grains of 0.1 µm. In the drawing the halves are not to one scale.
:::

::: check chk:stl-height (Check yourself)
1. Which glass in @fig:stl-check-sizes has the smaller grains? By which factor is its layer higher?
2. The water is replaced by a liquid that is exactly as dense as the grains. What happens to $l_\mathrm{g}$, and what do you see?
3. A crowd halves every 10 µm. What is $l_\mathrm{g}$? Which share is left 40 µm higher?
4. Does the viscosity of the liquid change the height of the layer in the end? Does it change anything?
:::
