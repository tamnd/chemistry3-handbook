---
title: The Errors of a Chain
---

A perfect chain tells nothing about its maker. Whether the rings chose or the last unit chose, all groups are up. Only where something goes wrong do the two stories part. So we do what a detective does, and look for errors.

## Two stories of one error {#sec:zng-two-stories}

::: figure fig:zng-two-stories {fig=i3-12-one-error-two-stories width=1}
The answer to the prediction on the first page. The fourth unit goes in with the wrong face. Above, the rings decide, and the fifth goes back to the old side. Below, the last unit decides, and all that follow stay on the new side.
:::

Take out your two drawings. When the *rings* decide, the metal does not know that something went wrong. The next propene meets the same rings as always and goes in with the right face. One single group stands on the wrong side, and in the letters there are two *r* side by side: *mmrrmm*.

When the *last unit* decides, the wrong unit is now the last one. The next follows it. From there on all groups stand on the new side, and in the letters there is one single *r*: *mmrmm*.

Natta saw the difference already in 1963. An accident under the influence of the chain end goes on into all later units, he said, while a gate that is itself without a mirror keeps its choice [@nattalecture1963].

::: figure fig:zng-grow {fig=i3-12-grow-a-chain-with-errors width=1 interactive=grow-a-chain-with-errors}
Two chains that grow with the same errors. The marked units went in with the wrong face, by a fixed list of random numbers. Go on unit by unit and count the letters.
:::

## Five windows {#sec:zng-five-windows}

A spectrum does not show a chain from end to end. It shows windows. The carbon atom of a methyl group "sees" two units to the left and two to the right, so it feels *five* units, and that is four letters. Such a window is a pentad. M1 used only one of them, *mmmm* (@eq:tac-pentad).

*Do this with a pencil.* Write *mmmmrrmmmm*, the chain with one wrong unit under site control. Put a window of four letters over it and push it along, one place at a time. Which windows have an *r* in them?

::: figure fig:zng-windows {fig=i3-12-derive-two-two-one width=1}
One wrong unit seen through a window of five units. Above under site control: five windows see it, two as *mmmr*, two as *mmrr*, one as *mrrm*. Below under chain-end control: four windows see the single *r*, two as *mmmr* and two as *mmrm*.
:::

You find *mmmr*, *mmrr*, *mrrm*, *rrmm*, *rmmm*. A window has no direction, so *rmmm* is the same as *mmmr*. The sum is 2 : 2 : 1. For the other chain, *mmmmrmmmm*, it is *mmmr*, *mmrm*, *mrmm*, *rmmm*, and *mmrr* does not appear at all.

::: proposition prop:zng-errors-tell (The errors tell who chose) {lean="none: derived in the text by counting products of chances"}
Let each unit go in with the right face with the chance $p$.

*Site control:* $mmmr : mmrr : mrrm = 2 : 2 : 1$, for every $p$.

*Chain-end control*, with $P$ as the chance that a unit follows the one before: $mmmr : mmrm = 1 : 1$ for every $P$, and *mmrr* is smaller by the factor $(1-P)/P$. With few errors $mmmr : mmrr : mmrm$ is near $1 : 0 : 1$.
:::

::: derivation der:zng-two-two-one (Why it does not depend on p) {lean="none: sums of products, done in the text"}
Under site control each unit is right (chance $p$) or wrong (chance $1-p$), and none asks its neighbour. Look at five units with one wrong one.

- The wrong unit stands at the end of the five. The letters are *mmmr*. There are two ends, so the chance is $2p^4(1-p)$.
- It stands in the second or fourth place: *mmrr*, again $2p^4(1-p)$.
- It stands in the middle: *mrrm*. There is only one middle, $p^4(1-p)$.

The same letters also come up when *four* units are wrong and one is right. That adds $2p(1-p)^4$, $2p(1-p)^4$ and $p(1-p)^4$. In each sum the factors are 2, 2 and 1, whatever $p$ is.

Under chain-end control the *letters* are independent and not the units. An *m* has the chance $P$, an *r* has $1-P$. Then *mmmr* and *mmrm* can both be read in two directions, and each has $2P^3(1-P)$. For *mmrr* there are two *r*, so it has $2P^2(1-P)^2$.
:::

::: example ex:zng-one-error-in-twenty (One error in twenty, by the rings)
*Given.* Site control, $p = 0.95$.

*No error:* $mmmm = 0.95^5 + 0.05^5 = 0.774$.

*One error:* $0.95^4 \times 0.05 = 0.0407$. So *mrrm* has 0.041, and *mmmr* and *mmrr* have 0.081 each.

*Read it.* The five units of a window are all right in 77 of 100 cases, though 95 of 100 units are right. A window forgives nothing.
:::

::: example ex:zng-the-other-story (One change in ten, by the chain end)
*Given.* Chain-end control, $P = 0.90$.

*No r:* $0.90^4 = 0.656$. *One r:* $2 \times 0.90^3 \times 0.10 = 0.146$ for *mmmr* and the same for *mmrm*. *Two r:* $mmrr = 2 \times 0.90^2 \times 0.10^2 = 0.016$ and *mrrm* $= 0.008$.

*Read it.* A catalyst with site control and $p = 0.92$ has nearly the same *mmmm*, 0.659. As plastics the two look equally regular, and only their errors tell them apart.
:::

::: figure fig:zng-bars {fig=i3-12-pentads-as-bars width=1}
Two chains with the same share of *mmmm*, computed. On the left the rings chose, $p = 0.92$. On the right the chain end chose, $P = 0.90$. The nine shares of each chain are in the data folder of this chapter.
:::

## Where the windows stand in a spectrum {#sec:zng-read-spectrum}

::: figure fig:zng-lines {fig=i3-12-lines-of-a-carbon-spectrum width=1}
The region of the methyl groups in a spectrum of carbon-13. The places of the lines are measured [@boggioni2017], and their heights are computed for the two chains of @fig:zng-bars. The line of *mmrm* lies on that of *rmrr*.
:::

Each window has its own place in the spectrum of carbon-13. For *mmmm* it is 19.6 ppm, for *rrrr* about 18.1 [@boggioni2017]. When the spectrum is measured with enough patience, the areas count carbon atoms (@law:shi-area-counts). So the areas of the lines are the shares of the windows. All of this fits in less than 2 ppm.

Then the test needs two divisions. Divide *mmmr* and *mmrr* by *mrrm*. Do 2 and 2 come out?

*Now with real numbers.* A paper from 2026 gives the pentads of eight samples from catalysts of the solid kind [@li2026pentads]. In one of them *mmmr*, *mmrr* and *mrrm* have 2.13, 2.07 and 1.05 percent. That is 2.03 : 1.97 : 1, as near to 2 : 2 : 1 as one can wish. The rings are not there, but the gate at the edge of the crystal does the same: it decides by its own shape.

But be careful. From *mrrm* = 0.0105 one gets an error in about 90 units, and then *mmmm* should be 94.6 percent. Measured are 90.2. Where are the missing four percent? In windows such as *rmmr* and *rrrr*, which a single gate with so few errors would hardly make. So besides the good gates there are worse ones on the crystal. The ratio is a necessary test and no sufficient one.

In another sample of the same table it is 8.0 : 3.4 : 1, and neither of the two stories fits. You find all eight in @lab:zng-read-the-errors.

::: figure fig:zng-check-choice {fig=i3-12-check-who-made-the-choice width=1}
For @chk:zng-choice. Shares of a few windows in three plastics, in percent, made up.
:::

::: check chk:zng-choice (Who made the choice?)
Look at the three plastics in @fig:zng-check-choice.

1. In which one did the metal choose, and in which one the chain end?
2. What is odd about the third? Name a mixture that could look like this.
3. Why does *mmmm* not help you with question 1?
4. Write the letters of a chain in which the metal chooses and *two* units in a row go in wrong.
:::

## How small a choice {#sec:zng-small-choice}

How much must the wrong face cost, so that only one unit in twenty goes wrong? The two faces go in with two rates, and the ratio of the rates is $p/(1-p)$. It comes from the difference between two passes, $\Delta\Delta G^\ddagger$ (@sec:zng-quarters):

$$ \Delta\Delta G^\ddagger = RT \ln\frac{p}{1-p} . $$ {#eq:zng-choice}

::: example ex:zng-how-small-a-choice (What an error costs)
*At 25 °C* $RT = 8.314 \times 298.15 = 2479$ J/mol.

*One error in twenty:* $2.479 \times \ln(0.95/0.05) = 2.479 \times 2.944 = 7.3$ kJ/mol.

*One error in a hundred:* $2.479 \times \ln 99 = 11.4$ kJ/mol.

*The difference:* 4 kJ/mol more make the chain five times cleaner.
:::

::: figure fig:zng-energy {fig=i3-12-energy-of-a-choice width=1}
The share of right units against the difference of the two passes, computed at 25 °C and at 70 °C with @eq:zng-choice.
:::

Eleven kilojoules per mole is less than five times $RT$. So little stands between a chain with order and a chain without. One methyl group that stands a little too near is enough.

Can one compute such a difference beforehand? In 2024 a group did it for the solid kind of catalyst with two helpers in four forms. For one of them they got a difference of 3.2 kcal/mol, which is 13.4 kJ/mol, and for another only 1.1 kcal/mol. So they foretold 99.0 and 82.7 percent of right units. In the experiment the first plastic had an isotactic index of 98.7 and the second one of 91.2 [@feng2024]. The index is another quantity than $p$, so the numbers need not be equal. But the order is right: the smaller choice makes the worse plastic.

*And the warm?* In @eq:zng-choice the temperature stands in front. If the difference of the passes stays the same, more units go wrong in the warm. At 11.4 kJ/mol it is 1.0 percent at 25 °C and 1.8 percent at 70 °C.
