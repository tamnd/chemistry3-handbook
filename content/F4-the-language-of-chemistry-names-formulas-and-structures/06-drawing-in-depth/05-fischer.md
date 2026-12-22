---
title: The Cross of Fischer
---

A candy shop sells glucose, a white powder that tastes less sweet than table sugar. In its open form the molecule is a chain of six carbon atoms, and four of them have four different neighbours each. Every one of these four carbons can have its $\ce{OH}$ group on either of two sides. That makes $2 \times 2 \times 2 \times 2 = 16$ different substances, and glucose is one of them.

To write down which one, you could draw a zigzag with four wedges. People do that, but try to compare two such drawings at a glance. In 1891 the German chemist Emil Fischer worked on the sugars and needed something faster [@fischer1891]. He laid a model with bonds of rubber on the paper, so that the carbon atoms made a straight line and the H and OH groups stood above the paper. Then he drew its shadow.

## The rule of the cross {#sec:dep-cross}

::: definition def:dep-fischer (Fischer projection) {lean="none: a rule for drawings"}
In a **Fischer projection** each crossing of two lines is a carbon atom.

- The two lines to the sides point toward you.
- The two lines up and down point away from you.
- The carbon chain runs from top to bottom, with carbon 1 at the top.
:::

@fig:dep-fischer-rule gives the rule for one carbon. There is no wedge in the cross, because its directions already say what a wedge would say. The price is that you may not turn the cross as you like. Up and sideways mean different things in it.

::: figure fig:dep-fischer-rule {fig=f4-06-fischer-convention width=1}
One cross and its meaning. Think of a person with open arms, who is about to hug you: the arms come toward you, and the head and the feet lean back.
:::

How do you come from a drawing with wedges to the cross? Turn the molecule in your mind, or better a model in your hand. @fig:dep-ala-cross does it for L-alanine. Carbon 1, the one of $\ce{COOH}$, goes up. The $\ce{CH3}$ group goes down. Both lean away from you, and then the other two must come toward you. Now you can read which one is at the left.

::: figure fig:dep-ala-cross {fig=f4-06-alanine-as-cross width=1}
L-alanine on the way to the cross. Between the first drawing and the second the molecule was turned as a whole, which is free.
:::

## A chain with many crosses {#sec:dep-ladder}

For a longer chain every carbon must obey the rule at the same time. Look at @fig:dep-hoop. The chain is held so that every bond of it is eclipsed, and it bends away from you at both ends, like the hoop of a barrel that you see from outside. The groups at the sides all stick out toward you.

::: figure fig:dep-hoop {fig=f4-06-fischer-from-model width=1}
Erythrose, a sugar with four carbons, held for the cross. The two inner carbons are the two rungs. Carbon atoms are black, oxygen is red.
:::

No sugar molecule keeps this shape. It is the worst of all positions for the bonds, and in water the chain turns and folds. The Fischer projection tells you at each carbon which hand it has, and it tells you nothing about the shape of the chain.

For glucose the ladder has four rungs. From above, the $\ce{OH}$ groups stand right, left, right, right, as you see in @fig:dep-ladder. Say it aloud a few times. If you know these four words, you can always write down glucose.

::: figure fig:dep-ladder {fig=f4-06-glucose-as-ladder width=1}
D-Glucose in its open form, as a skeleton with wedges and as a ladder. The numbers count the carbons from the top.
:::

Now compare the sugars in @fig:dep-four-sugars. Mannose differs from glucose at one rung, and galactose at another. All of them are $\ce{C6H12O6}$ with the same bonds, and they are different substances in different bottles. Galactose is one half of milk sugar. The fourth sugar, L-glucose, is the mirror image of D-glucose, so it differs at every rung.

::: figure fig:dep-four-sugars {fig=f4-06-four-sugars width=1}
Four of the sixteen. The rungs that differ from D-glucose are marked.
:::

The letters D and L in these names look at one rung only, the lowest. If its $\ce{OH}$ is at the right, the sugar is a D-sugar. If it is at the left, an L-sugar. You can check that D-mannose and D-galactose keep the lowest rung of D-glucose.

## Which moves are allowed? {#sec:dep-moves}

On paper it is easy to turn a drawing, and this drawing has a trap. Take the cross of L-alanine and turn the page by 90°, as in @fig:dep-quarter. The group that was at the top now lies at the side. It pointed away from you, and in its new place the rule says that it points toward you. The same happens to all four groups. What does the new cross mean?

::: figure fig:dep-quarter {fig=f4-06-quarter-turn-changes-hand width=1}
Half a turn of the paper gives the same molecule. A quarter of a turn gives a cross that stands for the other hand.
:::

::: example ex:dep-quarter-turn (A quarter turn and a half turn)
We count exchanges, as in @sec:dep-exchange. The places are top, right, bottom, left.

*The start.* L-Alanine has $\ce{COOH}$, $\ce{H}$, $\ce{CH3}$, $\ce{NH2}$ in these places.

*After a quarter turn with the clock* the order is $\ce{NH2}$, $\ce{COOH}$, $\ce{H}$, $\ce{CH3}$. We go back to the start by exchanges:

1. Exchange $\ce{NH2}$ and $\ce{COOH}$. The order is $\ce{COOH}$, $\ce{NH2}$, $\ce{H}$, $\ce{CH3}$.
2. Exchange $\ce{NH2}$ and $\ce{H}$. The order is $\ce{COOH}$, $\ce{H}$, $\ce{NH2}$, $\ce{CH3}$.
3. Exchange $\ce{NH2}$ and $\ce{CH3}$. This is the start.

Three exchanges, an odd number. So the turned cross stands for the mirror image, D-alanine.

*After a half turn* the order is $\ce{CH3}$, $\ce{NH2}$, $\ce{COOH}$, $\ce{H}$. Exchange top and bottom, then right and left. Two exchanges, an even number, and the molecule is the same.
:::

One more move is free, and it is the most useful. Hold one group in its place and let the other three go round, as in @fig:dep-three-round. Three groups that go round are two exchanges. In space this is a turn of the whole molecule about the bond to the group that you hold.

::: figure fig:dep-three-round {fig=f4-06-three-go-round width=1}
All three crosses are L-alanine. With this move you can bring any group to any place.
:::

What about lifting the cross off the paper and turning it over? Then left and right change places. That is one exchange at every rung, and you get the mirror image. So keep the paper on the table.

The cross is good for chains with several centres, for sugars above all. For other molecules it has little use today, and for a carbon with a ring it is awkward. A computer that reads a picture may take the cross for four plain lines, so the recommendations for drawing structures advise against it where a program has to read the hand [@brecher2006].

::: check chk:fischer
1. In a cross $\ce{COOH}$ is at the top, $\ce{H}$ at the left, $\ce{NH2}$ at the right and $\ce{CH3}$ at the bottom. Is this L-alanine or D-alanine?
2. Write the four words for D-mannose, from rung 2 to rung 5.
3. A friend turns the ladder of glucose by a half turn, so that $\ce{CHO}$ is at the bottom. Is it still glucose? What would you write at the top by the usual custom?
4. How many exchanges lead from D-glucose to L-glucose, if you change one rung at a time?
:::
