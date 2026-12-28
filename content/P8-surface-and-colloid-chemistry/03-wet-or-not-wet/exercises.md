---
title: Exercises
---

Take 72.7 mN/m, 998 kg/m³ and 1.00 mPa s for water at 20 °C [@iapws2014; @iapws2011], and $g = \qty{9.81}{m/s^2}$. For all short tubes of water in this chapter you can use $h\,r = \qty{14.9}{mm^2}$. Each problem has a full solution in the next part.

## Short ones {#sec:wtn-short-ones}

::: figure fig:wtn-problem-three-drops {fig=p8-03-problem-three-drops width=1}
Three drops on a grid of 1 mm.
:::

::: exercise exr:wtn-three-drops {level=1 kind=data}
(a) Read the width of the foot and the height of each drop in @fig:wtn-problem-three-drops, and compute the three contact angles with @eq:wtn-cap.

(b) Which of the three solids does the water wet, by the words of @def:wtn-contact-angle?

(c) How large is the error of the angle of drop B, if you have read its height wrongly by 0.2 mm?
:::

::: exercise exr:wtn-six-pairs {level=1 kind=estimation}
Sort these six pairs from the smallest angle to the largest, and give a reason for each place in one sentence: water on clean glass; water on a candle; cooking oil on a clean steel pan; water on a leaf of cabbage; water on a plate with a trace of fat; mercury on glass. Where are you not sure of the order?
:::

::: exercise exr:wtn-three-heights {level=1 kind=computation}
Three clean glass tubes have *widths* of 0.4, 1.0 and 2.0 mm. (a) How high does water climb in each? (b) The narrowest one is replaced by a tube of the same width whose glass has stood in the room and shows 43.7°. How high is the water now? (c) Why is the answer for the tube of 2.0 mm the least exact one?
:::

::: exercise exr:wtn-one-square {level=1 kind=computation}
A drop covers 1.0 cm² of Teflon, and another one covers 1.0 cm² of the glass of the laboratory, with 43.7°. (a) Which work is needed to lift each of them straight off? (b) How high would the work for the Teflon lift a drop of 50 mm³?
:::

::: exercise exr:wtn-young-in-inches {level=1 kind=data}
Young wrote in 1805 that the height of water in a glass tube, times the width of the tube, is 0.04 square inches [@young1805]. An inch is 25.4 mm. (a) Which surface tension follows? (b) By how much is it too low? (c) Name one thing in his tubes that would give a low value.
:::

## Two ideas in each {#sec:wtn-two-ideas}

::: figure fig:wtn-problem-sponge {fig=p8-03-problem-sponge width=0.9}
A dry sponge, 15 cm high, stands with its foot in water. It has holes of three widths.
:::

::: exercise exr:wtn-sponge {level=2 kind=estimation}
The sponge in @fig:wtn-problem-sponge has holes with widths of 1 mm, 0.2 mm and 0.05 mm, and water wets it well. (a) Up to which height does each kind of hole fill? (b) You take the wet sponge out and hold it up. Which holes let their water go? (c) Which pressure must your hand give to empty the holes of 0.2 mm? Compare it with the pressure at the foot of a standing person, about 15 kPa.
:::

::: figure fig:wtn-problem-two-marks {fig=p8-03-problem-two-marks width=0.9}
A strip of paper with the end in tea. Somebody has marked the front with a pencil twice and has written the time beside each mark.
:::

::: exercise exr:wtn-two-marks {level=2 kind=data views=true}
(a) Do the two marks in @fig:wtn-problem-two-marks fit the law of the square root? (b) When was the front at 10 mm, and when will it be at 100 mm? (c) Draw the graph that makes a straight line out of this strip, and say what its slope is made of. (d) Will the real front be earlier or later at 100 mm? Use @sec:wtn-a-real-strip.
:::

::: figure fig:wtn-problem-oil-under-water {fig=p8-03-problem-oil-under-water width=1}
One solid, three times: water in air, oil in air, and oil under water. The third angle follows from the first two.
:::

::: exercise exr:wtn-oil-under-water {level=2 kind=derivation}
Water has the angle $\theta_1$ on a solid in air, and an oil has the angle $\theta_2$. The tensions are $\gamma_\mathrm{w}$, $\gamma_\mathrm{o}$, and $\gamma_\mathrm{ow}$ for the edge between the two. (a) Write the balance of Young for each of the three pictures in @fig:wtn-problem-oil-under-water and show that
$$ \gamma_\mathrm{ow}\cos\theta_3 = \gamma_\mathrm{o}\cos\theta_2-\gamma_\mathrm{w}\cos\theta_1, $$
where $\theta_3$ is measured through the oil. (b) An oil has 29.2 mN/m against air and 25.4 against water [@dziza2020]. What does it do under water on clean glass, where both liquids have 0° in air? (c) And on Teflon, if the oil has 40° there in air?
:::

::: exercise exr:wtn-posts {level=2 kind=computation views=true}
A wax has 105° on a smooth piece, and you want 150°. (a) Which $r_\mathrm{w}$ do you need with full valleys? (b) Which $f$ do you need on the tops? (c) Think of the floor as square posts of side $a$ in rows, one post in each square of side $p$. Draw two posts from the side and one square from above. Find $p$ for your $f$ and the height $H$ of the posts for your $r_\mathrm{w}$, both as multiples of $a$. (d) On which of the two ways does the water sit at this height?
:::

::: figure fig:wtn-problem-four-panes {fig=p8-03-problem-four-panes width=1}
Four drops on vertical panes, A to D, seen from the side. The numbers are the width of the foot, the volume, and the two angles.
:::

::: exercise exr:wtn-four-panes {level=2 kind=estimation}
Which of the four drops in @fig:wtn-problem-four-panes run down? The number $k$ in @eq:wtn-hold may lie between 0.5 and 1.2. For which drop can you not say?
:::

::: figure fig:wtn-problem-mercury {fig=p8-03-problem-mercury width=0.6}
A glass tube in mercury, as a model on paper. Nobody handles mercury for this problem, because its vapour is poisonous [@epamercuryhealth2026].
:::

::: exercise exr:wtn-mercury-down {level=2 kind=derivation}
Mercury has an angle of 140° on glass, 485 mN/m [@jasper1972] and 13,550 kg/m³. (a) Use the pressure behind the curved surface and @fig:wtn-problem-mercury to show why the level in the tube is lower than outside. (b) How much lower is it, if the tube has a radius of 0.5 mm? (c) An old barometer has a tube of this width. Does it show too much or too little, and why did people build barometers with wide tubes?
:::

::: exercise exr:wtn-letter-in-ink {level=2 kind=context}
You write a letter on a paper towel, and the ink runs. On writing paper it does not (@fig:wtn-ink-on-two-papers). (a) Say that the gaps in both papers are equally wide, and that the ink has 20° in the one and 89° in the other. How many times farther does it run in the towel in the same time? (b) Somebody washes a sheet of writing paper in water and dries it, and then it takes ink like a towel. What may the water have done? (c) Why is a coat with 120° no good choice for writing paper?
:::

## Longer ones {#sec:wtn-longer-ones}

::: figure fig:wtn-problem-energy-way {fig=p8-03-problem-energy-way width=0.95}
The rim of a drop moves out by a small step $\mathrm{d}x$. Three areas change.
:::

::: exercise exr:wtn-energy-way {level=3 kind=derivation}
In @sec:wtn-the-balance we used three pulls. Now use energies only. (a) In @fig:wtn-problem-energy-way the rim moves out by $\mathrm{d}x$. Give the change of each of the three areas for one metre of rim. (b) Write the change of the energy, and set it to zero. (c) What happens with the drop if the change is negative? (d) Why does the part $\gamma\sin\theta_\mathrm{c}$ never appear on this way?
:::

::: figure fig:wtn-problem-two-widths {fig=p8-03-problem-two-widths width=0.8}
Two tubes of glass, each made of a wide piece and a narrow piece. Both stand in water.
:::

::: exercise exr:wtn-two-widths {level=3 kind=derivation}
The wide pieces in @fig:wtn-problem-two-widths have a radius of 0.50 mm, the narrow ones 0.050 mm, and water wets both completely. (a) Tube A is wide up to 5 cm above the water and narrow above that. How high does the water go in the dry tube? (b) Tube B is narrow up to 5 cm and wide above that. How high does the water go now? (c) Tube A is 40 cm long. It is filled to the top and is then put into the water. Where does the water stop? (d) Tube A has two answers for the same water at the same height. Where in this chapter have you met something like it, and what does it mean for a field that dries and gets wet again?
:::

::: exercise exr:wtn-corner {level=3 kind=derivation}
Two glass plates stand upright in water. They touch along one upright edge and open like a book, with a small angle $\beta$. (a) Show that the water between two parallel plates with the gap $d$ climbs to $h = 2\gamma/(\rho g d)$. (b) Now give the height at the distance $x$ from the closed edge. Which curve is it? (c) The angle is 1.0°. How high is the water 1.0 cm from the edge? (d) What does your formula say for $x\to0$, and why is that wrong for real plates?
:::

::: exercise exr:wtn-for-ever {level=3 kind=context}
An advertisement says: "Our nano coat keeps your windows clean for ever. Water cannot stick to it. The contact angle is 110°." (a) Can a window with 110° clean itself as a lotus leaf does? Use both limits of @def:wtn-superhydrophobic. (b) Which number would you ask the seller for, and why is it more useful than 110°? (c) What is wrong with "cannot stick"? Give a number. (d) What is known about the word "for ever"? (e) Water on freshly cleaned glass has an angle near 0°. Why can such a window look clean after the rain, too?
:::

::: exercise exr:wtn-beetle {level=3 kind=context}
In the desert of Namibia, fog comes in from the sea. Books tell that a beetle collects it with a back that has bumps that like water on a ground that does not. A group compared four kinds of beetle, two with bumps and two smooth ones [@norgaard2010]. Water did not wet the back of any of them. Only one kind, a smooth one, stood on its head when fog came. For equal areas the backs differed little, and the two best were one with bumps and the smooth one that stands on its head. (a) Which part of the story of the books do these results not support? (b) Why must water leave the back soon, if the beetle wants to collect much? Use the two angles of a rim. (c) Why does the tilt of the body matter more than the pattern? (d) Plan a comparison with four pieces of plastic that would test the story. What do you keep the same?
:::

::: exercise exr:wtn-soil {level=3 kind=estimation}
Rain has filled a soil. After two days the wide gaps have run dry, and the plants live on the rest. Take the radius of a gap as a tenth of the size of a grain. (a) The water table is 1 m below the roots. Which gaps are still full? (b) A root can pull with about 1.5 MPa. From which gaps can it take water? (c) Give the size of the grains that hold water for a root. (d) What do you expect of sand with grains of 0.5 mm, of silt with 20 µm, and of clay with 1 µm?
:::
