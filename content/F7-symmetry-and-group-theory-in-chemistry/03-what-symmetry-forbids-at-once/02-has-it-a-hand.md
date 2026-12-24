---
title: Has it a hand?
---

Your left hand and your right hand have the same fingers with the same lengths. Still no turn makes a left glove fit on the right hand. A sock is different. It has no left and no right.

## The mirror picture {#sec:fbd-mirror-picture}

Think of a glove for the left hand in front of a mirror. The picture in the mirror is a glove for the right hand. Do the same with a sock, and the picture is a sock that you could put on either foot. So the mirror gives us a test.

A thing is *chiral* if no turn and no shift makes it cover its mirror picture. If one does, the thing is *achiral*. Volume O1 has the full story of these words (@def:mir-chirality). The word comes from the Greek word for hand, and in this chapter we say "it has a hand" as well. A chiral molecule and its mirror picture are two different molecules, a pair of *enantiomers*. O1 tells how they turn light and what they do in a body, and Chapter 11 of F4 how each of them gets its letter.

Note what you may do and what you may not do. You may turn the picture and shift it. You may not reflect it once more, because that would be cheating. A glove in a box can be turned in all ways, and it stays a left glove.

::: figure fig:fbd-glove {fig=f7-03-glove-and-sock width=1}
A glove and a sock with their mirror pictures. The sock can be turned until it covers its picture. The glove cannot, however long you turn it.
:::

::: figure fig:fbd-tries {fig=f7-03-mirror-picture-tries-to-fit width=1 interactive=mirror-picture-tries-to-fit}
$\ce{CHBrClF}$ and its mirror picture. When carbon, hydrogen and bromine lie on their partners, fluorine and chlorine lie on the wrong places. Another turn sets these two right and puts two others wrong.
:::

Does it matter where the mirror stands? It does not. Take the picture in one mirror and the picture in another one. The way from one picture to the other is two mirrors one after the other, and two mirrors make a turn, or a shift if they are parallel (@prop:kal-two-mirrors). So all mirror pictures of a molecule are one and the same thing in different positions. Choose the mirror that you like best.

## What the list says {#sec:fbd-improper}

To compare a molecule with its picture you would have to try all turns. There are endlessly many. The list of moves saves you this work.

::: derivation der:fbd-hand (One improper move is enough) {lean="none: an argument with turns and mirrors in words; the algebra behind it comes in Chapter 4"}
*Suppose that the list holds an improper move.* It is a turn, and then a mirror. After both steps the molecule covers itself. Now undo the last step: take the mirror once more. What do you see? The molecule itself has become its mirror picture. And the first step, without the mirror, gives the turned molecule. So the turned molecule and the mirror picture are the same thing. The turn that is hidden in the improper move carries the molecule onto its picture. The molecule is achiral.

*Suppose that the molecule is achiral.* Then a turn carries it onto its mirror picture. Now take the mirror as well. The picture becomes the molecule again. So the turn and the mirror together leave the molecule unchanged, and this pair is a move in the list. It is no turn, because it makes a right glove out of a left one. The list knows five kinds of moves (@sec:kal-five), and three of them do this: the mirror, the inversion and $S_n$. All three are improper.

*Result.* A molecule is chiral exactly when its list holds no improper move of any order.
:::

::: figure fig:fbd-own-picture {fig=f7-03-improper-means-own-picture width=1}
The argument in three steps, for a paper with four flaps. Turn it, and take the mirror: it covers itself. Leave out the mirror on both sides: the turned paper covers the mirror picture.
:::

"Improper move of any order" sounds like a new kind of thing, but you know two of them well. From @prop:kal-s-one-two: $S_1$ is a mirror, and $S_2$ is the inversion. So one sentence covers three tests.

- A mirror in the list: the molecule is its own picture.
- A centre in the list: the same.
- An $S_4$ in the list: the same, also when there is no mirror and no centre. The next section has such a thing. An $S_6$ always brings a centre with it, because $S_6$ done three times is $i$.

Only the boxes with nothing but turns are left for the chiral molecules: $\mathrm{C}_n$, $\mathrm{D}_n$, and the three rare boxes $\mathrm{T}$, $\mathrm{O}$ and $\mathrm{I}$. $\mathrm{C_1}$ is one of them, with $n = 1$. Most large molecules lie there, and so most large molecules have a hand.

The word "no symmetry" is often used for this, and it is wrong. A molecule in $\mathrm{D_3}$ has six moves and a hand. A propeller with three blades has many moves, and it still pushes the boat forward or backward by its hand.

## A pair without a special atom {#sec:fbd-allene-pair}

You may know another test: look for a carbon atom with four different groups (@sec:mir-four). $\ce{CHBrClF}$ has one, and it is chiral. The test is quick, and it often gives the right answer. But it looks at one atom, and a hand belongs to the *whole* molecule.

::: example ex:fbd-allene-pair (Two methyl groups on allene)
*Given.* Allene, $\ce{H2C=C=CH2}$, has the box $\mathrm{D_{2d}}$ (@ex:knd-allene). In penta-2,3-diene, $\ce{CH3-CH=C=CH-CH3}$, each end has a $\ce{CH3}$ group in place of one hydrogen atom.

*Find.* Which of the two has a hand?

*Allene.* Its list has two mirrors and two improper turns $S_4$. One of them would be enough. Allene has no hand.

*Penta-2,3-diene.* Go through the elements of allene and ask which one survives. A mirror contains one end and halves the other one. The halved end now has H on one side and $\ce{CH3}$ on the other, so this mirror is lost, and the other mirror goes in the same way. $S_4$ carries one end to the other, turned by 90°. The half turn along the line of the carbon atoms exchanges H and $\ce{CH3}$. It is lost, and $S_4$ with it, because $S_4$ twice is this half turn. Of the two half turns across, one still exchanges the two $\ce{CH3}$ groups.

*Result.* The list is $E$ and one half turn. The box is $\mathrm{C_2}$, and it has turns only. Penta-2,3-diene has a hand.

*Check.* Look at its carbon atoms. None of them has four different groups. The quick test says "no hand", and it is wrong.
:::

::: figure fig:fbd-diene-pair {fig=f7-03-penta-2-3-diene-pair width=1 interactive=penta-2-3-diene-pair}
Penta-2,3-diene and its mirror picture. Seen along the line of the three carbon atoms, one form goes from $\ce{CH3}$ at the front to $\ce{CH3}$ at the back by a quarter to the right. The other one goes to the left.
:::

In a study with 28 future teachers of chemistry many looked for the atom and not for the picture [@durmaz2018]. Four of the questions were about chirality. Of the 28 answers, 20 were right in the first question, 7 in the second, 5 in the third and 2 in the fourth. The author writes that the students called a molecule chiral when they saw an atom with four different groups. So keep the quick test as a hint, and let the list decide.

## A hand that changes {#sec:fbd-wobble}

The box belongs to a shape. If the shape moves, the hand can move with it.

At rest hydrogen peroxide has the box $\mathrm{C_2}$. The twist between its two O-H bonds is about 114° [@herberth2021]. That is a chiral shape, and there is a left and a right one. To go from one to the other, the O-H bonds turn about the O-O bond through the flat shape with the hydrogen atoms on opposite sides. This flat shape lies only about $\qty{390}{cm^{-1}}$ higher in energy, which is less than 5 kJ/mol [@mohtashim2026]. The same study calculates that a molecule passes from one hand to the other in about 1.5 millionths of a millionth of a second, by the tunnel effect. No bottle holds only the left form.

::: figure fig:fbd-wobble {fig=f7-03-peroxide-that-wobbles width=1 interactive=peroxide-that-wobbles}
Hydrogen peroxide along its O-O bond, with twists from 114° through 180° to 246°. At both ends it has a hand, and the two shapes are mirror pictures. At 180° it has a mirror, and no hand.
:::

So a chemist asks two questions. *Has this shape a hand?* The list answers. *Does the shape live long enough that one can put it into a bottle?* That is a question about energy, and Chapter 6 of P3 has the tool for it. For $\ce{CHBrClF}$ or for penta-2,3-diene a bond would have to break, or a double bond would have to turn. These hands last.

::: figure fig:fbd-ten-hands {fig=f7-03-check-ten-hands width=1}
For the check: ten molecules at rest.
:::

::: check chk:ten-hands
1. Which of the ten molecules in @fig:fbd-ten-hands have a hand? For each of the others name an improper move.
2. One of those with a hand has no atom with four different groups. Which one? Does another one of the ten show the same?
3. Someone finds a half turn in a molecule and says: "It has symmetry, so it has no hand." What is wrong?
4. A screw, a shoe, a cup with a handle, a spiral stair. Which of them have a hand?
:::
