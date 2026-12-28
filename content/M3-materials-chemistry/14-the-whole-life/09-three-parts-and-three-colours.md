---
title: Three parts and three colours
---

**A lab on paper, and the last one of the volume.** You need three sheets of paper, a pencil, a pocket calculator with a key for the square root, and about two hours. Nobody has tried this page yet, so the time is our guess. No material is needed, and nothing is built, bent, heated or opened. You may look back into the book as often as you like. An engineer does it too.

## The questions {#sec:las-four-questions}

A friend writes to you: "I want to build three things, a tent, a pan and a window. And I have three little lamps in three colours. You have read a book about materials. *What is the best material?*"

You know that this question has no answer. But it has an answer for each of the three parts, and for the three lamps you can say what is inside. Find these answers, and then write to your friend.

Before you compute, write down your guesses. The pole will be of ______, the handle of ______. The film on the window saves ______ percent of the heat. The gap of the blue lamp is ______ eV.

::: figure fig:las-milestone-sheet {fig=m3-14-milestone-sheet width=1}
The sheet for one part, still empty. Draw it three times, once on each page, and leave the back for the letter. For the lamps you need only the last three rows.
:::

::: lab lab:las-three-parts-and-three-colours (Three parts and three colours) {kind=data data=M3/map-of-solids}

**Where the numbers come from.** The solids are those of Chapter 5, from two handbooks for aircraft, one on wood, and the encyclopedia [@milhdbk1994a; @woodhandbook2021; @wikipediaspecificmodulus2026; @wikipediaspecificstrength2026]. The energies are those of @ex:las-poles. The conductivities are those of Chapter 10, and the emissivities those of Chapter 9. The jobs and the three lamps are ours, and nobody has measured the lamps.

**Part 1. The pole of a larger tent.** It lies on two supports that are 0.80 m apart. It carries 100 N in the middle and must not bend more than 20 mm. It is round, and its thickness is free.

| Material | $E$ / GPa | $\rho$ / g cm⁻³ | Strength / MPa | $H_\mathrm{m}$ / MJ kg⁻¹ |
| --- | ---: | ---: | ---: | ---: |
| steel | 200 | 7.86 | 248 | 20.1 |
| aluminium alloy | 68.3 | 2.71 | 248 | 155 |
| magnesium alloy | 44.8 | 1.77 | 200 | 265 |
| pine | 9.2 | 0.46 | 65 | 8.5 |
| carbon fibre in resin | 181 | 1.6 | 1240 | 153 |

1. **Write** the job in five lines: what it does, what is fixed, what is the aim, what is free, and how long it serves and what then.
2. **Order** the five solids with $E^{1/2}/\rho$. No other number is needed for this.
3. **Compute** the diameter and the mass of the poles of aluminium alloy, pine and carbon fibre. Use $S = F/\delta = 48EI/L^3$ and $I = \pi r^4/4$.
4. **Check** the stress at the skin with @eq:idx-skin-bend, and compare it with the strength.
5. **Compute** the bill of the three. Then replace the rod of aluminium alloy by a tube whose wall is a tenth of its outer radius thick. Its mass is 0.324 of the rod and its stress 1.31 times as large (@ex:idx-tube).
6. **Choose**, and give your reason in one sentence.

**Part 2. The handle of a pan.** The pan has 180 °C and the kitchen 20 °C. The handle is a bar, 15 mm wide, 5 mm thick and 180 mm long. The air takes 10 W from each square metre for each kelvin. The candidates are copper with 401 W/(m K), stainless steel with 16.3 and wood with 0.16.

7. **Write** the five lines. The aim is no small mass this time. What is it?
8. **Compute** for each solid the length $\ell$ over which the heat dies away (@eq:xpn-decay).
9. **Compute** the temperature at the end with @eq:xpn-handle. If your calculator has no cosh: $\cosh y = (\mathrm{e}^{y} + \mathrm{e}^{-y})/2$.
10. **Compare** with 43 °C, where heat begins to hurt [@caterina1997], and ask what else a handle must stand. Choose.

**Part 3. The film on a window.** Two panes stand 12 mm apart with still air between them. The window has 1.2 m², and it is 25 K colder outside. The mean temperature in the opening is 283 K. The outer faces together resist with 0.17 m² K/W, and still air has 0.025 W/(m K). One inner face is bare glass with $\epsilon = 0.83$. The other is bare too, or it has a clear conductor with 0.15, or a film of silver with 0.03.

11. **Write** the five lines for the film. It has two jobs at once.
12. **Compute** the radiation for the three cases with @eq:lum-gap-of-a-window, add the way through the air, and find the heat in watts, as in @ex:lum-window.
13. **Choose** a film, and say on which face it sits and why.

**Part 4. Three colours.** Somebody has written down for three lamps the wavelength of the light and the voltage at which the first glow was seen.

| Lamp | Wavelength / nm | First glow / V |
| --- | ---: | ---: |
| red | 640 | 1.74 |
| green | 530 | 2.12 |
| blue | 460 | 2.50 |

14. **Compute** the gap in eV from the colour, with 1240 eV nm divided by the wavelength.
15. **Read** the gap from the voltage, and subtract. Is the difference an accident, or does it have a sign and a reason? (@sec:jnc-two-ways)

**The routes.** 16. **Name** for the pole, the handle, the film and the crystal in a lamp one sentence each: how does it get the structure that its job needs?

**The letter.** 17. **Write** five sentences to your friend. The first one answers the question for "the best material". The next three give one choice each, with a number and its unit. The last one says what you do not know.
:::

## Compare {#sec:las-milestone-compare}

*Did you put it away?* Read on only when your letter is written.

*Part 1.* The order is carbon fibre 8.4, pine 6.6, magnesium alloy 3.8, aluminium alloy 3.0, steel 1.8. The poles that are stiff enough:

| Pole | Diameter / mm | Mass / g | Stress / MPa | Strength / MPa | Bill / MJ |
| --- | ---: | ---: | ---: | ---: | ---: |
| steel | 8.6 | 364 | 322 | 248 | 7.3 |
| aluminium alloy | 11.2 | 215 | 144 | 248 | 33 |
| aluminium alloy, tube | 14.7 | 70 | 188 | 248 | 11 |
| magnesium alloy | 12.5 | 173 | 105 | 200 | 46 |
| pine | 18.5 | 99 | 32 | 65 | 0.84 |
| carbon fibre in resin | 8.8 | 78 | 299 | 1240 | 12 |

Steel is out, unless it gets thicker: it stays bent. The tube, the fibre and the pine are all good answers, and the reason decides. The tube is the lightest and comes back into the melt. The fibre is almost as light and is the thinnest of the three. The pine has a bill that is thirteen times smaller, but it is as thick as a thumb, and it wants to be dry. Magnesium and the full rod of aluminium are beaten in both aims.

*Part 2.* The lengths are 274, 55 and 5.5 mm. The ends have 151, 32 and 20 °C. Copper is out. Steel and wood are both right. Wood is the coolest, but it does not like water, and it chars when it comes near a flame. Steel stays below 43 °C only from about 11 cm on. So the first part of the handle must not be the grip.

*Part 3.* Bare glass loses 87 W, the clear conductor 57 W and the silver 49 W. The part of the radiation falls from 3.65 to 0.75 and to 0.15 W/(m² K), and the air carries 2.08 in all three. So the step from bare to *any* film is large, and the step from one film to the other is small. The film sits on a face inside, where no hand and no rain comes. For the silver this is a must, for the clear conductor it is not.

*Part 4.* From the colours come 1.94, 2.34 and 2.70 eV, from the voltages 1.74, 2.12 and 2.50. The difference is 0.20, 0.22 and 0.20 eV. It always has the same sign, so it is no accident. The warm crystal helps, and the first glow comes before the voltage has reached the gap.

*The routes.* A tube is drawn, and the drawing and tiny grains of a second solid inside make the metal hard. Fibres are laid along the pole, because the load pulls and presses along it. Wood is cut along its grain. The film lands on the glass atom by atom. The crystal of the lamp grows layer by layer on another crystal. In each case the route puts the atoms where the job wants them.

## Your points {#sec:las-points}

Give the sheets to somebody else if you can, or count for yourself tomorrow.

| For | Points | If it is missing, read again |
| --- | ---: | --- |
| each of the four parts: the lines of the job, or for the lamps what is asked | 1 | @sec:idx-four-lines, @sec:las-five-lines |
| each of the four parts: one number, right within 5 percent, with its unit | 1 | @ex:idx-tent-pole, @ex:xpn-handle, @ex:lum-window, @ex:jnc-two-ways |
| each of the four parts: a comparison with a second solid or a second way | 1 | @sec:idx-write |
| each of the four parts: a sentence on what the model leaves out | 1 | @sec:las-what-i-do-not-know |
| two routes that explain a structure | 2 | @def:phn-four-corners |
| a letter that your friend can use | 2 | the five questions below |

These are twenty. With sixteen or more you can use this volume. With fewer, the last column is your list for the next week, and then the page waits for you with other numbers: make the tent smaller and the pan hotter.

*Five questions for the letter.*

1. Does the first sentence say that "best" needs a job?
2. Does each number have a unit, and does it have only as many digits as you believe?
3. Would your friend know which choice to change if the tent gets wet?
4. Did you say *stiff* where you mean stiff, *strong* where you mean strong, and *tough* only for cracks?
5. Does the last sentence name one thing that somebody could measure or look up?

## What this page cannot do {#sec:las-milestone-limits}

*The model of the pole* knows no wind, no knots in the wood and no joint in the middle of the pole. *The $h$ of the handle* is chosen, and a gas flame that licks at the handle is not in it. *The window* has no frame, and in many windows the frame loses a good part of the heat. *The lamps* are made up. And the letter is yours. No table can say whether it is a good one. Read it aloud, and you will hear it.
