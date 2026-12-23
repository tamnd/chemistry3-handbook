---
title: Leaving First
---

A crowded bromide, a shut back door, and still half of it is gone in less than a minute. Who opens the door? A good way to find out is to count who takes part. In an SN2 reaction the nucleophile is there in the one step, and so twice the nucleophile gives twice the rate. If a partner has no part in the slow step, the rate does not notice how much of it there is.

@fig:sub-partner shows this test for two substances. On the left is your old friend 2-iodooctane. On the right is 1-bromo-2,2-dimethylpropane, the slowest of the five bromides of @sec:sub-from-behind, now in ethanol with 30 % water.

::: figure fig:sub-partner {fig=o1-08-partner-does-not-count width=1}
More of the partner, and what the rate does. Left: the loss of the hand of 2-iodooctane near 30 °C, computed from the angles of 1935 [@hughes1935]. Right: 1-bromo-2,2-dimethylpropane at 95 °C, as printed in 1946 [@dostrovsky1946d].
:::

On the left, more iodide makes the reaction faster, and the line starts at zero. No iodide, no exchange. On the right there is 13 times more hydroxide at the last point than at the first one, and the constant stays at 1.54, 1.54 and 1.53. The hydroxide ion is a strong nucleophile, and yet the reaction does not notice it.

If even hydroxide does not count, then the weaker nucleophile water does not count either. That is how the two authors argued. So no nucleophile is there in the slow step. Then only one thing can happen in it: the bond between carbon and bromine opens *before* the new partner comes.

## Two steps {#sec:sub-two-steps}

@fig:sub-three-sn1 shows such a reaction in three ways, for 2-chloro-2-methylpropane in water. This time there are five moments. Follow the numbers through the middle row first.

::: figure fig:sub-three-sn1 {fig=o1-08-three-panels-sn1 width=1}
2-Chloro-2-methylpropane and water: the arrows, the energy and the view in space. For its close relative, the bromide, in ethanol with 20 % water, the first hill is 97 kJ/mol high, computed from the rates at 25 and 55 °C [@cooper1948]. The other heights are drawn by eye.
:::

In moment 1 the pair of the C-Cl bond begins to move toward chlorine. At 2, on top of the first hill, the bond is half open. In moment 3 chloride has left. The carbon atom has only three bonds now and an empty place, and it has the charge +1. Such a carbon atom with a plus sign is a carbocation, the one that you met in @sec:hil-two-measurements. It stands in a valley between two hills. So it is a real particle with a short life, and not a transition state.

Then water comes with a pair of its oxygen atom. The second hill, moment 4, is low, for an ion with an empty place and a neighbour with a pair do not need much energy to meet. In moment 5 the oxygen atom has the plus sign. In a last fast step, which is not drawn, another water molecule takes a proton from it. The product is 2-methylpropan-2-ol.

::: definition def:sub-sn1 {lean="none: a definition, with nothing to prove"}
**SN1.** An SN1 reaction is a nucleophilic substitution in two steps. In the first and slow step the bond to the leaving group opens, and a carbocation is left. In the second and fast step a nucleophile gives it a pair of electrons.
:::

The 1 in the name counts the partners in the slow step. There is one, the substance itself. So the rate depends only on its amount:
$$ r = k\,c_\mathrm{RX}. $$ {#eq:sub-first-order}
Compare this with @eq:sub-second-order, which has the nucleophile in it. Here the half-life is $0.693/k$ from the first day to the last one, however much base or iodide you add.

## Why the crowded one is fast {#sec:sub-crowd-helps}

Now the answer to the puzzle is near. In an SN2 reaction five partners stand round one carbon atom, and branches are in the way. In the first step of SN1 nobody comes in. One partner goes out, and four become three. There is nothing to crowd.

Branches even help. @sec:hil-why-methyl-helps shows why: the bonds of the neighbouring CH₃ groups share a little of their electrons with the empty place, and this lowers the energy of the ion. Three neighbours do it better than two. By how much? In ethanol with 20 % water at 55 °C, 2-bromo-2-methylpropane exchanges its bromine with the constant $\qty{0.0101}{1/s}$, and 2-bromopropane with $\qty{0.00000237}{1/s}$ [@bateman1940]. The third branch makes the reaction more than 4000 times faster, where in SN2 each branch made it slower.

::: model mod:sub-branches-help (Branches speed up SN1) {lean="none: a summary of measurements"}
In an SN1 reaction, the more carbon neighbours the plus sign has, the faster the reaction: tertiary before secondary. At a primary or a methyl carbon atom a free cation has too much energy, and the SN1 way is not seen in ordinary solvents.
:::

But stop. The bromide on the right side of @fig:sub-partner is primary, and hydroxide did not count there. Is this not against the model? It is, almost. That reaction is extremely slow: at 95 °C half of the bromide is still there after 52 days. And when we look at its product below, we shall see a trick.

## What happens to the hand {#sec:sub-sn1-hand}

An SN2 act turns the centre inside out, each time. What does an SN1 reaction do? Look at the ion in @fig:sub-flat, and turn it.

::: figure fig:sub-flat {fig=o1-08-flat-cation-turn width=1 interactive=flat-cation-turn}
The cation of @fig:sub-three-sn1 with a water molecule on each side. Its carbon skeleton is flat, and the two sides are the same. The shape is calculated, and the distance of the water molecules is chosen for the drawing.
:::

The four carbon atoms lie in one plane. Water can come from the left or from the right, and nothing in the ion tells it which side is better. So if the start had a hand, you expect both hands in the product, half and half. Then each hand cancels the turn of the other one, and the light leaves the product as it came in.

Is it so? In 1937 the group in London asked this with 1-chloro-1-phenylethane, the chloride of @exr:mir-chlorides-1937. The benzene ring shares the charge of its cation, and so it goes the SN1 way. They measured the turn of the alcohol that was made [@hughes1937phenyl].

To read such a number, you must know how far a chloride of one hand only turns the light. In 1937 nobody knew it, as that problem says. The authors took the highest value that had been seen, 53.8 degrees, and by this measure the alcohol had kept 17.5 % of the hand. In 1953 two chemists near Chicago found that the true value lies between 109 and 133 degrees [@burwell1953]. So the chloride of 1937 had been less pure than its makers thought, and it had kept more: about 40 % of its hand, and not 17.5 %.

::: example ex:sub-not-quite-half
**A little more than half.** *In water, the alcohol kept about 40 % of the full turn of the light, with the turned hand. Which share of the molecules was covered from behind?*

*Solution.* Let $b$ be the share from behind and $f$ the share from the front. All molecules are one or the other, so $b + f = 100\,\%$. Each molecule from the front cancels one from behind, so the part that is left is $b - f = 40\,\%$. Add the two lines: $2b = 140\,\%$, and $b = 70\,\%$.

*Check.* Then $f = 30\,\%$, and $70 - 30 = 40$. This is the measured excess. It is not an exact number: two such runs differed by a third, and with the limits of 1953 the share is 68 or 72 %.
:::

So it is not half and half. Somebody disturbs the balance. Who? @fig:sub-two-doors has a picture that explains it.

::: figure fig:sub-two-doors {fig=o1-08-front-and-back-door width=1}
The flat cation seen from its edge. Left: chloride has left a moment ago and still covers the front. Right: water has pushed in, and both sides are open. A model, not a photograph.
:::

At the moment when the bond has opened, the chloride ion is still beside the carbon atom. It stands before the front door. A water molecule that comes now can only come from behind. If the cation lives longer, chloride drifts away, and both doors are open. So the share tells how long the ion lived before a partner took it.

This picture can be tested. In a solvent with little water, the cation waits longer for its partner. So there should be less turning left over. @fig:sub-hand-lost shows the numbers.

::: figure fig:sub-hand-lost {fig=o1-08-hand-lost-in-part width=1}
How many molecules were covered from behind, computed from the turns of the light of 1937 [@hughes1937phenyl; @hughes1937octyl]. The three shares of the chloride rest on the value of 1953 for a pure hand [@burwell1953]. The 83 % holds the correction of the authors; without it the number is 67 %. The top bar and the bottom bar are the two limits.
:::

From about 70 % in water, the share falls to 56 % and 52 % when propanone takes the place of most of the water. The authors saw it in the same way: the more the water is diluted, the nearer the result comes to half and half. The test is not perfect, for the runs in water were done at 20 °C and those with propanone at 70 °C.

2-Bromooctane has no ring that shares its charge. The authors took sample B of @lab:mir-angles-of-1937. Bromide ions that have left turn some of the molecules that still wait, as iodide does in @sec:sub-turn, and the authors corrected for this. Then 83 % of the molecules were covered from behind. This number can be read in two ways. The authors counted the reaction as SN1, with a cation of so short a life that the front door hardly opens. But water could also come from behind *before* the bromide has left. That is an SN2 act with the solvent, and it turns the hand too. The share by itself cannot tell you which reading is right, and @sec:sub-streams comes back to this question.

::: misconception mis:sub-half-and-half
"SN1 always gives half and half." It is a good first guess, because the cation is flat. But the measured shares of the chloride in @sec:sub-sn1-hand lie between 52 and 70 %. Half and half is the limit for a cation that lives long. So a part of the hand often stays, and it is the turned one. When each molecule reacts only once, a hand that is lost *in part* is a sign that not all of the acts were SN2. The iodide of @sec:sub-turn is another case: there the same molecules react again and again, and the hand is lost by SN2 acts.
:::

## What happens to the skeleton {#sec:sub-sn1-skeleton}

A cation that waits can do something else in the meantime. In water, 2-bromo-3-methylbutane should give an alcohol with the OH where the bromine was. But more than 90 % of the product is 2-methylbutan-2-ol, with the OH on the carbon atom *beside* it [@libretexts2026p]. @fig:sub-moves-house shows how this happens.

::: figure fig:sub-moves-house {fig=o1-08-cation-moves-house width=1}
A hydrogen atom moves to the carbon atom beside it, together with the pair of its bond. Then the plus sign is where the hydrogen atom was. The proton that leaves oxygen at the end is not drawn.
:::

The curved arrow starts at a bond, as always, and ends where the pair makes the new bond. The hydrogen atom goes with its pair, so it leaves an empty place behind. Before the step the plus sign had two carbon neighbours, and after it there are three. The energy goes down, and this is why the step is fast enough to win against water.

A methyl group can move in the same way, when there is no hydrogen atom to do it. That is the trick of our slow primary bromide. With ethoxide in dry ethanol, the SN2 way, 1-bromo-2,2-dimethylpropane gives an ether with its old skeleton. In watery ethanol it gives an ether and an alkene with another skeleton: a methyl group has moved over, and the new partner is on a tertiary carbon atom [@dostrovsky1946d]. So a bad primary cation is not found in the flask. Whether the methyl group moves right after the bromide has left or in the same moment is a finer question. The authors of 1946 held the first, and many books of today draw the second.

A new skeleton is strong evidence. An SN2 act touches only one carbon atom, and it cannot move anything on the one beside it. A last word on the products: not every cation ends as an alcohol or an ether. From 2-bromo-2-methylpropane in ethanol with 20 % water at 25 °C, 12.6 % become an alkene [@cooper1948], and Chapter 9 tells where this share goes.

::: check chk:sub-leaving-first
1. In a flask with 2-chloro-2-methylpropane in watery propanone you double the amount of hydroxide. What happens to the rate? What happens when you double the amount of the chloride?
2. @fig:sub-check-products shows a bromide with one hand and three alcohols. Which of them do you expect in water? Is there the same amount of each?
3. How many hills and how many valleys has the profile of an SN1 reaction, if you leave out the last step with the proton? Which hill sets the rate?
4. An alcohol from an SN1 reaction has 8 % of the full turn of the light, with the turned hand. Which share of the molecules was covered from behind?
5. The same substance is put into a mixture with less water. Does the share of question 4 go up or down? Say why with the picture of the two doors.
:::

::: figure fig:sub-check-products {fig=o1-08-check-sn1-products width=1}
A bromide, (S)-3-bromo-3-methylhexane, and three alcohols for the check questions.
:::
