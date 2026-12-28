---
title: Across a boundary
---

Bubbles rise in a fish tank, and oxygen goes from the air into the water. Until now our vapour stayed in one gas from side to side. Oxygen has to change the house. What does its profile look like at the door?

## Agreed, and not equal {#sec:mfx-jump}

Take a closed bottle with water and air at 25 °C, and wait for some days. Everything is at rest. Now count the oxygen in a litre of the air and in a litre of the water. In the air there is thirty times as much. So the concentrations are far apart, and still nothing goes from the one to the other.

What is equal, then? You know it from Volume P3: the [[chemical-potential|chemical potential]]. A molecule of oxygen is held badly by water. So a few of them in the water are as ready to leave as thirty times as many in the air. At rest, as many go in as come out.

::: figure fig:mfx-jump-at-the-boundary {fig=t2-04-jump-at-the-boundary width=1}
Four gases in air and in water at 25 °C, at rest. The concentration in the air is set to 1 for each. In the water it is lower or higher, and the jump belongs to the gas. The scale goes in steps of ten.
:::

::: figure fig:mfx-no-jump-in-potential {fig=t2-04-no-jump-in-potential width=1}
Oxygen on its way from air into water, drawn twice. The concentration jumps at the boundary. The chemical potential does not: it falls all the way and has no step.
:::

The ratio of the two concentrations at rest has a name in this chapter. The *solubility ratio* is $s = c_\mathrm{water}/c_\mathrm{air}$. It is Henry's law (@law:mix-henry) in another dress, and it has no unit.

| Gas at 25 °C | $s$ | In words |
| ------------ | ---: | --- |
| oxygen | 0.032 | thirty times less in the water |
| carbon dioxide | 0.84 | nearly the same in both |
| ammonia | 1,460 | nearly all in the water |

The numbers come from measured constants of Henry [@sander2023]. For ammonia and carbon dioxide they count only the dissolved molecules and not what these make with water.

When something is on its way, air and water as a whole do not agree. But right at the boundary they do.

::: definition def:mfx-interface-equilibrium (Equilibrium at the boundary) {lean="none: a definition"}
Two phases touch, and a substance crosses from one to the other. We speak of **equilibrium at the boundary** if the two thin layers that touch each other agree, although the rest does not. There the chemical potential of the substance is the same on both sides. *The concentration jumps by the factor $s$, and the potential does not jump.*
:::

Why may we say this? Think of the clock. The two layers at the boundary have no distance between them, so they need no time. Molecules cross the surface in huge numbers in both directions, and the net flux is a tiny difference of the two streams. This is a good model for clean surfaces. A film of grease or a skin of soap on the water can break it.

## Two films in a row {#sec:mfx-two-films}

On each side of the boundary lies a thin layer that no stirring reaches: a still film of air and a still film of water (@fig:mfx-two-films). The thicknesses are $\delta_\mathrm{g}$ and $\delta_\mathrm{w}$, and the coefficients are $D_\mathrm{g}$ and $D_\mathrm{w}$. Beyond the films everything is mixed, with $c_\mathrm{g}$ in the air and $c_\mathrm{w}$ in the water.

::: figure fig:mfx-two-films {fig=t2-04-two-films width=1}
Two still films and one boundary. The same flux goes through both. In each film the line is straight, and at the boundary the concentration jumps. Drawn for a gas with $s$ = 2.
:::

::: theorem thm:mfx-two-films (Two films) {lean="none: a balance over a model with two films, not a statement of mathematics alone"}
A gas goes through a film of air and then through a film of water, with equilibrium at the boundary and no reaction. In the steady state the flux is
$$ J = \frac{c_\mathrm{g} - c_\mathrm{w}/s}{\dfrac{\delta_\mathrm{g}}{D_\mathrm{g}} + \dfrac{\delta_\mathrm{w}}{s\,D_\mathrm{w}}} . $$ {#eq:mfx-two-films}
:::

::: derivation der:mfx-two-films (Two resistances and a jump) {for=thm:mfx-two-films lean="none: the steps are balances of a model"}
1. Call the concentrations at the boundary $c_\mathrm{g}'$ in the air and $c_\mathrm{w}'$ in the water. Nothing stays at the boundary, so the flux is the same in both films:
$$ J = \frac{D_\mathrm{g}}{\delta_\mathrm{g}}(c_\mathrm{g} - c_\mathrm{g}') = \frac{D_\mathrm{w}}{\delta_\mathrm{w}}(c_\mathrm{w}' - c_\mathrm{w}) . $$
2. The two layers agree: $c_\mathrm{w}' = s\,c_\mathrm{g}'$.
3. Read each film as a difference:
$$ c_\mathrm{g} - c_\mathrm{g}' = J\,\frac{\delta_\mathrm{g}}{D_\mathrm{g}} , \qquad c_\mathrm{g}' - \frac{c_\mathrm{w}}{s} = J\,\frac{\delta_\mathrm{w}}{s\,D_\mathrm{w}} . $$
In the second one we divided by $s$. This turns water into "what the air would have, if it agreed with this water".
4. Add the two lines. The concentration at the boundary drops out.
:::

This is the wall with two layers from @sec:cdc-series, with one new thing in it. You may not subtract $c_\mathrm{w}$ from $c_\mathrm{g}$. They are not in the same currency. First change the money, with the rate $s$, and then subtract.

## Which side holds back? {#sec:mfx-who-holds-back}

The two resistances can be far apart. Take 1 mm of still air and 0.1 mm of still water. These are our round numbers for a quiet surface.

::: example ex:mfx-gas-into-water (Carbon dioxide into a pond)
A pond has no carbon dioxide in it, and the air has 0.04 percent. How much goes in, and which film decides? Take 25 °C, $D_\mathrm{g} = 1.60\times10^{-5}$ and $D_\mathrm{w} = 1.92\times10^{-9}$ m²/s [@wikipediadiffusivity2026].

*The film of air.* $\delta_\mathrm{g}/D_\mathrm{g} = 10^{-3}/(1.60\times10^{-5}) = 63$ s/m.

*The film of water.* $\delta_\mathrm{w}/(s\,D_\mathrm{w}) = 10^{-4}/(0.84\times1.92\times10^{-9}) = 62{,}000$ s/m.

*The flux.* The air has $40.9\times0.0004 = 0.0164$ mol/m³. So
$$ J = \frac{\qty{0.0164}{mol/m^3}}{\qty{6.2e4}{s/m}} = \qty{2.6e-7}{mol/(m^2 s)} , $$
or one gram of carbon dioxide for a square metre in a day.

*Look back.* The water holds back a thousand times more than the air. Wind that only made the film of air thinner would change nothing. Wind that makes waves does help, because it stirs the *water*. In a real pond the gas also reacts with the water, and that is a story for Volume E2.
:::

::: figure fig:mfx-who-holds-back {fig=t2-04-who-holds-back width=1}
The share of each film in the whole resistance, for 1 mm of air and 0.1 mm of water at 25 °C. For oxygen and carbon dioxide the water decides. For ammonia both count.
:::

The jump makes the difference (@fig:mfx-who-holds-back). A gas that water hardly takes, like oxygen, has a small $s$, and the film of water is a high wall. For ammonia $s$ is large. A little ammonia in the air can fill the water richly, so the film of water is no trouble any more. With still more soluble gases the air decides.

And water itself, when it dries? It needs no way through the water, because water is everywhere. So all the resistance is in the air. That is why wind dries a cloth.

*Before you stir, ask which side holds back.* It costs nothing to ask. A machine that stirs the wrong side costs money each day.

## More boundary {#sec:mfx-more-boundary}

If the film is as thin as it can get, one thing is left: more surface. One litre of air as a single ball has a surface of 0.05 m². The same litre as bubbles of 2 mm has $6V/d = 6\times0.001/0.002 = 3$ m². That is why a pump in a fish tank makes many small bubbles, and why the towers of Chapter 10 are full of small rings (@fig:mfx-bubble-and-foam).

::: figure fig:mfx-bubble-and-foam {fig=t2-04-bubble-and-foam width=1}
The same litre of gas three times: as one bubble, as bubbles of 2 cm, and as bubbles of 2 mm. The surface grows in the same way as the size falls.
:::

A leaf does it with holes. Its skin is waxy and lets hardly any water through. In it are pores, 10 to 80 µm long and a few to 50 µm wide, and two cells can close each of them [@wikipediastoma2026]. Carbon dioxide comes in through them, and vapour goes out (@fig:mfx-leaf-pores).

::: figure fig:mfx-leaf-pores {fig=t2-04-leaf-pores width=1}
A pore in the skin of a leaf, cut open. It is a short tube with still gas, and two gases cross it in opposite directions. A drawing, not to scale.
:::

A pore is a short glass of Section 4.2. Both gases walk through the same film. For water the difference is large, from full air in the leaf to 50 percent outside: 0.48 mol/m³ at 20 °C. For carbon dioxide it is at most 0.017 mol/m³, all that the air has. With the two coefficients of 2.4 and 1.6 × 10⁻⁵ m²/s
$$ \frac{J_\text{water}}{J_\text{carbon dioxide}} = \frac{\qty{2.4}{}\times\qty{0.48}{}}{\qty{1.6}{}\times\qty{0.017}{}} \approx 40 . $$
So a leaf pays at least forty molecules of water for each molecule of carbon dioxide. No plant can bargain with the coin. It can only choose when to open the door.

::: figure fig:mfx-check-jump {fig=t2-04-check-jump width=1}
For the first check question. A gas with $s$ = 3 goes from the air into the water. The half for the water is missing.
:::

::: check chk:across-a-boundary
1. Copy @fig:mfx-check-jump and draw the missing half. Where does the line in the water begin, and which way does it slope?
2. A bottle has stood closed for a week. The water in it has 0.26 mol/m³ of oxygen, and $s$ = 0.032. What is the concentration in the air over it?
3. A gas has $s$ = 100,000. You want it to go into water faster. Do you blow over the water, or do you stir it?
4. A pump sends 1 L of air into a tank as bubbles of 4 mm. What is their surface together?
:::
