---
title: Why oil hides
---

"Oil and water repel each other." You have heard this sentence, and perhaps you have said it. Test it. If they repelled each other, a drop of oil on clean water should pull itself together into a ball that touches the water as little as it can. But a small drop of cooking oil on clean water spreads out into a wide thin film. The water holds it. So the two attract each other, and still they part. We need a better reason.

## The water at the wall {#sec:wat-at-the-wall}

Follow a single molecule of water. In the middle of the glass it holds on to its neighbours with hydrogen bonds, and it can point its hands in any direction, because there is a partner on each side. It turns all the time, and it swaps partners faster than anything you can imagine.

Now put a molecule of methane next to it. Methane has no lone pair to offer, and its hydrogens do not hold one either. A hand that points at the methane finds no partner. What does the water do? It does not give up its hydrogen bonds. It turns so that its hands run *along* the methane and not into it. Around a small molecule this works well, and nearly all of the bonds survive.

::: figure fig:wat-cage {fig=b1-02-ways-of-a-water interactive=water-cage width=1}
Left, a molecule of water in the open, with six directions for its bonds, all of them good. Right, the same molecule beside an oily wall. The directions that point into the wall are lost, and three are left. A flat model that counts and does not measure. On the screen you can turn the cage of water around one methane.
:::

So where is the price? It is in the turning. Of the many ways in which this molecule could stand before, only some are left. It has kept its bonds and lost its freedom. You know from @def:why-ways what that means. *Fewer ways are less entropy, and with less entropy the Gibbs energy goes up.* The energy of the bonds need not change at all.

And now the oil. Two oily molecules that float apart each have a full coat of such water. When they come together, the water between them must leave. It goes back into the open and gets all its directions back. The oil has gained almost nothing. The *water* has gained.

::: figure fig:wat-who-gains {fig=b1-02-who-gains-what width=1}
Two oily balls in water, apart and together. The dark molecules of water stand at an oily surface and have fewer ways to turn. Count them on both sides. Those that became free are the reason why the balls stay together. Each frame has 40 molecules of water. Apart, 26 of them stand at the oil, and together 20.
:::

::: definition def:wat-hydrophobic-effect (Hydrophobic effect) {lean="none: a definition"}
Oily molecules or oily parts of molecules gather in water, because less oily surface then meets the water, and the water has more ways to be arranged. This is the **hydrophobic effect**. It comes from the water, and it needs no pull between the oily parts beyond the one that all molecules have.
:::

The name means "afraid of water", and it is not a happy one. No molecule is afraid of anything. Some books also speak of a "hydrophobic bond". There is no bond: take the water away, and the effect is gone.

## What one square nanometre costs {#sec:wat-square-nanometre}

Can we guess the size? Take the model of @fig:wat-cage at its word. In the open a molecule of water has 6 directions, at the wall 3. By @eq:why-boltzmann one mole of such molecules loses $R \ln(6/3) = R \ln 2$. A water molecule is about 0.3 nm wide, so about ten of them stand on 1 nm² of wall. The price for one mole of such squares at 25 °C is

$$ 10 \times RT \ln 2 = 10 \times \qty{2.48}{} \times \qty{0.69}{} = \qty{17}{kJ/mol}. $$

This little sum stands in *Cell Biology by the Numbers* [@bionumbershydrophobic2026]. Six and three are guesses, so expect no more than the right size.

What does an experiment say? It is a simple one. Shake a pure oil with water until the water can take no more, and measure how much is in it. In 1981 a laboratory of the National Bureau of Standards did this at 25.0 °C for many oily liquids [@wasik1981]. One litre of hexane is 7.6 mol of hexane, and one litre of the water beside it holds only about a tenth of a millimole. The ratio of the two numbers gives an energy, in the same way as the hooks of @sec:wat-hundred: each factor of ten is 5.7 kJ/mol. For hexane the ratio is $10^{4.73}$, so to bring one mole of hexane from its own liquid into water costs $4.73 \times 5.71 = 27$ kJ/mol.

Now do this for a row of molecules that grow by one $\ce{CH2}$ each time, and ask how much *surface* each of them shows to the water.

::: figure fig:wat-transfer {fig=b1-02-transfer-against-area width=0.95}
The price of bringing oily molecules from their own liquid into water at 25 °C, against the surface that the water can reach. The energies follow from measured ratios [@wasik1981, Table 3 and 4]. We computed the surfaces for stretched molecules, with a ball of 0.14 nm for the water that rolls over them. Both lines rise by about 10 kJ/mol for each square nanometre.
:::

The points lie on straight lines. Pentane, hexane, heptane and octane rise by 9.8 kJ/mol for each square nanometre. Benzene with longer and longer tails rises by 10.3. One $\ce{CH2}$ adds 0.31 nm² and costs 3.1 kJ/mol, so each further $\ce{CH2}$ makes an oil about 3.5 times as hard to dissolve.

::: remark rem:wat-buried-area (The price of an oily surface)
At room temperature each square nanometre of oily surface that is hidden from the water is worth about 10 kJ/mol.
:::

This is a fit, and not a law of nature. Look at the figure again. The two lines are parallel, but they do not lie on each other, and neither of them goes through zero. Benzene has nearly the surface of pentane, yet it costs 9 kJ/mol less. The flat faces of its ring hold water a little by their electrons. So the rule is good for a *difference*, when more or less of the same kind of surface is hidden. It is poor for a whole molecule. Another way to define the surface gives another number.

::: example ex:wat-one-nm2 (What is one square nanometre worth?)
Two oily spots of a molecule meet and hide 1.0 nm² of surface from the water in all. How many times more often are they together than apart at 25 °C, if nothing else changes?

*Solution.* The gain is 10 kJ/mol. The ratio is $e^{10/2.48} = e^{4.03} = 56$.

*Check.* Use the step of ten. $10/5.7 = 1.75$ steps, and $10^{1.75} = 56$. How large is such a spot? One $\ce{CH2}$ group in a tail shows about 0.3 nm² to the water, so three or four of them, counted on both partners together, are enough. A tiny contact makes odds of fifty to one.
:::

A protein hides many square nanometres when it folds. So here is the hold that @sec:many-weak-holds left open, and for most proteins it is the largest one on the side of the fold.

## Two balls meet {#sec:wat-two-balls}

How near must two oily things come? Contact is not needed. It is enough that no water fits between them.

::: figure fig:wat-vanishes {fig=b1-02-area-that-vanishes width=0.95}
Two oily balls of radius 0.5 nm come together. The curve is the surface that water can no longer reach, computed for a molecule of water with a radius of 0.14 nm. While the gap is wider than one molecule of water, 0.28 nm, nothing changes. At contact 1.13 nm² are gone. The scale on the right turns this into energy with @rem:wat-buried-area.
:::

In @fig:wat-vanishes nothing happens until the gap is 0.28 nm, the width of one molecule of water. Then the curve climbs. At contact the two have lost 1.13 nm² of 10.3, and by the rule this is 11 kJ/mol. So the reach of the effect in this picture is one molecule of water, and no more. It is a short hold, like the contact of clouds, but a stronger one.

Drops of oil go further. They do not stop at contact, they become one ball. Two equal drops have together 21 percent less surface once they are one. That is what you saw on the soup.

## The proof is in the warm water {#sec:wat-proof}

We said that the price is paid in ways and not in broken bonds. That is a strange claim, and it can be tested. If bonds broke, dissolving oil would take in heat, and like most things that take in heat it would go better in warmer water. The same laboratory measured propylbenzene, an oil with a ring and a short tail, at four temperatures [@wasik1981, Table 1].

| Temperature, °C | Propylbenzene in the water, 10⁻⁴ mol/L | Doubt |
| --- | --- | --- |
| 15.0 | 4.26 | 0.05 |
| 20.0 | 4.25 | 0.12 |
| 25.0 | 4.32 | 0.02 |
| 30.0 | 4.45 | 0.05 |

Table: How much propylbenzene water takes up, and the doubt of each number, which the report gives for a level of 95 percent [@wasik1981, Table 1].

From 15 to 20 °C nothing changes. The report puts the lowest point near 20 °C, and for other liquids of this family it names 18 °C. At the lowest point the solubility does not care about the temperature, so *no heat* goes in or out. Yet the oil does not dissolve: to bring a mole of it into water costs 24 kJ/mol. With no heat in the account, the 24 kJ/mol must stand in the other column, $-T\Delta S$. At room temperature the hydrophobic effect of a small molecule is entropy, and nothing else.

At 30 °C the solubility has begun to rise. The cage gets looser, some hydrogen bonds do break, and heat enters the account. So the split between heat and ways depends on the temperature. It also depends on the size. Around a molecule like methane the water can keep its bonds. Along a wall of several nanometres it cannot, some hands stay empty, and there the price is paid in energy too. How the two pictures join in between is still a matter of research, and the origin of the effect is not fully understood [@wikipediahydrophobiceffect2026].

## Which side meets the water? {#sec:wat-which-side}

Most molecules of life are neither oil nor salt. They have a side of each kind. A molecule of soap has a long oily tail and a charged head. A chain of amino acids has oily groups and charged groups in a row. What do they do in water?

They do whatever hides the most oil and leaves the charges wet. Soap makes small balls with the tails inside. A chain folds so that most of its oily groups are in the middle. The fat-like molecules in the skin of a cell lie in two layers, tail to tail. Nobody arranges this. If you can paint the oily parts of a molecule in one colour and the polar parts in another, you can foretell which side it turns to the water. In this volume the oily parts are ochre and have a small drop, and the polar ones are green.

How do you decide on a group? Look for O and N. A group that has only C and H is oily. A group with a charge is as far from oil as can be. An $\ce{OH}$ or an $\ce{NH}$ is polar, because it has a hand for the water. And weigh them against each other: butan-1-ol, with one $\ce{OH}$ on four carbon atoms, still costs $1.10 \times 5.71 = 6$ kJ/mol to bring from its own liquid into water, but pentane, which has a $\ce{CH3}$ in the place of the $\ce{OH}$, costs 24. *One group in the right place is worth 18 kJ/mol.*

::: check chk:why-oil-hides
1. Which side of each molecule in @fig:wat-which-side meets the water?
2. An oily molecule is brought into water at 18 °C, and no heat goes in or out. Why does this still cost Gibbs energy?
3. A contact hides 0.5 nm² of oily surface. What is it worth, and which odds does this give?
4. Somebody dries two oily balls completely and puts them side by side in air. Is there a hydrophobic effect between them?
:::

::: figure fig:wat-which-side {fig=b1-02-check-which-side width=0.95}
Four molecules, marked A to D. For each of them decide which part turns to the water.
:::
