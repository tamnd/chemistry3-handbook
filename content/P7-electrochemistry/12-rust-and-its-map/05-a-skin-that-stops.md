---
title: A skin that stops
---

A sink of stainless steel has more iron in it than anything else. It is wet every day, and the air can come to it. By the sum of the last section it should lose a quarter of a millimetre in a year, and after ten years there should be no sink. Why do you still have yours?

Volume P2 told you: it has a skin (@sec:cor-skin). A solid falls out where the metal was, sticks to it, and shuts the door. In E1 this is the passive layer (@def:pan-passive-layer). Here we ask what a skin does to the two lines.

## Three nanometres {#sec:pou-three-nanometres}

First a surprise about the size. How much metal does it take to make a skin?

::: example ex:pou-price-of-a-skin (The price of a skin)
How much charge goes into a layer of $\ce{Fe2O3}$ that is 3 nm thick, on one square centimetre? How long would the current under still water need?

*The amount.* One mole of $\ce{Fe2O3}$ fills 30.27 cm³ [@robie1995]. The layer has $3\times10^{-7}$ cm³, so it is $9.9\times10^{-9}$ mol.

*The charge.* Each unit has two iron atoms with three electrons gone from each, so six electrons:
$$ Q = 6 \times \qty{96485}{} \times \qty{9.9}{}\times10^{-9} = \qty{5.7e-3}{C}. $$

*The time.* At 21.6 µA/cm² this takes 265 s, between four and five minutes.

*The metal.* $2.0\times10^{-8}$ mol of iron is a layer of 1.4 nm. So the skin costs about six or seven layers of atoms.
:::

::: figure fig:pou-skin-of-oxide {fig=p7-12-skin-of-oxide width=1}
A skin of oxide between a metal and water, a few nanometres thick. An ion that wants to leave must first cross the solid. The places of the atoms are drawn by chance, not measured.
:::

Once the skin is whole, an ion must walk through a solid to get out. That is slow beyond all comparison with walking through water. The skin does not end the reaction. It turns the current down, a hundred times or a thousand times.

## Up, down, and flat {#sec:pou-up-down-flat}

What does that look like on the graph of current and potential? Take a metal with a skin field on its map, and raise its potential slowly.

::: figure fig:pou-current-that-falls {fig=p7-12-current-that-falls width=1}
Left, an invented metal that gets a skin: the current rises, falls by a factor of a hundred, and stays flat. Right, one measured curve of a stainless steel in water with 0.005 mol/L of salt, at 0.5 mV in each second. It had its skin from the start, so you see no nose, only the low part and the end. Data from [@amand2025].
:::

At first the line is the one that you know: more potential, more loss. Then the metal comes into the field where the solid is stable. A skin grows, and the current *falls*, though you push harder. This is odd, and no resistor does it. After that it stays nearly flat over many tenths of a volt. More push makes the skin a little thicker, and the current remains.

A measured metal is less flat than an invented one, as the right side shows. Its current creeps up, first slowly and from 0.7 V on faster, and we leave open why. But look at the size. At +0.5 V the steel gave 0.02 µA/cm². That is the middle of 84 such curves, and by @ex:pou-year it is 0.2 µm in a year. Your sink will last.

A metal in this state is called [passive]{.idx}, and the part of the curve before it is called [active]{.idx}. The words tell only about the rate. A passive metal is as high in energy as before, and nothing has made it noble.

## Salt breaks in {#sec:pou-salt}

At the right end of the measured curve the current shoots up again. The steel has not dissolved evenly there. The skin has a hole.

::: figure fig:pou-salt-breaks-in {fig=p7-12-salt-breaks-in width=1}
A hole in the skin. Metal ions leave at one small place, and chloride ions walk in to balance their charge. The liquid in the hole gets saltier and more acidic, and so the hole stays open. The wide skin around it takes the electrons for oxygen. A sketch.
:::

Why does the hole not heal, as a scratch does? The iron ions that leave take hydroxide out of the water and make it acidic, and chloride comes in from outside to keep the charge even. So inside the pit there is a small glass of acid salt water. On the map this is a step to the *left*, out of the skin field and into the field "dissolves". Outside, a millimetre away, the pH is as before.

The more salt, the sooner it happens. In the data set there are 28 curves for each of three waters.

::: figure fig:pou-eighty-four-breaks {fig=p7-12-eighty-four-breaks width=1}
The potential at which the current went over 10 µA/cm² for good, for 83 of 84 pieces of the same steel. Each dot is one piece, and the bars are the middle values: 0.94, 0.92 and 0.84 V. One piece did not reach the limit. Read from the curves of [@amand2025], against SHE.
:::

Ten times more salt brings the middle down by 0.10 V. But look at the width of each cloud. The same steel in the same water breaks at 0.77 V in one case and at 1.19 V in another. A hole begins at one weak place, and where that is differs from piece to piece. So one test says little, and a maker of tanks counts chances, not volts.

## More oxygen, two ends {#sec:pou-more-oxygen}

Now join the two halves. Does more oxygen make things worse?

::: figure fig:pou-more-oxygen-two-ends {fig=p7-12-more-oxygen-two-ends width=1}
Little oxygen and ten times as much, at two metals. Left, iron without a skin: the loss grows ten times. Right, a metal that can get a skin: with little oxygen it sits before the nose and dissolves, and with much oxygen it is pushed over the nose and hides. All lines are invented.
:::

For iron in salt water you know the answer: ten times the oxygen, ten times the loss. For the metal on the right the answer is the other way round. Its nose is at 10 µA/cm². With a ceiling of 5 µA/cm² the oxygen cannot carry it over. It stays active and loses 58 µm in a year. With a ceiling of 50 µA/cm² there is no place to rest before the nose. The potential climbs until the skin is there, and then the loss is that of the skin, 0.1 µA/cm², or 1.2 µm in a year.

So air protects one metal and eats another. This is also why a stainless steel can suffer in a dark, narrow gap where no oxygen comes. The gap is the place where the skin cannot mend itself.

There is a trap in the right picture. Follow the lower oxygen line to the right. It crosses the metal again on the steep way down and once more on the flat part. On the way down the metal cannot stay, because a small push to either side carries it off. So with little oxygen there are *two* states in which it can rest. If it had its skin before, it keeps it. If you scratch it, it may never come back. What the metal does now depends on what it did before.

::: check chk:a-skin-that-stops
1. How thick would the layer of @ex:pou-price-of-a-skin be after one year, if the current stayed at 21.6 µA/cm² and all of it made oxide? What does your answer say about a real skin?
2. Aluminium foil lies under a salty sauce in a steel dish and has small holes the next day. Which two parts of this section do you need?
3. On the map a metal gets its skin when you go up or to the right. Name one deed for each.
4. The middle values of @fig:pou-eighty-four-breaks for 0.005 and 0.01 mol/L differ by 0.02 V. Would you say that these two waters differ?
:::

A pipe in the ground has no such luck. It is plain iron, the soil is salty, and nobody wants to dig it up. But you can still move its point on the map. For this you need a wire.
