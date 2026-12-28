---
title: How to Lose a Sea
---

## Nine millimetres {#sec:vns-nine-millimetres}

The carbon is not the difference, and the brake needs rain. So the question becomes: where is the water of Venus?

::: example ex:vns-water-that-is-left (The water that is left)
*Question.* Near the ground 20 of a million molecules in the air of Venus are water [@nasavenus2024]. Say that this share holds for the whole air. If all of it rained out on a cold planet, how deep would the water stand?

*Work.* Shares by volume count molecules, so first go to mass. Water has 18.0 g/mol, and the mean of the air is 43.45. Over a square metre there are
$$ \qty{1.04e6}{kg} \times 20 \times 10^{-6} \times \frac{\qty{18.0}{}}{\qty{43.45}{}} = \qty{8.6}{kg} . $$
That is a layer of 8.6 mm.

*Compare.* The water of the Earth has a mass of $1.4 \times 10^{21}$ kg [@nasaearth2024]. Spread evenly it is a layer of 2700 m.

*What it means.* The Earth has 300,000 times more water than the sky of Venus. In carbon the two were nearly equal.
:::

::: figure fig:vns-nine {fig=e4-14-nine-millimetres width=1}
All the water of two planets, spread out evenly. On the left there is a finger beside the layer, and on the right a ship on the sea. The two pictures have different scales.
:::

Either Venus never got much water, or it lost it. A sea is heavy, 2700 tonnes over each square metre. How does a planet lose such a thing?

## The lid over our sea {#sec:vns-cold-trap}

First see why the Earth does *not* lose its sea. High up, sunlight has an ultraviolet part with enough energy to break a molecule of water. The hydrogen that comes out is so light that some of it leaves for good. If much vapour reached this height, the sea would trickle away into space.

It does not get there. Air that rises gets colder. At some height between ten and seventeen kilometres it is so cold that nearly all the vapour has turned to ice and fallen back. This layer is called a *cold trap*. It works like the cold lid of a pot: the steam climbs, meets the lid and drips down. What passes is little. The Earth loses about one millimetre of its sea in a million years [@wikipediarunawaygreenhouse2026].

::: figure fig:vns-cold-trap {fig=e4-14-a-cold-trap width=1}
Left, the Earth: a cold layer sends the water back as ice and rain. Right, a planet that has become too warm: the cold layer has moved up and is wet, and light breaks the water above. A drawing, not to scale.
:::

The lid holds as long as the air below is not too warm. In warm air there is more vapour. More vapour carries more heat upward, so the cold layer moves higher and becomes less cold. At some point water gets through. Models call this a moist greenhouse. The sea is still liquid, and it is already leaving.

## A greenhouse without a brake {#sec:vns-runaway}

There is a worse case. You know how a warm sea makes itself warmer: more warmth, more vapour, less infrared light that gets out, more warmth (@sec:ghg-water). On the Earth each round of this chain is smaller than the last, because a warmer planet also sends more light. So the chain comes to an end.

But a wet air has a limit. When there is so much vapour that no infrared light from the ground gets through, space sees only a high layer of the vapour. This layer has a fixed temperature, whatever happens below, because vapour condenses at the same conditions each time. So the planet sends the same light into space, hot ground or cool ground. Calculations put this limit at about 293 W for each square metre [@wikipediarunawaygreenhouse2026]. An older sum gave 385, and the details are still being worked on.

::: definition def:vns-runaway-greenhouse (Runaway greenhouse) {concept=runaway-greenhouse lean="none: a definition, with nothing to prove"}
A **runaway greenhouse** is what happens to a planet with a sea when it takes in more light than its wet air can send into space. The sea evaporates, the ground gets hotter and hotter, and there is no balance before the last water is in the air.
:::

::: figure fig:vns-no-brake {fig=e4-14-a-greenhouse-without-a-brake width=1}
Two loops. On the left the light that leaves grows with the warmth, and the loop ends. On the right the light that leaves is at its limit, and nothing ends the loop but the end of the sea. The numbers are watts for each square metre.
:::

How near is anybody to this limit? The Earth takes in 240. Venus takes in 150 today, thanks to its clouds. With the albedo of the Earth it would take in 459, far too much. In its youth it had a weaker Sun: today's is about 25 percent brighter than the Sun of 3.8 billion years ago [@wikipediavenusair2026]. Then Venus would have taken in 367 with our albedo and 260 with an albedo of one half. One number lies above the limit and one below. So the clouds decided, and no cloud leaves a fossil.

*Could people start this on the Earth?* The models that we read about say no: carbon dioxide does not hold back enough light for it, and one study found that it would take ten times the gas from all our coal, oil and gas [@wikipediarunawaygreenhouse2026]. This is no comfort for the next hundred years. A few degrees do great harm long before a sea boils, and @sec:vns-no-forecast says more about it. In about a billion years, when the Sun has become 10 percent brighter, the Earth will have the problem in earnest.

## The price of leaving {#sec:vns-price}

Now the steam is high up, and ultraviolet light breaks it. Hydrogen and oxygen part. Who may leave?

To leave a planet for good, a body needs a certain speed, whatever its mass. For the Earth it is 11.2 km/s, for Venus 10.4 and for Mars 5.0. The speed is the same for a rocket and for an atom, but the *energy* is not. For one mole with the molar mass $M$ it is

$$ E_\mathrm{leave} = \tfrac12 M v_\mathrm{leave}^2 . $$ {#eq:vns-price}

Think of it as the energy of a wall, as in a chemical reaction. It is even in the same units.

| to leave, kJ/mol | H | D | O | $\ce{CO2}$ |
| :-- | --: | --: | --: | --: |
| Venus | 54 | 108 | 859 | 2362 |
| Earth | 63 | 126 | 1001 | 2753 |
| Mars | 13 | 25 | 202 | 557 |
| the Moon | 2.9 | 5.7 | 45 | 125 |

Table: The price of leaving, from @eq:vns-price and the speeds of the sheets. D is deuterium, hydrogen with a neutron, 2.014 g/mol.

::: figure fig:vns-light-breaks {fig=e4-14-light-breaks-water width=1}
Four steps from a molecule of water to a sea that is gone. Ultraviolet light breaks the molecule, the hydrogen leaves, and the oxygen stays and looks for a partner.
:::

For a hydrogen atom the wall is low. A molecule or an atom at the top of the air of the Earth, at about 1000 K, has a thermal energy of $RT = \qty{8.3}{kJ/mol}$. A few hydrogen atoms in ten thousand have the 63 kJ. For oxygen the factor is $\mathrm{e}^{-1001/8.3}$, and that is never.

Heat is only one way out. A stream of charged particles from the Sun can carry ions away. Fast atoms knock out others. In a hot steam so much hydrogen may flow off at once that it becomes a wind, and this wind drags heavier atoms with it [@wikipediaatmosphericescape2026]. The ways differ, and nearly all of them have one thing in common: *the light one leaves more easily than the heavy one.*

## Heavy hydrogen stays {#sec:vns-heavy-stays}

This gives us a witness. In the sea of the Earth one of 6420 hydrogen atoms is deuterium [@wikipediadeuterium2026]. Light breaks heavy water as well. But the D atom pays twice as much for leaving. At 1000 K on the Earth, heat lets go of a hydrogen atom 2000 times more often than of a deuterium atom.

So when a planet loses water, the light hydrogen goes and the heavy one is left behind. What remains gets richer in deuterium.

::: figure fig:vns-heavy-stays {fig=e4-14-heavy-hydrogen-stays interactive=vns-heavy-hydrogen-stays width=1}
Light atoms (pale) and heavy atoms (dark) at the top of an air. The light ones leave, and the share of the heavy ones grows. The number of heavy atoms is much too large here, so that you see some.
:::

And Venus? A probe that fell through its air in 1978 measured the ratio, and others did it later with light. The ratio of D to H there is about 120 times that of our sea [@gillmann2024]. One of 53 hydrogen atoms is heavy. No other body of the solar system that we know of has so much.

::: views fig:vns-water-breaks {fig=e4-14-three-views-water-breaks width=1}
*What you see*: a bright cloud top with a clear black sky above it. *What the particles do*: light breaks a molecule of water. The H flies away, and the D is slower and stays. *What the symbols say*: $\ce{H2O}$ becomes $\ce{2 H + O}$, and the ratio $R$ of D to H goes up.
:::

## A ratio with a memory {#sec:vns-memory}

What does 120 say about the lost water? Take the simplest case first: no deuterium leaves at all.

::: derivation der:vns-lost-water (From a ratio to a lost sea) {lean="none: one division and one line of calculus, with the steps in the text"}
Let $W$ be the water of the planet. Let $R$ be the ratio of D to H, and write a small zero for the start. There is so little deuterium that $W$ and the number of H atoms go together.

If all the deuterium stays, then $R_0 W_0 = R W$. So

$$ \frac{W_0}{W} = \frac{R}{R_0} . $$ {#eq:vns-lost-water}

Now let some deuterium leave too. When a share $\mathrm{d}W/W$ of the hydrogen leaves, a share $f\,\mathrm{d}W/W$ of the deuterium goes with it. The number $f$ says how easily D leaves beside H. For $f = 0$ it stays, and for $f = 1$ both leave alike. Add up all the small steps: the deuterium falls as $W^f$, so the ratio grows as $R/R_0 = (W/W_0)^{f-1}$. Turn it round:

$$ \frac{W_0}{W} = \left(\frac{R}{R_0}\right)^{\frac{1}{1-f}} . $$ {#eq:vns-with-leak}
:::

The second form looks at the ratio through a leak. The larger $f$ is, the more water it takes to reach the same ratio.

::: example ex:vns-at-least (At least so much)
*Question.* The ratio of Venus is 120 times ours, and 8.6 mm of water are left. How much water did Venus have at least? How much more was it, if D left with 0.32 of the ease of H?

*Work.* We assume that Venus started with the ratio of our sea. With $f = 0$: $W_0 = 120 \times \qty{8.6}{mm} = \qty{1.0}{m}$. With $f = \qty{0.32}{}$ the power is $1/\qty{0.68}{} = \qty{1.47}{}$, and $120^{\qty{1.47}{}} = 1140$. So $W_0 = \qty{9.8}{m}$.

*Check.* With $f = \qty{0.5}{}$ the power is 2, and we get 14,400 times as much, or 124 m.

*What it means.* "At least one metre" is a firm lower bound under one assumption. A sea like ours would need $f = \qty{0.62}{}$ all the way (@exr:vns-three-escapes). The ratio does not forbid it, and it does not prove it.
:::

::: figure fig:vns-d-to-h {fig=e4-14-d-to-h-as-a-memory interactive=vns-d-to-h-as-a-memory width=1}
How the ratio of D to H grows while water is lost, for three kinds of loss. Both scales are powers of ten. If the two leave alike, the ratio stays where it was and remembers nothing.
:::

Look at the flat line in @fig:vns-d-to-h. It is the most important one. When a hot steam flows off as a wind, it takes D and H together, or nearly so. A planet can lose a whole sea in this way, and the ratio will not know. *A high ratio proves a loss. It does not measure it.*

## Three stories {#sec:vns-three-stories}

So how much water did Venus have? The review of 2022 gives numbers for one kind of start and another [@gillmann2022]. If the water came with stones like the chondrites (@def:wtc-chondrite), at least 60 m were lost. If it came with comets, which are richer in deuterium, 4 to 30 m would do. If it had the ratio of the young Sun, it was more than 420 m. You see how much hangs on a number $R_0$ that nobody can measure today.

And the *time*? Here the experts have three stories, and each fits what we know [@gillmann2022].

1. *It never rained.* The young planet was covered with melted rock and hot steam. Being so near to the Sun, it cooled slowly. The steam was gone before it could rain.
2. *It rained for a long time.* Bright clouds kept Venus cool enough for a sea, for a billion years or longer. Then the Sun grew brighter, or great volcanoes erupted, and the greenhouse ran away.
3. *The water never came out.* Much of it stayed in the melted rock, deep inside, and is there still or went into the core.

There is one more thread. If a sea like ours lost its hydrogen, its oxygen stayed. That would be more than 200 bar of oxygen! The air of Venus has none that we could find. Some of it can have left as ions, but today this way is slow. The rest must have gone into rock, by rusting it:
$$ \ce{4 FeO + O2 -> 2 Fe2O3} . $$ {#eq:vns-rust}
For a whole sea one needs a layer of basalt of about 50 km [@gillmann2022]. That is a lot, and it makes story 2 hard to tell for a late time. A review from 2024 says it without any trimmings: there is still no consensus [@gillmann2024].

::: check chk:vns-how-much-water
@fig:vns-check-how-much has four sentences.

1. Which of them follow from "120 times"?
2. For each of the others, what would you have to know in addition?
3. Another planet has a ratio of 10 times ours and 3 m of water. How much did it have at least?
:::

::: figure fig:vns-check-how-much {fig=e4-14-check-how-much-water width=1}
For the check above.
:::
