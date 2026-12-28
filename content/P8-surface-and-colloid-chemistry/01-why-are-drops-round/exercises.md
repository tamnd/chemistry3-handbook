---
title: Problems
---

If nothing else is said, use water at 25 °C: $\gamma = \qty{72.0}{mN/m}$, density 997 kg/m³, capillary length 2.71 mm, heat capacity 4181 J/(kg K). The slope of its tension is −0.154 mN/(m K), so $S_A = \qty{0.154}{mJ/(m^2 K)}$. Take $g = \qty{9.81}{m/s^2}$. All drops, films and machines here are drops, films and machines on paper.

## First steps {#sec:dro-first-steps}

::: exercise exr:dro-order-five {level=1 kind=estimation}
Put these five in the order of their tension, from low to high, without looking at @fig:dro-ladder-of-tensions: olive oil, mercury, liquid nitrogen, water, hexane. Write one word about the attraction beside each. Then look, and say where you were wrong.
:::

::: exercise exr:dro-ring-lift {level=1 kind=computation}
A ring of thin wire has a radius of 1.00 cm. It lies flat on clean water, and a balance pulls it up slowly. How much does the water add to the weight of the ring just before the film breaks? Give the force, and give it as grams on the display.
:::

::: exercise exr:dro-fog-in-the-room {level=1 kind=computation}
A light fog has 0.10 g of water in each cubic metre of air. Its drops are 10 µm wide. How much surface is in one cubic metre, and what did it cost? When the 0.10 g of water condensed, it set free 2.44 kJ for each gram. Compare the two energies. Do you have to think of the surface when you ask how warm the fog is?
:::

::: exercise exr:dro-units-two-ways {level=1 kind=derivation}
**Units in two ways.** Write N/m and J/m² with kilogram, metre and second only, and show that they are the same. Then show that $\sqrt{\gamma/(\rho g)}$ is a length. At last turn 35 dyn/cm into mN/m and into mJ/cm² (1 dyn is $10^{-5}$ N).
:::

## Two ideas at once {#sec:dro-two-ideas}

::: exercise exr:dro-tent {level=2 kind=context}
**A roof full of holes.** The cloth of a tent is a net. Water does not wet its threads. @fig:dro-problem-tent shows one hole with rain on top. The water can hang through a hole as a half ball at most. Show that the edge carries a layer of water up to the height $h = 2\gamma/(\rho g r)$. How high is that for a hole with a radius of 0.10 mm, and for one with 1.0 mm? People say that one must not touch the cloth from inside when it rains. What could a wet finger change?
:::

::: figure fig:dro-problem-tent {fig=p8-01-problem-tent width=0.85}
One hole in the cloth of a tent, cut through the middle. For the problem above.
:::

::: exercise exr:dro-round-on-a-leaf {level=2 kind=estimation}
Three drops of rain sit on a leaf that water does not wet. They are 0.4 mm, 3 mm and 12 mm wide. Compute the number $\rho g r^2/\gamma$ for each. Sketch each drop from the side. Which one can you treat as a ball, which one as a slab, and which one as neither?
:::

::: exercise exr:dro-tension-from-weights {level=2 kind=data views=true}
**A liquid without a label.** From the same tube fall 100 slow drops of water, three times, and 100 slow drops of an unknown liquid, three times. The scale shows, in grams, 5.92, 5.88 and 5.95 for water, and 2.41, 2.46 and 2.39 for the other. The numbers are invented. The liquid has the density of water.

1. What tension do you get from @eq:dro-tate-ratio, and with what uncertainty?
2. The tube has a radius of 2.0 mm. Look up the share $f$ for both liquids in the table of @sec:dro-half-stays-behind, and correct your result. Was the simple ratio good enough?
3. Draw both drops in the moment before they fall, at the same tube and to the same scale. Beside them draw a few molecules at each edge, and write the law under the drawing. Which part of your drawing shows $\gamma$, and which shows $f$?
:::

::: exercise exr:dro-eight-drops-join {level=2 kind=computation}
Eight drops of 1.0 mm run together on a leaf that they do not wet, and become one. How wide is the new drop? How much surface is lost, and how much energy is free? If all of it lifted the drop, how high would it jump? Compare your height with the size of the drop.
:::

::: exercise exr:dro-growing-film {level=2 kind=derivation views=true}
**Two bills for one film.** A film of water, 10 µm thick, is drawn out from 10 cm² to 20 cm² of frame. Treat it as pure water, although pure water makes no film that lasts. (a) How much new surface is there? (b) How much work do you do, and how much heat does the film take in, if it stays at 25 °C? (c) Draw a bar for $\gamma\,\Delta A$, a bar for $T S_A\,\Delta A$ and a bar for the sum, and beside them a film with the arrows for work and heat. (d) Now you pull so fast that no heat comes in. How much colder does the film get?
:::

::: exercise exr:dro-needle {level=2 kind=estimation}
A steel needle lies on water, although steel sinks. It is 35 mm long and 0.80 mm thick, and steel has 7.8 g/cm³. Compare its weight with the largest pull of the edge along both sides. How thick may a steel needle be at most? Why does the length not matter? You may leave out the water that the needle pushes aside.
:::

::: exercise exr:dro-sixty-degrees {level=2 kind=data}
The table of IAPWS has 69.60 mN/m at 40 °C, 67.94 at 50 °C and 64.48 at 70 °C. Predict the value at 60 °C in two ways, from the first two numbers and from the last two. The table says 66.24. Which way is better, and why? Then draw a straight line through 75.65 (0 °C) and 58.91 (100 °C). At which temperature would the edge disappear? It disappears at 374 °C. What does this tell you about long straight lines?
:::

## Think longer {#sec:dro-think-longer}

::: exercise exr:dro-puddle-angle {level=3 kind=derivation}
**The height of any puddle.** A wide puddle lies on a table and meets it with the angle $\theta_\mathrm{c}$, measured inside the water. For a table that water does not touch, $\theta_\mathrm{c}$ is 180°. Cut out a slice of the rim that is 1 m long. Three things push or pull it sideways: the pressure of the water behind it, the edge on top, and the edge at the foot, which pulls with $\gamma\cos\theta_\mathrm{c}$. Show that the height is
$$ h = 2\,l_\mathrm{c}\,\sin\frac{\theta_\mathrm{c}}2. $$
Check it with @sec:dro-height-of-a-puddle. A puddle on a kitchen table is 2.0 mm high. How large is its angle?
:::

::: exercise exr:dro-why-mercury {level=3 kind=estimation}
**Why is mercury so strong?** To take one mole of mercury atoms out of the liquid at 25 °C costs 61.4 kJ [@cox1989]. The density is 13.53 g/cm³, and one mole has 200.6 g. Do the estimate of @ex:dro-price for mercury, with a sixth. Compare it with the measured 485.5 mN/m, and compare the two numbers for water. Mercury has nearly seven times the tension of water. How much of this comes from the energy that holds an atom, and how much is left over? Suggest a reason for the rest.
:::

::: exercise exr:dro-cheap-fog {level=3 kind=context}
**An advertisement.** "Our new nozzle turns a litre of water of 25 °C into fog with drops of 2 µm. It needs only 100 J for each litre!" Test the claim. How fine could the fog be at best for 100 J? The company answers: "We use hot water, and then the surface is cheaper." Does this save the claim? Which one question would you ask the company?
:::

::: exercise exr:dro-missing-bonds {level=3 kind=derivation}
In a cube of $n\times n\times n$ balls each ball inside has six bonds. Each bond has the energy $\varepsilon$, and two balls share it. (a) Show that $6n^2$ bond ends are free. Test it for $n = 3$ by counting corners, edges and faces. (b) Show that a flat face costs $\varepsilon/(2a^2)$, where $a$ is the distance of two balls. (c) Now cut the crystal along the diagonal of a face, so that the new face looks like a staircase. How many bonds does each ball on it lack? What does this face cost, compared with the flat one?
:::

::: exercise exr:dro-crystal-with-corners {level=3 kind=context}
**Why does salt have corners?** A ball has the smallest surface, and yet a crystal of salt is a cube. In the model of @exr:dro-missing-bonds a cut in any direction costs more than the flat face, because it has steps. The mean over all directions is 1.5 times the flat face. Compute the price of a ball and of a cube with the same volume in this model. Which one wins? Why does the same sum not give water drops corners?
:::

::: exercise exr:dro-drop-on-the-moon {level=3 kind=estimation}
In a heated house on the Moon somebody lets water drip slowly from a tube with a radius of 2.0 mm. The Moon pulls with 1.62 m/s² [@nssdcmoon2026]. How heavy is a drop, about, in grams of water? How wide is it? First compute $(l_\mathrm{c}/r)^2$ and see whether the table of Rayleigh goes so far. Then a surprise: a pocket scale from the Earth measures a force and prints it as grams. What does it show for this drop?
:::
