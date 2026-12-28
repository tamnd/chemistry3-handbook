---
title: Liquids that do not obey
---

Turn a bottle of ketchup upside down. Nothing comes. Shake it, and too much comes. Has this liquid one viscosity? Which one?

## Four curves {#sec:vsc-four-curves}

Put each liquid between two plates and draw the stress against the shear rate. For water and syrup it is a straight line through zero. A liquid of this kind is called a *Newtonian* liquid. There are others (@fig:vsc-four-curves).

::: figure fig:vsc-four-curves {fig=t2-02-four-curves width=1}
Four liquids between two plates. A: the straight line of water. B: a liquid that gets thinner when it is sheared faster. C: one that gets thicker. D: one that needs a push before it starts. The curves are invented, and their forms are what counts.
:::

For such liquids we keep the word viscosity, and we say at which shear rate it was measured: $\eta = \tau_\mathrm{s}/\dot\gamma$, where $\dot\gamma$ is the shear rate. In the graph this is the slope of the line from zero to the point, and not the slope of the curve.

::: definition def:vsc-shear-thinning (Shear thinning) {lean="none: a definition"}
A liquid shows **shear thinning** when its viscosity falls while the shear rate grows. When the viscosity grows, it is called shear thickening.
:::

Curve B is the most common one. Paint, ketchup, whipped cream, blood and many solutions of polymers belong to it. Liquids of small molecules do not, and neither does sugar water [@wikipediashearthinning2026]. That is why the lab of this chapter works with syrup.

::: figure fig:vsc-long-chains-line-up {fig=t2-02-long-chains-line-up width=1}
Long chains in a liquid. At rest they lie as coils and hook into each other. In a fast flow they come apart and line up. Drawing, not a computation.
:::

What do the molecules do? Long chains lie in a tangle. A slow flow must drag the tangle along. In a fast flow the chains come apart and line up with the flow, and layers slide past each other with less trouble (@fig:vsc-long-chains-line-up). When the flow stops, the tangle comes back.

> **How to read a power.** Many curves of type B are nearly straight when both axes go in steps of ten. Then $\tau_\mathrm{s} = K\,\dot\gamma^{\,n}$ with two numbers for each liquid. For $n = 1$ this is Newton's law with $K = \eta$. For $n = 0.5$ a hundred times the shear rate gives ten times the stress, so the viscosity is ten times smaller. This is a fit. It fails at both ends, where the viscosity stays the same.

## A crowd that locks {#sec:vsc-crowd}

Curve C is rare, and you may have held it in your hands. Starch from maize with a little water runs slowly through your fingers. Hit it, and it is hard like a wall.

::: figure fig:vsc-starch-crowd {fig=t2-02-starch-crowd width=1}
Grains of starch in water. Pushed slowly, they find the way past each other, with water between them. Pushed fast, they jam in chains and lock. Drawing, not a computation.
:::

There are so many grains that each has hardly any water around it. When the push is slow, the water has time to flow between them, and they slip past each other. When the push is fast, grains come together in chains, like logs in a river or cars in a street, and the chains hold for a moment [@wikipediadilatant2026]. Then the push is gone, and the starch runs again.

## Liquids with a start {#sec:vsc-start-stress}

Curve D does not begin at zero. Below some stress nothing flows at all. We call it the *start stress* $\tau_0$, and books also say yield stress. Above it the liquid runs:
$$ \tau_\mathrm{s} = \tau_0 + \eta_\mathrm{p}\,\dot\gamma . $$ {#eq:vsc-bingham}
Eugene Bingham wrote it down in 1916. Toothpaste and mayonnaise are like this [@wikipediabingham2026]. He worked in the laboratory that also measured our syrup. Toothpaste lies on the brush and does not run into it, because its own weight makes less stress than the start stress.

How thick a layer can stay on a wall? You have the formula already. At the wall a film has the stress $\rho g\delta$. If this is smaller than $\tau_0$, the film does not run at all.

::: example ex:vsc-start-stress (How thick may the paint be?)
A paint has 1300 kg/m³ and a start stress of 2.0 Pa. Both are our own numbers. Up to which thickness does it stay on an upright wall? The film begins to slip when $\rho g\delta = \tau_0$, so
$$ \delta = \frac{\qty{2.0}{}}{1300\times\qty{9.81}{}}\ \text{m} = \qty{0.16}{mm} . $$

*Look back.* It has nothing to do with the viscosity. Below this thickness the paint does not run slowly. It does not run.
:::

So a good wall paint has two gifts. Under the brush the shear rate is high, and the paint gets thin and easy to spread. On the wall it is thick again and does not drip [@wikipediashearthinning2026]. With only @eq:vsc-film-mean the painter of @fig:vsc-paint-and-runs would never win.

Look at the pipe once more. In the middle of a pipe the stress is zero (@eq:vsc-pipe-stress). A liquid with a start stress cannot flow there, so its core goes as one solid plug, and only a layer at the wall is sheared. That is how toothpaste comes out of the tube.

> **Before you use a viscosity, ask three questions.** At which temperature? At which shear rate? And has the liquid been stirred just before? Some liquids need minutes until their tangle is back.

::: check chk:liquids-that-do-not-obey
1. Curve B goes through the points (10 in 1/s, 20 Pa) and (100 in 1/s, 60 Pa). How large is the viscosity at each?
2. Which curve of @fig:vsc-four-curves would you like for a hand cream, and which for a car's oil?
3. A film of toothpaste with a start stress of 100 Pa and 1300 kg/m³ hangs on a mirror. How thick may it be?
4. Someone measures ketchup in one flow only and gets 5 Pa s. What does this number tell you?
:::
