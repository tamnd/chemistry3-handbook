---
title: Light, and strong enough
---

The first friend has lost the bet. But he is a careful man, and he has cut his pole of steel all the same, 7.2 mm thick. He lays it on the supports, hangs the bucket in the middle, and it bends by a little more than the 10 mm that he computed. He takes the bucket away, and the pole stays bent.

What went wrong? The formula was right, as long as the steel springs back. We never asked it whether the steel can *bear* the bending.

## Where a pole works {#sec:idx-where}

Go back into the bent pole. In the middle of the section nothing happens. Further out the stress grows in proportion to the distance, up to its largest value at the skin.

::: figure fig:idx-stress-across {fig=m3-05-where-the-pole-works width=1}
The stress across a bent pole. The outer tenth of the radius has 19 percent of the mass, and it gives 34 percent of the stiffness.
:::

So a pole gives way at the skin first, in the middle of its length, where the load sits. For our case, two supports and a load in the middle, the books on beams give the stress there as

$$
\sigma = \frac{F L r}{4 I} = \frac{F L}{\pi r^3}.
$$ {#eq:idx-skin}

Check the unit: $\unit{N}\times\unit{m}/\unit{m^3} = \unit{N/m^2}$. And now put the first friend's pole in.

::: example ex:idx-second-limit (Does the steel stay straight?)
*The pole of steel 1025 has the radius 3.59 mm, and it carries 100 N on 0.50 m. Its yield strength is 248 MPa [@milhdbk1994a]. Does it come back? And what about the other poles of the bet?*

*Do.*

$$\sigma = \frac{100 \times \qty{0.50}{}}{\pi \times (\qty{3.59e-3}{})^3}\ \unit{N/m^2} = \qty{344}{MPa}$$

This is far above 248 MPa. The skin yields, and the pole stays bent.

| Pole that is stiff enough | Diameter / mm | Stress at the skin / MPa | It bears / MPa | |
| --- | ---: | ---: | ---: | --- |
| steel 1025 | 7.2 | 344 | 248 | stays bent |
| titanium alloy Ti-6Al-4V | 8.3 | 220 | 827 | fine |
| aluminium alloy 6061-T6 | 9.4 | 154 | 248 | fine |
| magnesium alloy AZ31B-H24 | 10.4 | 112 | 200 | fine |
| lodgepole pine | 15.5 | 34 | 65 | fine |
| carbon fibre in resin | 7.4 | 320 | 1240 | fine |

*Look back.* All six carry the same load and bend equally far. Still the stress in the stiff ones is much larger. Why? A stiff material needs less thickness, and a thin pole has little skin to share the load.
:::

You may find this odd. Steel is a *strong* metal, isn't it? This one is not. It is a soft kind of steel, and it has the same yield strength as our aluminium alloy, 248 MPa. Other steels bear several times more [@wikipediatensilestrength2026], and their modulus is nearly the same. So the word "steel" tells you the stiffness, and it does not tell you the strength.

## The strong pole {#sec:idx-strong}

Now we make the strength the only limit, and forget the 10 mm for a moment.

::: derivation der:idx-strong-pole (The lightest pole that is strong enough) {lean="none: algebra with positive numbers, the beam formula is stated"}
*The limit gives the free size.* The stress at the skin may just reach $\sigma_\mathrm{y}$. From @eq:idx-skin,

$$r = \left(\frac{FL}{\pi\sigma_\mathrm{y}}\right)^{1/3}.$$

*The aim.* $m = \rho\,\pi r^2 L$.

*Put the first into the second.*

$$
m = \pi^{1/3} F^{2/3} L^{5/3} \cdot \frac{\rho}{\sigma_\mathrm{y}^{2/3}}
$$ {#eq:idx-strong-pole}
:::

The free size has gone again, and it has left another root behind. The index for a pole that must be strong and light is

$$
M_4 = \frac{\sigma_\mathrm{y}^{2/3}}{\rho}.
$$ {#eq:idx-m4}

On a map of strength against density the line for it has the slope 3/2.

::: figure fig:idx-strength-map {fig=m3-05-strength-on-a-map width=1}
Strength against density, with the line of the slope 1.5 through steel 1025. For the metals the strength is the stress at which they stay bent. For the woods it is the stress at which they break when they are bent, and for ceramics and for the fibres in resin the stress at which they break in a pull. So compare the kinds with care.
:::

Look how the dots have moved. On the map of stiffness the metals sit close together. Here copper, with 70 MPa, lies far below the titanium alloy, with 827. The strength of a metal depends on what somebody did to it, by alloying, rolling or heating. The modulus depends on the bonds, and those hardly care.

And look at glass and concrete. In a pull concrete bears 2 to 5 MPa. A ceramic has strong bonds, but it also has small cracks, and a crack opens in a pull. That is the subject of the fracture toughness (@def:tou-fracture-toughness), and no line on *this* map shows it.

## Two limits at once {#sec:idx-two-limits}

A real pole has both limits. It must be stiff *and* it must be strong. How do you compute this?

You do both. Compute the mass that the stiffness needs, and compute the mass that the strength needs. Then take the larger one. A pole that is thick enough for the hungrier limit is thick enough for the other one as well.

::: figure fig:idx-two-limits {fig=m3-05-two-limits width=1}
The two masses for six materials. The longer bar is the true mass of the pole.
:::

For steel the strength asks for a diameter of 8.0 mm and a mass of 198 g, and the stiffness only for 159 g. So the true pole of steel has 198 g. For the five others the stiffness is the hungrier one, and nothing changes. The bet has become even clearer: pine has 22 percent of the mass of steel.

One warning. We compute right up to the edge, so that a pole of 198 g just does not yield. Nobody builds like this. A load can come with a jerk, a stick can have a knot, and a table can be wrong. Engineers keep a distance from each limit, and they write it down. In this chapter all masses are masses at the edge.

## When the load grows {#sec:idx-load}

Which limit is the hungrier one is no property of a material. It belongs to the job as well. Suppose the tent becomes a larger one, and the load grows, while the length and the 10 mm stay. In @eq:idx-pole the stiffness $S = F/\delta$ grows with the load, and the mass grows as $F^{1/2}$. In @eq:idx-strong-pole it grows as $F^{2/3}$. The second one is faster. It begins lower, and one day it overtakes.

::: figure fig:idx-load {fig=m3-05-load-grows-limit-changes width=1 interactive=load-grows-limit-changes}
A pole of the aluminium alloy, 0.50 m long, that may bend by 10 mm. Up to about 670 N the stiffness decides, and above it the strength. In the moving figure you choose the load and the metal.
:::

For the aluminium alloy it happens near 670 N. For the soft steel it has already happened at 27 N. This is a rule to keep: *light loads ask for stiffness, and heavy loads ask for strength.* A fishing rod, a glasses frame and a shelf are chosen by how they bend. The hook of a crane is chosen by what it bears.

::: check chk:idx-limit
::: figure fig:idx-check-limit {fig=m3-05-check-which-limit width=1}
Four parts and four worries.
:::

1. Fill in the last column of @fig:idx-check-limit.
2. The pole of pine has a stress of 34 MPa at its skin and bears 65 MPa. Somebody doubles the load, and makes the pole thicker so that it again bends by 10 mm. Does the stress at the skin double?
3. Two steels have yield strengths of 248 and 800 MPa and the same modulus. For which of the two poles, the one with 10 N or the one with 1000 N, is it worth paying for the better one?
:::
