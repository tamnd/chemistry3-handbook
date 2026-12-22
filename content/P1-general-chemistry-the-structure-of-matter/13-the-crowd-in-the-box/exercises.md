---
title: Problems
---

One star is a first step, two stars need two ideas, and three stars can take an evening. For the last kind there is a hint in the solutions. Before you compute, say which of $p$, $V$, $n$ and $T$ stay fixed. Use the simple law, if a problem does not say otherwise, with $R = 8.314$ J/(mol K). A kilopascal times a litre is a joule. Dry air has a mean molar mass of 28.97 g/mol, and the air of the room has 101.3 kPa. More molar masses in g/mol: H₂ 2.016, He 4.003, $\ce{CH4}$ 16.04, Ne 20.18, N₂ 28.01, O₂ 32.00, Ar 39.95, CO₂ 44.01.

## First steps

::: exercise exr:gas-tyre-winter {level=1 kind=context}
A garage fills a car tyre at 20 °C, until the gauge shows 250 kPa. Then comes a night of −10 °C. The tyre does not leak, and its volume hardly changes. What does the gauge show in the morning? By how many percent must the amount of air grow, so that the gauge shows 250 kPa in the cold?
:::

::: exercise exr:gas-room-air {level=1 kind=estimation}
Guess first: what is the mass of the air in a room of 50 m³, that of a pencil, a cat or a grown person? Then compute it for 20 °C and 101.3 kPa. In the morning the room warms from 15 °C to 25 °C, and the door is not tight. Which part of the air leaves?
:::

::: exercise exr:gas-name-the-gas {level=1 kind=data}
At 25 °C and \qty{1.00}{bar} a colourless gas has the density 0.647 g/L. Find its molar mass. It burns, and it has only carbon and hydrogen in it. Which gas is it? Does it rise or sink in air?
:::

::: exercise exr:gas-box-pictures {level=1 kind=data}
@fig:gas-problem-box-pictures shows one portion of gas at the start and in four other states. In A the arrows are as long as at the start, in B and C 1.41 times as long, and in D 0.71 times.

1. Find the temperature and the pressure in A, B, C and D.
2. In which two of the four does the piston get equally many hits in a second? Why is the pressure in these two not the same?
:::

::: figure fig:gas-problem-box-pictures {fig=p1-13-problem-box-pictures width=1}
For @exr:gas-box-pictures. The same ten molecules in five states. C is twice as long as the start, and A and D are half as long.
:::

::: exercise exr:gas-chips-bag {level=1 kind=context}
A bag of chips was closed at the sea. It has 0.60 L of gas in it and could hold more. You carry it over a pass at 2000 m, where the pressure is 79.5 kPa in the mean [@noaa1976, Table I]. The temperature in the car stays the same. How much room does the gas need up there? What happens if the bag can stretch only to 0.70 L?
:::

## Two ideas at once

::: exercise exr:gas-find-the-mistake {level=2 kind=computation}
Find the mistakes. "The steel bottle has 10 L. The gauge shows 9.0 bar, and the shop has 20 °C. So $n = \frac{900 \times 10}{8.314 \times 20} = 54$ mol of nitrogen, or 1.5 kg." Two things are wrong. What is the right amount? How could you have seen without a calculator that 54 mol cannot be true?
:::

::: exercise exr:gas-diver {level=2 kind=context}
A diver in a lake lets go a bubble of air at a depth of 20 m, where the water has 8 °C. It rises to the surface, at 20 °C (@fig:gas-problem-bubble). Each metre of water adds 9.81 kPa to the pressure.

1. By which factor does the volume of the bubble grow, and by which factor its width? No air dissolves on the way.
2. Compare the way from 20 m to 10 m with the way from 10 m to the surface. On which one does a volume of air grow more? Leave the temperature out here.
3. Each diver learns one rule before all others: never hold your breath on the way up. Explain it with your numbers. Why is the last part of the way the most dangerous one?
:::

::: figure fig:gas-problem-bubble {fig=p1-13-problem-bubble width=0.62}
For @exr:gas-diver. How large is the bubble at the top?
:::

::: exercise exr:gas-flask {level=2 kind=data}
A flask of 2.00 L is filled with an unknown gas to five pressures at 25 °C, and it is weighed each time (@fig:gas-problem-unknown-gas). Nobody has weighed the empty flask.

1. Why do the points lie on a straight line? What does the slope of the line tell you?
2. Find the molar mass. Which gas from the list at the top fits?
3. The line does not meet the axis at zero. What do you read there?
4. Water vapour from a damp flask adds 0.05 g to each weighing. What does this do to your answer in 2?
:::

::: figure fig:gas-problem-unknown-gas {fig=p1-13-problem-unknown-gas width=1}
For @exr:gas-flask. The mass of the flask with the gas, against the pressure. The masses are made up.
:::

::: exercise exr:gas-shares {level=2 kind=computation}
A meeting must bring at least 50 kJ/mol along the line of the two centres.

1. Which share of the meetings does it at 298.15 K, and which at 308.15 K? What is the ratio of the two?
2. At which temperature is the share ten times that of 298.15 K?
3. Do the first two parts again for 100 kJ/mol. Which kind of reaction cares more about ten degrees, one with a low or one with a high hurdle?
:::

::: exercise exr:gas-helium-gone {level=2 kind=context}
Of a million particles of dry air only 5.24 are helium. Yet helium comes out of the ground all the time. High above us, from about 500 km on, the air is so thin that a molecule can leave without another hit. There it has about 1000 K in the mean [@noaa1976, Table 3 and p. 5]. A thing that is faster than about 11 km/s and flies away from the Earth does not come back.

1. Compute the exponent $\frac{mv^2}{2k_\mathrm{B}T}$ of @eq:gas-maxwell for $v = 11$ km/s at 1000 K, for H₂, He and N₂.
2. Take $\mathrm{e}$ to the minus of each. Read the three numbers in words. The whole atmosphere has about $10^{44}$ molecules. How many nitrogen molecules can you hope to find that are fast enough?
3. The share for helium is tiny, and still the helium is nearly gone. What else must you know to believe it?
:::

::: exercise exr:gas-hand-hits {level=2 kind=estimation}
Hold out your hand. Estimate how many molecules of air hit its palm in one second, in moles and in kilograms. Use the push of one hit, $2mv_x$, with a mean $v_x$ from @eq:gas-kinetic. How large is the force of all these hits? Why does it not throw your hand back?
:::

::: exercise exr:gas-hot-air-balloon {level=2 kind=computation}
A hot-air balloon has 2500 m³. It is open at the bottom, so the pressure inside is that outside, 101.3 kPa. The air around it has 10 °C, and the air inside is heated to 100 °C.

1. What is the mass of the hot air inside, and of the cold air that would fill the same room? Which mass can the balloon lift, with its own cloth, basket and burner?
2. Do it again for a frosty morning of −10 °C. When do balloon pilots like to fly?
3. Where did the missing molecules go?
:::

::: exercise exr:gas-two-flasks {level=2 kind=computation}
Two flasks at one temperature are joined by a tube with a closed tap (@fig:gas-problem-two-flasks). You open the tap and wait.

1. Which flask had more molecules at the start?
2. What are the partial pressures and the whole pressure at the end? The tube is so thin that its volume does not count.
3. A friend says: "First the oxygen flows to the nitrogen, because 600 is more than 300. When the pressures are equal, all movement stops." Which half of it is wrong?
:::

::: figure fig:gas-problem-two-flasks {fig=p1-13-problem-two-flasks width=0.8}
For @exr:gas-two-flasks. The tap is closed.
:::

::: exercise exr:gas-scuba {level=2 kind=data}
The steel bottle of a diver has 12 L. It is filled with air to 200 bar at 300 K.

1. How much air is in it by the simple law, in moles?
2. At 200 bar air is close to nitrogen, and for that $pV_\mathrm{m}/(RT)$ is 1.06. How much air is there in truth, and what is its mass?
3. The diver breathes 15 L in each minute, at the pressure of the water around. How long does the bottle last at the surface, at \qty{1}{bar}? And at 20 m, where the pressure is 3 bar? Why does nobody plan to use all of it?
:::

## For a long evening

::: exercise exr:gas-two-dimensions {level=3 kind=derivation}
Flat creatures live in a flat world. Their gas is made of discs that slide in a box with the length $l$, the width $w$ and the area $A = lw$. In this world a pressure is a force on each metre of the edge.

1. Go through @der:gas-hits line by line, and find the law of the flat gas. What stands in the place of $\tfrac13$, and why?
2. The flat physicists write $pA = Nk_\mathrm{B}T$. What is the mean energy of flight of a disc? How much of it belongs to each direction?
3. What would you say about a world with one direction, and one with four?
:::

::: exercise exr:gas-first-bend {level=3 kind=derivation}
Near zero pressure the curve of carbon dioxide in @fig:gas-compression-factor leaves 1 and bends down. In this bend you can read the pull.

1. Start from @eq:gas-van-der-waals. Show that for a large $V_\mathrm{m}$
$$ \frac{pV_\mathrm{m}}{RT} \approx 1 + \frac{1}{V_\mathrm{m}}\left(b - \frac{a}{RT}\right). $$
You need $\frac{1}{1-x} \approx 1 + x$ for a small $x$. Test this with $x = 0.02$.
2. At 300 K and \qty{10}{bar} carbon dioxide has $V_\mathrm{m} = 2.3687$ L/mol [@webbook2026, isotherm at 300 K]. Take $b = 0.0428$ L/mol and find $a$. Compare with the value in @ex:gas-real. Where may the difference come from?
3. At which temperature should the bend vanish? What do the tiles of @fig:gas-when-to-trust say?
:::

::: exercise exr:gas-perrin-grains {level=3 kind=derivation}
Jean Perrin let grains of a resin come to rest in water and counted them in four layers. For 100 grains at 5 µm he found 47 at 35 µm, 22.6 at 65 µm and 12 at 95 µm [@perrin1913, pp. 147 to 148]. He had counted 13,000 grains, and their radius was 0.212 µm. @fig:gas-problem-grains has his counts. Treat the grains as the molecules of a gas.

1. Test with the four numbers that each step of 30 µm takes away the same share.
2. Why must it be so? Look at a thin layer of the height $h$ with $n$ grains in each cubic metre. The "gas" below the layer has to carry the layer. Use $p = nk_\mathrm{B}T$, and call the weight of one grain in water $m'g$.
3. The law that comes out is $n = n_0\,\mathrm{e}^{-m'gh/(k_\mathrm{B}T)}$. The resin has 1.194 g/cm³ (p. 137; he gives it for one of his batches), and water has 0.998 g/cm³. Take 20 °C, since the page does not name a temperature. Find $k_\mathrm{B}$ from the first and the last layer, and then $N_\mathrm{A} = R/k_\mathrm{B}$.
4. After which height is half of the grains left? After which height is half of the air left, at 0 °C?
:::

::: figure fig:gas-problem-grains {fig=p1-13-problem-grains width=1}
For @exr:gas-perrin-grains. (a) A slice of water with grains, simulated with the law of the problem. (b) What Perrin counted [@perrin1913, p. 148].
:::

::: exercise exr:gas-twenty-discs {level=3 kind=computation}
Write a program of your own, in any language. Put 20 discs with the radius 0.1 into a square box with sides of 10. All have the mass 1 and the speed 1, in directions drawn by chance. Move them in steps of 0.01 in time. At a wall turn round the part of the velocity toward the wall. When two discs touch and come nearer to each other, let them swap the parts of their velocities along the line of their centres.

1. Before you trust the program, test it. Which number must never change?
2. At the start all discs are equally fast. Let the program run until each disc has met many others. Then count again and again which share of the discs has more than the mean energy, and which share more than twice the mean. In a flat world the share above $E$ is $\mathrm{e}^{-E/\bar E}$ for a large crowd, where $\bar E$ is the mean energy. Compare.
3. Add up the pushes on the walls, divide by the time and by the length of the edge, and test the law of @exr:gas-two-dimensions. What changes with a radius of 0.4? Which repair of @sec:real-gases do you see?
:::
