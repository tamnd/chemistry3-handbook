---
title: The same picture elsewhere
---

Two layers, two compositions, one balance. Once you have seen this picture, you meet it in places where nobody talks about propane.

## Hot brine in a tank with less pressure {#sec:fls-brine}

On dry coasts people drink the sea. One old way to make sea water fresh is to heat it and let it run into a tank where the pressure is lower than the vapour pressure of the water. There it boils without any fire below. The steam has no salt in it. It becomes liquid on cold pipes, and that is the drinking water.

::: example ex:fls-brine (Ninety degrees meets thirty-one kilopascals)
*The question.* Sea water of 90 °C, with 35 g of salt in each kilogram, runs into a tank with 31.2 kPa. How much of it becomes steam?

*What the table says.* At 31.2 kPa water boils at 70 °C (Chapter 6). So the brine cannot stay at 90 °C. It boils, and by boiling it cools down, until it has 70 °C.

*How much?* The heat for the steam comes from the water itself. The tables of steam give for the liquid 377.0 kJ/kg at 90 °C and 293.0 at 70 °C, and one kilogram of steam of 70 °C needs 2333 kJ more than the liquid [@iapws2012]. So one kilogram of brine makes
$$ \frac{\qty{377.0}{} - \qty{293.0}{}}{2333} = \qty{0.036}{} . $$
That is 3.6 percent. Chapter 8 makes this account with care.

*The salt.* It all stays in the liquid. From 1000 kg with 35.0 kg of salt, 964 kg are left. That is 36.3 g/kg.

*Look back.* We have used the numbers of pure water. Salt in the water moves its boiling a little, by about half a degree here, and it lowers its heat capacity by a few percent. For the first design this is good enough, and for the plant it is not.
:::

Only 3.6 percent. Is the trick worth it, then? The brine is still 70 °C warm. So it runs into the next tank with 12.4 kPa, boils again and cools to 50 °C. After a third tank with 4.25 kPa it has 30 °C (@fig:fls-brine-flashes). From 1000 kg you now have 102 kg of fresh water. Real plants put twenty tanks and more in a row, each with a little less pressure than the one before.

::: figure fig:fls-brine-flashes {fig=t1-07-brine-flashes width=1}
Three tanks with falling pressure, for 1000 kg of sea water. Our sum with the numbers of pure water. The steam goes off at the top, and the brine gets colder and saltier from tank to tank.
:::

What is $K$ for the salt here? In the steam there is none of it. So $K = 0$, and the equation of the split still has an answer. (The theorem asks for ratios above zero. With $K = 0$ only $\beta = 1$ is not allowed, and that is right, because the salt cannot leave as vapour.) One of the two substances does not take part in the vapour at all, and the split is as clean as it can be.

## Sea water that freezes {#sec:fls-sea-ice}

Now go the other way, into the cold. When the sea freezes, crystals of ice grow, and a crystal of ice has no place for salt. So the salt stays in the water that is left. This water, the *brine*, sits in small pockets and channels between the crystals. Much of it sinks out of the ice into the sea below, because it is heavy [@notz2009; @nsidcseaice2026].

::: figure fig:fls-sea-ice {fig=t1-07-sea-ice width=1}
Young ice on the sea. Between the crystals stand pockets of brine, and channels where it runs down. The size of the pockets is much enlarged.
:::

Solid and liquid instead of liquid and vapour. The picture stays: two layers, two compositions, and a lens that is only a line here. For each temperature there is one brine that is in balance with ice. At −6 °C it has 100 g of salt in each kilogram, at −2 °C it has 39 [@notz2009].

::: example ex:fls-sea-ice (How much of the sea has frozen?)
*The question.* A kilogram of sea water with 35 g of salt is cooled to −6 °C and nothing runs away. How much of it is ice? And if a block that you lift out has 5 g/kg, and the brine that ran out had 100?

*Nothing runs away.* All the salt is in the brine, so the brine weighs $35/100 = 0.35$ kg. The other 65 percent are ice.

*The block.* Now the two layers are "the block" and "the brine that ran out". Let $f$ be the share of the block. The balance of the salt is
$$ 35 = 5f + 100\,(1 - f), \qquad f = \frac{100 - 35}{100 - 5} = \qty{0.68}{} . $$

*Look back.* It is @eq:fls-arms again: one arm divided by the whole length. The block has 68 percent and not 65, because it took some brine along in its pockets. The salt in the block, 5 g/kg, is our round number. Measured blocks have more when they are young and less when they are old.
:::

The heavy cold brine that sinks from the ice helps to drive the deep water of the oceans. A flash drum as large as the Arctic has consequences.

## Half, and half again, and half again {#sec:fls-three-tanks}

One tank makes 67 percent propane out of 50. Not bad, and not pure. What if you take this vapour, cool it a little until half of it has become liquid, and take the vapour again?

::: example ex:fls-three-tanks (Three tanks in a row)
*The question.* 100 mol of half propane and half butane at 4.2 bar. In each tank half of what comes in leaves as vapour and goes to the next tank, which is colder. How pure is the propane after three tanks, and how much is left?

*The first tank* must have 20.3 °C for that. The vapour has 67 percent propane. *The second* needs 11.6 °C, and its vapour has 82 percent. *The third* needs 4.1 °C, and its vapour has 92.

*How much?* 100 mol become 50, then 25, then 12.5. In these 12.5 mol there are 11.5 mol of propane. At the beginning there were 50.

*Look back.* It works, and it is a terrible waste. Three quarters of the propane sits in the liquids of the three tanks, mixed with butane.
:::

::: figure fig:fls-three-tanks {fig=t1-07-three-tanks width=1}
Three tanks, each colder than the one before, at one pressure. The dashed arrows are an idea: send each liquid back to the tank before it.
:::

What would you do with the three liquids? You would not throw them away. The liquid of the third tank has 72 percent propane, more than the *feed* of the second. So send it back there. If each tank gets the liquid of the tank above it, much less is wasted, and you can use as many tanks as you like. Stack them on top of each other, and the vapour rises while the liquid runs down. That is a *column*. Volume T2 begins with this thought.

::: note {for=history}
**The first wash of air.** Air is a mixture of oxygen and nitrogen, and it splits like propane and butane, only much colder. Around 1900 Carl von Linde could make air liquid. Then he let it boil and sent the vapour up against liquid that ran down. The process was patented in 1902, and in 1903 a large plant began to work at Höllriegelskreuth near Munich [@wikipedialinde2026].
:::

::: figure fig:fls-history-first-wash-of-air {fig=t1-07-history-first-wash-of-air width=1}
The idea of 1902, drawn by us as a scheme and not from a plan of the plant. Liquid air boils at the bottom, vapour climbs, and liquid runs down against it. At the bottom oxygen collects, because it is the one that leaves less easily.
:::

::: check chk:fls-elsewhere
1. Which of the two layers takes the salt, when sea water boils, and when it freezes?
2. Brine of 70 °C comes into a tank with 31.2 kPa. How much of it becomes steam?
3. Sea water with 35 g/kg has become 80 percent ice without salt. How much salt is in each kilogram of the brine?
4. In @ex:fls-three-tanks the third liquid goes back to the second tank. Does the second tank get more or less propane than before?
:::
