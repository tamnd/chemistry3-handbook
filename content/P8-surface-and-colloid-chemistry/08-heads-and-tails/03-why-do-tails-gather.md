---
title: Why do tails gather?
---

"Tails hate water." It is short, it is easy to remember, and it explains nothing. Try it on a sticking door: "The door hates to open." You would ask what holds it. So let us ask the same here. What does the soap gain in a ball, how much is it, and who gets it?

## A price for one molecule {#sec:mcl-price}

Think of a single soap molecule in water that has balls in it. It has two places to be: alone in the water, or in a ball. All day long molecules go from one place to the other and back. At rest as many leave the balls as join them, so for one molecule neither place is better than the other.

But the two places are not alike. In the water our molecule has much room. There are 55.4 mol of water in a litre and only 0.0082 mol of soap, so of every 6750 molecules one is a soap. Room is freedom, and freedom counts (@sec:pot-solute). The ball offers no such room. It must offer something else that is worth as much. So the cmc tells you the price: *the emptier the water still is when the balls begin, the more a place in a ball is worth.*

You know the tool for this sum. It is $\Delta G^\circ = -RT\ln K$ (@eq:ext-rule).

::: example ex:mcl-energy (What is a place in the ball worth?)
*The question.* The cmc of sodium dodecyl sulfate at 25 °C is 8.2 mmol/L [@mukerjee1971]. What does one mole gain when it goes from the water into balls?

*The share in the water.*
$$ X_\mathrm{cmc} = \frac{\qty{0.0082}{mol/L}}{\qty{55.4}{mol/L}} = \qty{1.48e-4}{} . $$

*The soap by itself.* $RT \ln X_\mathrm{cmc} = \qty{2.479}{kJ/mol} \times (-8.82) = -21.9$ kJ/mol.

*The sodium.* The heads carry a minus, and they do not come alone. Of each hundred sodium ions, about 69 stay so close to the ball that they travel with it. They give up their room too, and they had as much of it as the soap. So the step costs $1.69$ such pieces of freedom, and the place in the ball must pay for all of them:
$$ \Delta G^\circ = 1.69 \times (\qty{-21.9}{kJ/mol}) = \qty{-37}{kJ/mol} . $$

*Look back.* That is about 15 times $RT$, the measure of the jostling in warm water. It is enough to gather the soap, and it is small enough to let each molecule go again. A bond between two carbon atoms is worth some ten times as much, and nobody shakes it open at 25 °C.
:::

The 69 in a hundred is a measured number. @sec:mcl-salt shows where it comes from.

::: theorem thm:mcl-energy (The cmc is an energy) {lean="none: a limit for a large number of partners, with ideal solutions"}
In a dilute solution, let $N_\mathrm{agg}$ soap molecules and $\beta N_\mathrm{agg}$ of their counter-ions join to one ball, with $N_\mathrm{agg}$ large. Then for one mole of soap that goes from the water into a ball
$$ \Delta G^\circ = RT\,\bigl(\ln X_1 + \beta \ln X_\mathrm{ion}\bigr) , $$ {#eq:mcl-step}
where $X_1$ and $X_\mathrm{ion}$ are the shares of free soap and of free counter-ions among all molecules of the water at the cmc. Without added salt both are $X_\mathrm{cmc}$, and
$$ \Delta G^\circ = (1+\beta)\,RT \ln X_\mathrm{cmc} . $$ {#eq:mcl-energy}
For a head without a charge $\beta = 0$.
:::

::: derivation der:mcl-energy (From one big equilibrium) {lean="none: the limit of a sum of logarithms"}
Write the ball as the product of a reaction, with $N$ for $N_\mathrm{agg}$:
$$ N\ \text{soap} + \beta N\ \text{ions} \rightleftharpoons \text{ball}, \qquad K = \frac{X_\text{ball}}{X_1^{\,N}\,X_\mathrm{ion}^{\,\beta N}} . $$
For one mole of soap we need the $N$th part of $-RT\ln K$:
$$ -\frac{RT}{N}\ln K = RT\,\bigl(\ln X_1 + \beta \ln X_\mathrm{ion}\bigr) - \frac{RT}{N}\ln X_\text{ball} . $$
The last term is small when $N$ is large. Suppose that balls are one part in a million, so that $\ln X_\text{ball} = -13.8$. With $N = 60$ the term is then 0.23 $RT$, or 0.6 kJ/mol, beside 37. Leave it out, and @eq:mcl-step stands there.
:::

One use you can see at once. The left side of @eq:mcl-step is fixed at a given temperature. So the product of free soap and free ions, the ions with their exponent $\beta$, is fixed at the cmc too. Put more sodium into the water, and less soap is enough. We come back to this in @sec:mcl-salt.

## What the water gains {#sec:mcl-water-gains}

So one mole gains 37 kJ. Where do they come from? Your first guess may be that the tails pull each other. They do, a little, as all molecules do. But they were not lonely before: in the water each tail touched water on all sides, and that touch is a pull too. A small drop of oil even spreads on clean water (@sec:wat-at-the-wall). So the pull between the tails is not the answer.

Look at the water (@fig:mcl-water-gets-its-freedom).

::: figure fig:mcl-water-gets-its-freedom {fig=p8-08-water-gets-its-freedom width=1}
Two tails in water, apart and together. The dark molecules of water stand beside a tail and can turn in fewer ways. Together the tails have fewer such neighbours. Those that left are free again. We drew the molecules flat and counted them; nothing here is measured.
:::

A water molecule in the open can point its hands in any direction, because there is a partner everywhere. Beside a tail there is none on one side. It keeps its bonds by turning its hands *along* the tail, and it pays with ways to turn. Volume B1 has the whole story and its proof with warm water (@def:wat-hydrophobic-effect, @sec:wat-proof). When two tails lie side by side, some of this water goes back into the open and has all its ways again. The tails have hardly gained anything. *The water has.*

Then the 37 kJ/mol should come from order and not from heat. That is a claim, and we can test it.

## Warm and cold {#sec:mcl-warm-and-cold}

How do you measure the heat of a step that you cannot see? You warm the solution. If a step takes up heat, it goes further in the warm. If it gives heat, it goes back (@law:keq-vant-hoff). If it does neither, warming does nothing to it.

So look at the cmc of sodium dodecyl sulfate against the temperature. These are values of one laboratory [@mukerjee1971].

| Temperature, °C | 10 | 20 | 25 | 30 | 40 | 50 | 60 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| cmc, mmol/L | 8.67 | 8.25 | 8.16 | 8.23 | 8.60 | 9.18 | 10.16 |

Table: Where the balls begin, for sodium dodecyl sulfate at seven temperatures [@mukerjee1971].

The numbers fall first and then rise. At 25 °C they lie at the bottom of a valley. There a small change of the temperature does nothing. So at 25 °C *no heat* goes in or out when a tail goes into a ball. The gain of 37 kJ/mol is all in the other column, $-T\Delta S$. It is order, or rather the end of order: freedom for the water.

::: figure fig:mcl-heat-and-order {fig=p8-08-heat-and-order width=1}
The step from the water into a ball, split into heat and order at three temperatures. The sum hardly changes. The two parts change a lot, and at 50 °C a third of the gain is heat.
:::

The slope on each side of the valley gives the heat at other temperatures, and @fig:mcl-heat-and-order has three of them. We computed them with @eq:mcl-energy from a smooth curve through the values, with $\beta = 0.69$ at each temperature.

| Temperature, °C | $\Delta G^\circ$ | $\Delta H^\circ$ | $-T\Delta S^\circ$ |
| ---: | ---: | ---: | ---: |
| 10 | −35 | +7 | −42 |
| 25 | −37 | 0 | −37 |
| 50 | −40 | −13 | −27 |

Table: The step into a ball in kJ/mol, computed by us from the measured cmc. The heat is good to about 2 kJ/mol.

Read it line by line. In the cold the step *takes* heat, and still it goes. This is the third of the four cases of @sec:gib-four-cases: the order pays for the heat. In the warm it gives heat, and the share of the order gets smaller. A warm crowd of water molecules turns so wildly that a tail does not hold it in line any more, so there is less freedom to win. But then some water molecules at a tail have lost a bond, and they get it back when the tail goes.

And the sum? From 10 to 50 °C it moves from −35 to −40, although each part moves by 15 or 20. The two parts change against each other. You will meet this often where water is in the play. It has a name, *compensation*, and it warns you: *a Gibbs energy that hardly moves does not mean that nothing happens behind it.*

So "tails hate water" is wrong in two ways. The tail does not mind, and at room temperature no bond is won or lost in the balance. The water minds, and what it minds is its freedom.

## Who pulls the other way? {#sec:mcl-heads-push}

If a place in the ball is so good, why does not all the soap go there from the first molecule on? The room in the water is one reason. The heads are the other. They all have a minus, and in a ball they must stand side by side.

There is a surfactant with which you can see this alone. Its name is dimethyl dodecyl amine oxide, its tail has 12 carbons, and its head has no charge as a whole. Its cmc is 2.1 mmol/L at 27 °C. An acid gives the head a plus. It is the same molecule with the same tail and one more proton, and now it needs about 7 mmol/L [@mukerjee1971]. *Nothing but the charge has changed, and the balls begin three times later.*

So each ball is a truce. The tails bring the molecules together because of the water, and the heads push them apart. The next section shows what comes out of it: a crowd of a certain size.

::: check chk:mcl-why-tails-gather
1. A surfactant without a charge has a cmc of 0.19 mmol/L at 25 °C. What is a place in its ball worth, in kJ/mol?
2. At 10 °C the step takes up heat. Why do the balls form all the same?
3. A friend says: "The cmc is lowest at 25 °C, so the soap likes the balls best there." Compare with the column of $\Delta G^\circ$. What do you answer?
4. Look at @fig:mcl-water-gets-its-freedom. Which molecules gained most when the tails met: the tails, the water beside them, or the water far away?
:::
