---
title: Across the Jumps
---

At 395.52 K something odd happens in the calorimeter. The heater runs and runs, and the thermometer stands still. The three scientists put 18,000 J into each mole, and the temperature did not move [@furukawa1951]. How do you find the entropy of a push that has no $\mathrm{d}T$?

## A jump is the easiest part {#sec:low-jump}

It is easier than anything before. The integral was only needed because the temperature moved. Here it stands still, so you divide once.

::: example ex:low-melt (Benzoic acid melts)
The crystal melts at 395.52 K and takes 18.00 kJ/mol. So its entropy jumps by
$$ \frac{\qty{18000}{J/mol}}{\qty{395.52}{K}} = \qty{45.51}{J/(mol K)}. $$
Before the jump the crystal has 215.19 J/(mol K), the sum from zero. After it the liquid has $215.19 + 45.51 = 260.70$ J/(mol K). *How sure is it?* The heat is known to 100 J/mol, so the jump is known to 0.25 J/(mol K). This one push brings more error than all the small ones before it.
:::

::: figure fig:low-melt-jump {fig=p3-05-jump-at-melting width=0.85}
The entropy of benzoic acid around its melting point. The jump has no width. The liquid goes on a little steeper, because its heat capacity is larger.
:::

Why does the entropy jump at all? The molecules of the crystal have places. In the liquid they have none. At one temperature, with the same speed of the molecules, there are suddenly many more ways to be.

## The stairs of a substance {#sec:low-stairs}

Now you have all the tools, and you can go from zero up to a gas. @fig:low-stairs does it for two substances. One is water. The other is butadiene, $\ce{C4H6}$, from which synthetic rubber is made. In 1945 a group in Washington measured it from 15 K up, as a crystal, as a liquid and as a gas [@scott1945].

::: figure fig:low-stairs {fig=p3-05-stairs-of-entropy width=1 interactive=p3-stairs-of-entropy}
Two stairs, for one mole at the pressure of the air. The slopes are areas, and the steps are heats divided by one temperature. In the moving figure you warm both substances. Computed from [@scott1945; @iapws2009; @cox1989; @webbook2026].
:::

Read the stairs of butadiene from the left. The crystal collects 85.2 J/(mol K) on its way to 164.24 K. It melts and gets 48.6. The liquid warms up to −4.4 °C and gets 52.8. It boils and gets 83.6. The gas over the boiling liquid has 270 J/(mol K). Three quarters of it came in while the substance was liquid or while it changed.

Look at the left end of the water. Its curve does not start at zero. It starts at 3.4. The heater did not find these 3.4, and we say in the next section who did.

## Boiling costs nearly the same for all {#sec:low-trouton}

There is a second surprise in the stairs. The step of boiling is 84 for butadiene. For argon it is 74, and for benzene 87. These substances have nothing in common. Argon boils at 87 K, and benzene at 353 K. @fig:low-trouton has twelve liquids.

::: figure fig:low-trouton {fig=p3-05-boiling-jumps-alike width=1}
The jump of the entropy at the normal boiling point. Many liquids lie in a band from 72 to 87 J/(mol K). Computed from the heats and temperatures of [@webbook2026; @scott1945].
:::

This is the rule of Trouton, and you can say why it holds. A gas has so much room that the room decides everything. One mole of gas at the pressure of the air has nearly the same room, whatever its molecules are. And the liquids are all alike in having nearly no room. So the way from liquid to gas is nearly the same for all.

It is good for a guess. Hexane boils at 69 °C, which is 342 K. So its heat of boiling should be about $85 \times 342 = 29{,}000$ J/mol. The measured value is 28.9 kJ/mol.

The rule is even better where it fails. Water has 109, methanol 104 and ammonia 97. Their molecules hold each other by hydrogen bonds, and a hydrogen bond has a direction. So these liquids have more order than others, and the step into the gas is higher. At the other end are hydrogen with 44 and helium with 19. They boil so near to zero that their gas has little room too, and quantum rules begin to count.

## A round trip that tests the law {#sec:low-test}

The third law says that all perfect crystals start at the same height. How do you test that, when no one can stand at 0 K and look?

You go around. Tin has two crystals. The white one is the metal that you know. The grey one is the stable one in the cold. @fig:low-round-trip has the way. Start with grey tin near zero. Warm it to 25 °C, and count its area. Let it turn into white tin at 25 °C, and find the entropy of this change from its heat and its Gibbs energy. Then cool the white tin back to zero, and count its area backwards. If the law is right, you are back at the height where you started.

::: figure fig:low-round-trip {fig=p3-05-third-law-test width=0.95}
The round trip with tin, in J/(mol K). Three sides are measured. The fourth side is at 0 K, and the law says that it is zero.
:::

::: example ex:low-tin (Does the trip close?)
In 1923 Gilbert Lewis and Merle Randall had the measurements of Brønsted for it [@lewis1923, page 450]. We changed them from calories.

| Way | Entropy, J/(mol K) |
| ----- | --- |
| grey tin, warmed from near zero to 25 °C | +38.6 |
| grey to white at 25 °C, from the heat and the Gibbs energy | +7.8 |
| white tin, cooled from 25 °C to near zero | −46.7 |

The sum is −0.3 J/(mol K). *That is less than one percent of the long sides.* So the two crystals have the same entropy at 0 K, within the error of the measurements.
:::

::: figure fig:low-two-tins {fig=p3-05-two-crystals-one-element width=0.85}
Two crystals of tin, two curves, one start. The ends are measured. The shape between them is drawn with a simple model of a crystal.
:::

Look at one detail, for it teaches something. The best value for white tin today is 51.2 J/(mol K) [@robie1995], and Lewis and Randall had 46.7. Their number is too small by a tenth. Still the trip closed. If both crystals are measured with the same thermometer, and the cold end is guessed in the same way for both, the error is nearly the same, and it goes away in the difference.

One trip with tin would not be enough for a law. Lewis and Randall list many more, with sulfur, with chlorine, with salts of silver and lead. Most of them close. The ones that do not close are even more interesting, and they are next.

::: check chk:low-stairs
1. @fig:low-check-stairs has the stairs of an unknown substance. Read off its melting point, the heat of melting and the heat of boiling.
2. Which of the two is larger for nearly all substances, the jump of melting or the jump of boiling? Why?
3. Estimate the heat of boiling of a liquid that boils at 127 °C and has no hydrogen bonds.
4. In @ex:low-tin the middle line would be 0 if the change had no heat and no Gibbs energy. What would you say then about the two areas?
:::

::: figure fig:low-check-stairs {fig=p3-05-check-stairs width=0.85}
For @chk:low-stairs. The entropy of one mole of an invented substance.
:::
