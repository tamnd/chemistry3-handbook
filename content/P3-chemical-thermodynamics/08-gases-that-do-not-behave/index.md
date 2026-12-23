---
title: Gases That Do Not Behave
---

::: figure fig:fug-opening {fig=p3-08-opening-andrews width=1}
The heart of Andrews's apparatus, drawn after his description and not to scale. The screw goes into water, the water presses on mercury, and the mercury pushes the gas up into a glass tube with a bore of 0.2 mm. A second tube with air serves as the gauge.
:::

Belfast, 1869. Thomas Andrews turns a steel screw. In front of him stands a glass tube with a thread of carbon dioxide in it, and around the tube flows water at 13 °C. He turns, the thread gets shorter, and the pressure climbs. That is how a gas behaves.

At 49 atmospheres something odd happens. He goes on turning, and the thread goes on shrinking, but the pressure stands almost still. When the thread has less than a fifth of its length, the pressure climbs again, and now it climbs steeply. A clear liquid stands in the tube. @fig:fug-three-views has the moment in the middle.

::: figure fig:fug-three-views {fig=p3-08-three-views-crowd width=1}
Three views of the tube at 13 °C, halfway. You see a border. The molecules are in two crowds, one thin and one dense. The symbols say that no crowd is lower than the other: the two chemical potentials are equal.
:::

Then he does it all again with water at 48 °C. This time the pressure climbs from start to end. He goes past 100 atmospheres, until a tube bursts. No stop, no border and no liquid that anybody could point at [@andrews1869]. (This was work for a laboratory. Glass under such a pressure can burst at any moment, and the vapour of mercury is poisonous.)

So where did the liquid go? The gas is the same, the tube is the same, and the molecules are pressed together as closely as before. If a gas becomes a liquid because one presses it, why not here?

You will see that this is not only a question about one gas in one tube. The law $pV = nRT$ fails in the same place, and with it fails each formula for $\mu$ and for $K$ that has a pressure in it. A factory that makes ammonia at 200 bar cannot live with that. By the end of the chapter you can put it right.

## Goals

After this chapter you can:

- read the map of one substance: gas, liquid, both together, and the point where the border ends;
- take the pressure of boiling out of an equation of state, with two equal areas;
- say what the second virial coefficient $B$ tells you about two molecules that meet;
- compute the fugacity of a gas, which is the pressure that belongs into $\mu$;
- do the same for one gas in a crowd of others.

## Are you ready?

From P1 you need the equation of van der Waals (@eq:gas-van-der-waals) and the number $pV_\mathrm{m}/(RT)$, which says how much room a gas takes compared with an ideal one (@sec:real-gases). From the last two chapters you need $\mathrm{d}\mu = V_\mathrm{m}\,\mathrm{d}p$ at constant temperature, and $\mu = \mu^\circ + RT\ln(p/p^\circ)$ for an ideal gas.

1. At some pressure a gas has $pV_\mathrm{m}/(RT) = 0.8$. Does it take more or less room than an ideal gas?
2. What is $RT$ at 298.15 K in L bar/mol? Take $R = 0.083145$ L bar/(mol K).
3. You double the pressure of an ideal gas at 298 K. By how much does $\mu$ go up?
4. Which of the two constants of van der Waals has to do with the pull between molecules?

The answers are: less; 24.79; $RT\ln 2 = 1.72$ kJ/mol; $a$.

## Predict

Take one mole of nitrogen at 450 °C and press it to 300 bar. Does it need *more* room than the law of the ideal gas gives it, *less* room, or the same? Think of the tube of Andrews, write down your choice and one reason. The answer is in @sec:fug-hot-gases.
