---
title: A longer tail, more salt
---

Two soaps stand on the table. Their heads are the same, and one tail has two carbons more than the other. The soap with the long tail needs four times less before the first balls form. Four times, for two carbons. Can you guess what a third carbon does?

## Each link halves it {#sec:mcl-chain}

::: figure fig:mcl-half-for-each-link {fig=p8-08-half-for-each-link width=1}
Where the balls begin, against the number of carbons in the tail. On the left scale one step up is a factor of ten.
:::

The five round points in @fig:mcl-half-for-each-link are sulfates with 8, 10, 12, 14 and 16 carbons, all at 40 °C [@mukerjee1971]. They have the same head and the same sodium. From the first to the last point the cmc falls from 136 to 0.52 mmol/L, a factor of 260. And yet the points stand in a line, so straight that you can lay a ruler on them.

::: law law:mcl-chain (The line of the tails) {evidence=lab:mcl-one-link-more lean="none: a law of nature, found in measurements"}
In a family of surfactants with one head and straight tails, the logarithm of the cmc falls along a straight line when the tail grows:
$$ \log_{10}\frac{c_\mathrm{cmc}}{\qty{1}{mol/L}} = L_0 - B\,n_\mathrm C . $$ {#eq:mcl-chain}
$n_\mathrm C$ is the number of carbons in the tail. $L_0$ belongs to the head: it is the logarithm for a tail of no carbon, which exists on paper only. $B$ tells what one more carbon does. The line holds for tails from about 8 to 16 carbons.
:::

::: example ex:mcl-chain (From five points to a guess)
*The question.* For the sulfates at 40 °C the best line has $L_0 = 1.54$ and $B = 0.301$. What does one more carbon do? What cmc do you expect for a tail of 13?

*One carbon.* $10^{-0.301} = 0.500$. Each carbon halves the cmc. That is easy to keep in mind, and it is the reason for the factor of four for two carbons.

*Thirteen.* $1.54 - 0.301 \times 13 = -2.37$, and $10^{-2.37} = \qty{4.3e-3}{mol/L}$, so 4.3 mmol/L.

*A check with points that the line has not seen.* The same table has the tail of 9 with 64.6 mmol/L and the tail of 11 with 16.0, both at 21 °C. The line gives 68 and 17. It is 5 or 6 percent too high, and it was made at 40 °C.

*Look back.* 4.3 must lie between the values for 12 and 14, that is 8.6 and 2.2. It does, and it is half of the first and twice the second.
:::

Why a straight line in the *logarithm*? In @sec:mcl-price you saw that the logarithm of the cmc is an energy, the gain of one molecule when it goes from the water into a ball. So the line says something simple: *each CH₂ brings the same gain, wherever it sits in the tail.* Twelve links bring twelve times the gain of one.

::: example ex:mcl-per-link (What one link is worth)
*The question.* How many kilojoules does one CH₂ bring?

*A first try.* A factor of 2 is an energy of $RT\ln 2$. At 40 °C, with $RT = \qty{2.60}{kJ/mol}$, that is 1.8 kJ/mol.

*But a head with a charge brings company.* When it goes into the ball, 0.69 of a sodium ion go with it (@sec:mcl-price), and they also give up their freedom. By @thm:mcl-energy the whole step is worth $(1 + 0.69)$ times as much:
$$ \qty{1.69}{} \times \qty{1.80}{kJ/mol} = \qty{3.0}{kJ/mol} . $$

*Look back.* That is 1.2 times $RT$ for one link, not much more than the jostling of the water. One link would not hold anybody in a ball. Twelve links bring about 36 kJ/mol, and that is why a tail must be long before a surfactant is a soap. (We used the share 0.69 of 25 °C at 40 °C. It changes little.)
:::

## A head without a charge {#sec:mcl-no-charge}

Now you can put this to a test. Take a head that has no charge: a sugar, for example. It has no sodium that goes with it, so the factor $1 + \beta$ is 1. If one CH₂ is worth 3.0 kJ/mol, it must now move the cmc by $e^{3.0/2.48} = 3.4$ at 25 °C, and no longer by 2.

::: figure fig:mcl-two-slopes {fig=p8-08-two-slopes width=1}
Three families. The heads with a charge fall by a factor of 2 for each link, and the two without a charge by a factor of 3.4 and 3.3.
:::

| Carbons in the tail | sugar head, mmol/L | ether head, mmol/L |
| ---: | ---: | ---: |
| 8 | 25 | 9.9 |
| 10 | 2.2 | 0.90 |
| 12 | 0.19 | 0.087 |

Table: Where the balls begin for two families whose heads have no charge, at 25 °C [@mukerjee1971].

Take the sugars in the table. From 8 to 12 carbons the cmc falls from 25 to 0.19, a factor of 132 for four links. The fourth root of 132 is 3.39. We asked for 3.4. The other family, whose head is a short chain with six oxygen atoms in it, gives 3.27 (@fig:mcl-two-slopes).

So one number, 3 kJ/mol for each CH₂, explains two slopes that look different. This is the best sign that the idea is right: *the tail does the same in each family. The head and its ions decide how much of it you see.*

Look at the size too. A tail of 12 with a sugar head needs 0.19 mmol/L, and the same tail with a sulfate needs 8.2, which is 43 times as much. Charged heads push each other away, and this has to be paid when sixty of them sit on one small ball.

::: remark rem:mcl-area-of-a-link (The same price, seen from Volume B1)
In @rem:wat-buried-area one square nanometre of tail that is hidden from water brings about 10 kJ/mol. Then 3 kJ/mol are about 0.3 nm² for one link. Does one link have so much? A straight chain has 0.126 nm for each carbon (@ex:soa-size). Its radius is about 0.2 nm, and the middle of a water molecule stays another 0.14 nm away, so the way round is $2\pi \times 0.34 = \qty{2.1}{nm}$. That gives 0.27 nm² for each link. The two volumes agree. Both numbers are rough, so do not ask for a second digit.
:::

## Salt hides the heads {#sec:mcl-salt}

The second screw is not in the molecule at all. It is on every kitchen table.

::: figure fig:mcl-salt-hides-heads {fig=p8-08-salt-hides-heads width=1}
Left: water without salt. The ions that hide a charge are far away, and the heads keep their distance. Right: with salt the cloud of ions is thin, and the heads sit closer.
:::

Each charged head has a cloud of ions round it, and the thickness of the cloud is the Debye length (@def:com-debye-length). In water without salt, at the cmc, it is 3.4 nm. That is more than the radius of the ball, so each head feels all the others. With 100 mmol/L of table salt it is 0.96 nm. The heads hide from each other, a ball costs less, and it forms earlier (@fig:mcl-salt-hides-heads).

::: figure fig:mcl-cmc-with-salt {fig=p8-08-cmc-with-salt width=1}
Measured values for sodium dodecyl sulfate at 25 °C with table salt, and the line of @eq:mcl-salt. Filled points come from the current, open points from a dye that dissolves in the balls.
:::

How much earlier? You have the tool already. In @thm:mcl-energy the free soap and the free sodium stand in one product, and at the cmc this product is fixed:
$$ c_\mathrm{cmc}\,\bigl(c_\mathrm{cmc} + c_\mathrm s\bigr)^{\beta} = \text{constant} . $$ {#eq:mcl-salt}
$c_\mathrm s$ is the salt that you add. Its sodium counts with the sodium of the soap. This is the mass action of @law:far-mass-action once more: more of one partner, and less of the other is needed. The measured points in @fig:mcl-cmc-with-salt give the share of the sodium that goes along, and this is where our number $\beta = 0.69$ comes from.

::: example ex:mcl-salt (A pinch of salt)
*The question.* Sodium dodecyl sulfate has its cmc at 8.2 mmol/L. What does it become with 100 mmol/L of table salt?

*The constant.* Without salt it is $8.2 \times 8.2^{0.69} = 8.2^{1.69} = 35$, with numbers in mmol/L.

*With salt.* We look for $c\,(c + 100)^{0.69} = 35$. Leave out the small $c$ in the bracket for a first try: $100^{0.69} = 24$, so $c = 35/24 = 1.46$. With 101.46 in the bracket the number moves only in the third digit.

*Look back.* Measured are values from 1.42 to 1.49 mmol/L, by a dye and by the current [@mukerjee1971]. Less than six grams of salt in a litre of water, and the soap begins its balls at a sixth of the amount.
:::

::: derivation der:mcl-salt (From the product to a straight line) {lean="none: two lines of algebra with logarithms"}
Take the logarithm of @eq:mcl-salt:
$$ \log c_\mathrm{cmc} = \text{constant} - \beta\,\log\bigl(c_\mathrm{cmc} + c_\mathrm s\bigr) . $$
So plot $\log c_\mathrm{cmc}$ against the logarithm of *all* the sodium in the water. The points must stand on a line, and its slope is $-\beta$. The four values from the current give $\beta = 0.69$, and the values from a dye give 0.65 to 0.68. For a head with no charge $\beta$ is zero, and the product says that salt does nothing. That is nearly so: the sugar with 8 carbons goes from 25 to 17 mmol/L only when the water has half a mole of salt in a litre.
:::

Two cautions. More salt also makes the balls larger, and in the end they are no balls any more: Chapter 9 of this volume follows them. And an ion with two charges, such as calcium in hard water, does much more than sodium. It can even take a soap out of the water (@sec:soa-one-takes-two).

## A soap that is too cold {#sec:mcl-cold}

Temperature is a weak screw. For sodium dodecyl sulfate the cmc has a flat valley at 25 °C and is 8.67 mmol/L at 10 °C and 9.18 at 50 °C. You saw the reason in @sec:mcl-warm-and-cold: at 25 °C the step takes no heat, and heat is what makes an equilibrium move with temperature.

But below a certain temperature something else happens, and it happens at once.

::: figure fig:mcl-cold-soap {fig=p8-08-cold-soap width=1}
Two lines that cross. The points of the cmc are measured. The line for how much dissolves is drawn as an idea, so that it crosses at about 10 °C.
:::

A soap can also be a crystal. In cold water a little of it dissolves as single molecules, and the rest stays solid. As the water gets warmer, more dissolves. At one temperature the amount that dissolves reaches the cmc (@fig:mcl-cold-soap). From here on the solid has a way out: it goes into balls, and the water can take almost any amount. This temperature is called the *Krafft point* [@wikipediakraffttemperature2026]. For sodium dodecyl sulfate it is near 10 °C [@hammouda2013].

Now you see why nobody makes the tail as long as possible. A long tail lowers the cmc, which saves soap. But it also holds better in the crystal, and that raises the Krafft point [@wikipediakraffttemperature2026]. A surfactant for cold water must have its Krafft point below the temperature of the water, or it lies on the bottom and does nothing. The tails of daily life have 10 to 18 carbons (@def:soa-surfactant), and the two rules hold them there from both sides.

## How to guess a cmc {#sec:mcl-guess}

Three questions, in this order, bring you close enough for most purposes.

1. *Has the head a charge?* With a tail of 12, a charged head needs some 8 mmol/L and an uncharged one some 0.1 or 0.2.
2. *How long is the tail?* For each carbon more or less than 12, divide or multiply by 2 for a charged head, and by a little more than 3 for one without a charge.
3. *Is there salt?* Only for charged heads: use @eq:mcl-salt.

Then look up the measured value, if there is one. A guess that misses by 20 percent is a good guess. One that misses by a factor of 5 tells you that something is in the water, or in the bottle, that you have not thought of.

::: check chk:mcl-chain
1. A sulfate with 10 carbons has its cmc at 33 mmol/L. What do you expect for 13 carbons, with no more than three divisions in your head?
2. A sugar soap and a sulfate both get two carbons more. For which one does the cmc fall by the larger factor, and why?
3. Somebody stirs a teaspoon of salt into soap water that has the soap at half its cmc. Can balls appear although no soap was added?
4. A soap has its Krafft point at 35 °C. What do you see when you put it into water of 20 °C, and what is missing in that water?
:::
