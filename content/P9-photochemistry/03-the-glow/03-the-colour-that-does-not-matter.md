---
title: The Colour That Does Not Matter
---

Take out your first prediction. Violet light goes in, then blue light. Which glow is bluer?

The violet photon is the larger one, and it is tempting to give it the bluer glow. A ball that falls from a higher shelf hits the floor harder, after all. But a molecule is not a ball in free fall. It falls down a staircase, and it stops on one step for a long rest.

## Two ways up, one way down {#sec:glo-two-ways}

Many dyes have more than one band in their absorption. The band to the far blue belongs to a higher state, S₂ or S₃. A molecule that takes such a photon arrives high up. What happens next is quick. The levels up there lie close to each other. The cloud slides over from S₂ to S₁ without light, and the neighbours take the shaking (this is the internal conversion of Chapter 2). After some picoseconds the molecule sits on the lowest rung of S₁.

And there it has forgotten everything.

::: figure fig:glo-two-ways {fig=p9-03-two-ways-up-one-way-down width=1}
Two ways up and one way down. The violet photon ends in S₂, and the blue one ends in S₁. Both molecules cool down to the same rung. From there on nobody can tell them apart.
:::

The glow starts from this rung, whichever way the molecule came. So it has the same colour, the same shape and the same lifetime. The large photon only leaves more heat behind.

::: law law:glo-kasha (Kasha's rule) {evidence=xp:glo-shadow lean="none: a rule from experience, with exceptions"}
Molecules in a liquid or a solid glow, in nearly all cases, only from the *lowest* excited state of their kind of spin. This is **Kasha's rule** [@kasha1950; @wikipediakasha2026]. So the shape of a glow does not depend on the colour of the light that went in.
:::

Michael Kasha wrote the rule down in 1950. A second rule goes with it, and it has the name of Sergey Vavilov: the *quantum yield* does not depend on the colour that goes in either. This says a little more. Kasha's rule says that those who glow, glow from S₁. The rule of Vavilov says that nobody gets lost on the way from S₂ to S₁. Both have exceptions [@wikipediakasha2026].

::: example ex:glo-second-band (The price of the second band)
*The question.* Quinine takes light at 347.5 nm and, in a second band, at 250 nm. It glows at 450 nm in both cases. How much heat does it leave behind each time?

*Work.* A mole of photons of 250 nm brings $119{,}627/250 = 479$ kJ. A mole of 450 nm takes 266 kJ away. So 213 kJ stay behind, which is 44 percent. For 347.5 nm it was 78 kJ and 23 percent.

*Look back.* The glow is the same, and the heat is nearly three times as large. The extra 134 kJ/mol paid for a trip to the second floor and back. A lamp maker who wants light and no heat takes the *longest* wavelength that the dye still takes well.
:::

## The shadow of the absorption {#sec:glo-shadow}

If the colour going in does not change the *shape* of the glow, what does it change? The *strength*. A dye takes blue light better than violet light, or the other way round, and it can glow only with photons that it has taken.

This gives a neat way to measure. Set the detector to one colour of the glow and leave it there. Now turn the colour that goes in, step by step, and write down how strong the glow is. The curve that you get is called an *excitation spectrum*. It is the absorption, seen through its effect, like a person seen by his shadow on a wall.

::: figure fig:glo-shadow {fig=p9-03-excitation-is-a-shadow width=1}
The blue protein, lit with four colours of the same number of photons. Left: the four glows. They have one shape and four heights. Right: the four heights, set over the colour that went in, lie on the excitation spectrum. The curves are measured [@fpbasespectra2026], and the four glows are drawn from them with Kasha's rule.
:::

::: experiment xp:glo-shadow (Every excitation spectrum is a test)
The curves "in" of our three proteins were measured in this way, and not with the light that is missing [@fpbasespectra2026]. That such a curve looks like an absorption at all is the evidence for both rules together. If a photon of 435 nm gave another glow than one of 454 nm, or were lost more often, the curve would lean to one side. In 1852 Stokes already saw quinine shine with the same pale blue, whether the last violet or the invisible light beyond it fell on the tube [@stokes1852, page 468].
:::

Why should one measure a shadow if the person can be seen? For three reasons. The shadow is there even when the solution is so thin that no gap in the light can be seen (@sec:glw-missing). It shows only what *glows*, so a dirty solution can give a clean curve. And if shadow and person do *not* agree, you have learned something: there is a second substance in the flask, or the rule of Vavilov is broken.

## A race that S₂ cannot win {#sec:glo-race}

Why does S₂ not glow? It could. The arrow from S₂ to S₀ is allowed, and it may even be the stronger one. But it has no time.

Count the fates, as in Chapter 2. Suppose that S₂ would shine with the rate constant $5 \times 10^{8}\ \mathrm{s^{-1}}$, which is a good speed for a dye. And suppose that it slides over to S₁ within one picosecond, with $1 \times 10^{12}\ \mathrm{s^{-1}}$. Then the share that shines from S₂ is

$$ \frac{5 \times 10^{8}}{5 \times 10^{8} + 1 \times 10^{12}} = 0.0005 . $$

Five photons for ten thousand molecules. The rest arrives in S₁. There the same race has another end, for the gap down to S₀ is wide, and to cross it without light is slow. Now the glow has its nanoseconds.

::: figure fig:glo-race {fig=p9-03-race-from-the-second-floor width=1}
The streams of ten thousand molecules that begin in S₂. The width of a stream is a number of molecules. The stream of light from S₂ would be too thin to see, so it is drawn wider than it is. The rate constants are the invented ones of the text.
:::

So the rule is no law of nature. It is the result of a race between a narrow gap and a wide one, and the narrow gap usually wins by a factor of a thousand. This tells you where to look for exceptions: *look for a molecule with a wide gap between S₂ and S₁.*

## Two that break it {#sec:glo-exceptions}

::: figure fig:glo-exceptions {fig=p9-03-known-exceptions width=1}
One that obeys and two that do not. For each one: how it goes up, how it comes down, and what this breaks. The gaps are only drawn.
:::

*Azulene* is a blue hydrocarbon of two rings that share a side, one with five and one with seven carbon atoms. It shines from S₂. From S₁ nobody has seen it shine at room temperature. The gap between the two is about 14,000 cm⁻¹, which is the energy of a photon of red light. That is too wide to slide over quickly. And from S₁ it falls to the ground state without light, at a great speed [@dunlop2023]. So azulene does the opposite of what we have learned, and for the same reason.

*Benzene vapour* breaks the rule of Vavilov. Its yield depends on the colour that goes in [@wikipediakasha2026]. A molecule in a thin gas has no neighbours to cool it. What it got from a larger photon it keeps for a long time, and with much shaking other ways out open up.

We have looked for these two in open sources and have read what is said there. There are more, and each year somebody finds one.

::: figure fig:glo-check-lamps {fig=p9-03-check-two-lamps-one-dye width=1}
For @chk:glo-two-lamps. Left: the absorption of an invented dye, with two lamps. Right: four pairs of curves, one curve for each lamp.
:::

::: check chk:glo-two-lamps
Two lamps give the same number of photons. Lamp A has 340 nm and lamp B has 420 nm. The solution is thin.

1. Which of the four pairs in @fig:glo-check-lamps do you expect, if the dye keeps both rules?
2. Which pair would you get if the dye kept Kasha's rule and broke the rule of Vavilov?
3. In which of the two lights does the solution get warmer, for each photon that is taken?
:::
