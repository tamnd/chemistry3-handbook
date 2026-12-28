---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the answers. "Our gas" is the one of the first section, with 1.2 kg/m³ and $\qty{1.8e-5}{Pa.s}$. "Our grain" has $k = \qty{1.0}{s^{-1}}$ and $D_\mathrm{eff} = \qty{1.0e-9}{m^2/s}$, and balls lie with $\varepsilon = 0.40$. All of these are problems for paper.

## First steps

::: exercise exr:bds-high-or-wide {level=1 kind=computation}
A bed of 3 mm grains is one metre high. Our gas goes through it at 0.5 m/s and loses 2.48 kPa.

- *(a)* The bed is made 2 m high. What is the loss?
- *(b)* Now the metre of bed gets twice the area, and the same flow goes through. What is the speed? Use the two terms of the table in @sec:bds-push-for-a-metre to find the loss.
- *(c)* The same amount of catalyst as at the start is spread over twice the area. How high is the bed, and what is the loss? How many times less is it?
- *(d)* Why does not everybody build beds like pancakes?
:::

::: exercise exr:bds-share-of-two-mm {level=1 kind=computation}
Take balls of 2 mm of our grain, and our gas at 0.5 m/s.

- *(a)* Find the modulus and the share that works.
- *(b)* How long is the bed for 80 percent, and how long for 96 percent?
- *(c)* What does the bed for 80 percent lose?
- *(d)* Put your numbers into the table of @ex:bds-three-sizes in your mind. Do they fit between those for 1 and 3 mm?
:::

::: exercise exr:bds-read-the-lift {level=1 kind=data}
Use @fig:bds-lift.

- *(a)* At which speed does each of the three beds lift?
- *(b)* The gas has 0.1 m/s. Which beds fly, and which one lies?
- *(c)* What does the bed of 0.3 mm lose for each metre at 0.03 m/s, about?
- *(d)* A mixture has grains of all three sizes. What do you expect to see when the flow is turned up slowly?
:::

::: exercise exr:bds-three-lives {level=1 kind=context}
Three catalysts, all for reactions of a gas with little heat. The first one is black after 5 seconds, and air cleans it. The second one is tired after two weeks, and air cleans it in one day. The third one lives for eight years and cannot be cleaned.

- *(a)* Name a vessel for each.
- *(b)* How many vessels does the second one need so that the plant never stops?
- *(c)* What do you do with the third one after eight years?
:::

## Two ideas

::: exercise exr:bds-twice-the-speed {level=2 kind=computation}
The bed of 22 m with grains of 3 mm gets twice the flow, 1.0 m/s.

- *(a)* By which factor does the loss grow?
- *(b)* Which conversion do you get now?
- *(c)* By which factor does the amount of B grow that leaves in a second?
- *(d)* The power of the blower is the flow times the loss. By which factor does it grow? Was it a good idea?
:::

::: exercise exr:bds-pulse-through-two-beds {level=2 kind=data}
Two beds are 0.60 m high and have grains of 5 mm. A pulse goes through each. The first has a mean of 120 s and $\sigma = \qty{12}{s}$. The second has a mean of 105 s and $\sigma = \qty{52}{s}$.

- *(a)* What spread do you expect from the rule $d/L$?
- *(b)* Find the number of cups and the $\mathrm{Pe}$ of the first bed.
- *(c)* Find $\mathrm{Pe}$ of the second bed. Is @eq:bds-peclet-of-a-bed good enough?
- *(d)* Both have the same volume, flow and grains. What may have happened in the second one? Name two signs in the numbers.
:::

::: exercise exr:bds-how-many-tubes {level=2 kind=estimation}
A plant needs 20 m³ of grains in tubes that are 25 mm wide and 6 m long.

- *(a)* Guess first: tens, hundreds, thousands or a million of tubes?
- *(b)* Compute it.
- *(c)* How large is the wall of all tubes together? Compare it with a football field.
- *(d)* What width would one tube of 6 m need? How much hotter than its wall would the middle be by @eq:bds-middle-of-a-tube, with $\qty{1}{MW/m^3}$ and $\lambda = \qty{1}{W/(m.K)}$? What does this number tell you?
:::

::: exercise exr:bds-grains-that-wear {level=2 kind=computation}
A cracker holds 150 tonnes of grains, and 55,900 tonnes go round in a day. Let one tonne in a day leave as dust, *our number*, and one tonne of new grains comes in. In the circle the grains are well mixed.

- *(a)* What part of a tonne is lost in one round of that tonne?
- *(b)* How long does a grain stay on the mean?
- *(c)* What share of the grains is older than a year? What share is younger than 30 days?
- *(d)* A new grain works well and an old one works badly. Why is the plant never as good as on its first day, and never as bad as its oldest grain?
:::

::: exercise exr:bds-three-tempers {level=2 kind=data views=true}
Three model reactions run in our cooled tube. All have $k = \qty{0.010}{s^{-1}}$ at 350 K. The table gives the hill above the wall in kelvin.

<!-- chb:allow H003 one table: the hill of three reactions for five walls -->
| wall | 340 K | 345 K | 350 K | 355 K | 360 K |
| :-- | --: | --: | --: | --: | --: |
| P: 80 kJ/mol, $\Delta T_\mathrm{ad}$ 150 K | 8.7 | 23 | 101 | | |
| Q: 80 kJ/mol, $\Delta T_\mathrm{ad}$ 75 K | 3.0 | 4.8 | 7.7 | 13 | 21 |
| R: 40 kJ/mol, $\Delta T_\mathrm{ad}$ 150 K | 9.6 | 12 | 15 | 19 | 24 |

- *(a)* Draw the three lines on one sheet.
- *(b)* Compute $\Delta T_e$ for each reaction at 350 K, and draw it into your sheet.
- *(c)* Now draw the same data in another way: the hill divided by $\Delta T_e$, against the wall.
- *(d)* Which of the two drawings shows better who is in danger? Which one shows better how hot the grains get?
- *(e)* The boxes for P at 355 and 360 K are empty. Why did we not even print them?
:::

::: exercise exr:bds-a-little-warmer {level=2 kind=context}
Someone writes: "At 345 K we reach 82 percent. Let us make the coolant five degrees warmer, to gain a little." The tube is the one of @ex:bds-five-degrees.

- *(a)* What would he gain, by the table?
- *(b)* What would the bed do?
- *(c)* Write the answer that you would send him. Use at most three sentences, and one number in each.
- *(d)* Offer him a way to more conversion that does not touch the wall.
:::

## An evening each

::: exercise exr:bds-best-size {level=3 kind=derivation}
A blower gives a certain pressure $P$ for the whole bed. We look for the lowest tower.

- *(a)* Solve @eq:bds-loss-of-the-bed for the width $d$ at which the loss is just $P$.
- *(b)* Our task of @ex:bds-three-sizes has $C\,a_1 = \qty{53.7}{Pa.m}$ and $C\,a_2 = \qty{34.8}{kPa}$. Compute $d$ for $P = \qty{50}{kPa}$.
- *(c)* How long is this bed? Check the loss with @eq:bds-ergun and the full formula for the share that works.
- *(d)* What does your formula say for $P = \qty{30}{kPa}$? What does it mean?
- *(e)* The owner of this blower does not want a stronger one. Name three things that she can change.
:::

::: exercise exr:bds-tube-or-gap {level=3 kind=derivation views=true}
Grains lie between two flat cooled plates with the distance $w$. Each cubic metre makes the heat $q$, and the bed has the conductivity $\lambda$.

- *(a)* Choose a layer from the middle to the distance $x$. Which heat goes out through its side, for each square metre?
- *(b)* Derive how much hotter the middle is than the plates.
- *(c)* Compare with a round tube of the width $w$. Which one is cooler in the middle, by which factor, and why?
- *(d)* Draw the temperature across both, on one sheet.
- *(e)* Draw below it how much heat crosses a square metre at each place, for both. What does the second drawing show that the first one hides?
:::

::: exercise exr:bds-how-much-goes-past {level=3 kind=data}
A flying bed was filled to four heights, and each time the gas had the same speed. The data are invented.

| height | 0.5 m | 1 m | 2 m | 4 m |
| :-- | --: | --: | --: | --: |
| A that is left | 0.526 | 0.352 | 0.264 | 0.250 |

- *(a)* Plot them. What would a bed without bubbles do, if the reaction is of first order?
- *(b)* Read the share $\beta$ of the gas that goes past.
- *(c)* Find how the gas between the grains behaves. Is one exponential enough?
- *(d)* How high must the bed be for 74 percent? And for 76 percent?
- *(e)* With twice the flow, all gas above the first little share goes into bubbles. Does $\beta$ rise or fall?
:::

::: exercise exr:bds-an-old-bed {level=3 kind=computation}
A bed of 3 mm grains has run for a year. Dust has filled a tenth of its gaps, so that $\varepsilon$ went from 0.40 to 0.36. The flow is our gas at 0.5 m/s.

::: figure fig:bds-problem-old-bed {fig=t6-11-problem-old-bed width=1}
The loss of pressure against the empty share, with the new bed as 1.
:::

- *(a)* Guess the factor for the loss. Then compute it.
- *(b)* Which part of the factor comes from $\varepsilon^3$ and which from $1-\varepsilon$? Look at each term of Ergun.
- *(c)* In another bed all the dust sits in the first tenth of the height, where only $\varepsilon = 0.20$ is left. The rest is clean. By which factor does the loss grow there?
- *(d)* A blower gives the same pressure as on the first day. Which speed does the bed of (a) get?
- *(e)* What could be measured on a running bed, from outside, to tell the two cases apart?
:::

::: exercise exr:bds-methane-for-a-town {level=3 kind=context}
A town has a plant for waste water, and gas with carbon dioxide comes out of it. With hydrogen it could become methane for the town's gas net. The town asks you: *which vessel?* This is a choice on paper. Nobody makes or collects gas at home.

- *(a)* Write down what you know from this chapter: heat, life of the catalyst, what a hot spot did in a published tube.
- *(b)* Fill the table of @fig:bds-four-beds-one-table for this case. Give each line a mark.
- *(c)* Choose one vessel, and defend it with three reasons.
- *(d)* What would you have to ask the town and the makers before you sign? Name four questions.
- *(e)* What must be different for you to choose the other vessel?
:::
