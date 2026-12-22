---
title: Two That Do Not Match
---

Imagine two bottles of carvone in a laboratory. One carvone was made from spearmint and the other from caraway, and the labels have come off. A chemist who weighs them and measures where they boil finds no difference. @fig:han-three-views shows why. The two molecules have the same atoms, the same bonds and the same lengths and angles. What one has at the left, the other has at the right.

::: figure fig:han-three-views {fig=f4-11-three-views-carvone width=1}
The two carvones in three views. The dashed line between the models is a mirror seen from its edge.
:::

Is that a real difference, or can you turn one model until it looks like the other? Try it with your eyes in @fig:han-pair. The two models stand face to face with a mirror between them. Take the right one and turn it round, so that its oxygen atom points to the right like that of the left one. Now what was in front is behind. One thing or another is always wrong.

::: figure fig:han-pair {fig=f4-11-carvone-pair width=0.85 interactive=carvone-pair}
(*R*)-Carvone and its mirror image, (*S*)-carvone. The oxygen atom is red and the hydrogen atoms are white.
:::

A smaller model shows it better. @fig:han-overlay takes the clay model of Chapter 6 with its four colours. When you lay the mirror image over it, you can make the grey balls and two others fit. Black lies on black and white on white. Then blue lies on red, and red on blue. Choose another two that fit, and the last two are wrong again.

::: figure fig:han-overlay {fig=f4-11-does-it-match width=1}
A model and its mirror image. In the last picture the balls of the mirror image are the small ones.
:::

A thing like this is called *chiral*: it does not match its mirror image. You met the word in Chapter 6. Volume O1, Chapter 6, tells where the hands of molecules come from and what a reaction does to them. In this chapter we want to give each hand its name.

You know many chiral things. A glove is one, and so is a screw, as @fig:han-daily shows. Look at the thread of the first screw: on the side that you see, it rises to the right. In the mirror it rises to the left, and no turn of the screw changes that. A nail has no thread and no hand. The mirror image of a cup has its handle on the other side. Turn it round, and it is the same cup.

::: figure fig:han-daily {fig=f4-11-hands-in-daily-life width=1}
Six things and their mirror images. Those above do not match. Those below do, if you may turn them.
:::

## Where the hand comes from {#sec:han-where}

Which atom of carvone makes it chiral? The clay model gives the clue. It works because its four balls have four colours. Paint the blue ball red. Now the model has two red balls, and the mirror image matches, since red may lie on red.

::: definition def:han-centre (Centre) {lean="none: a definition for the reading of drawings"}
A carbon atom with four single bonds to four *different* groups is a *centre*. A group is everything that hangs on one of the bonds, and not only the first atom.
:::

Books have longer names for it: *stereocentre*, *chiral centre* or *asymmetric carbon atom*. All four neighbours count, and one of them may be a hydrogen that the drawing leaves out.

To find the centres, go from atom to atom and try to rule each one out.

1. An atom with a double or triple bond has no more than three neighbours. It is not a centre.
2. A $\ce{CH3}$ or a $\ce{CH2}$ has two or three equal hydrogen atoms. It is not a centre. In a skeleton this rules out each free end and each corner with two lines.
3. What is left is a carbon with four single bonds and one hydrogen or none. Walk along each bond, and compare the groups to their ends.

The third step needs care. In the first two drawings of @fig:han-find the centre is in a ring, and two of its four groups are the two ways round the ring. Take limonene, which smells of oranges. One way you meet a corner with two hydrogen atoms and then the double bond. The other way you meet such a corner, then a second one, and only then the double bond. The two ways are different, so the ring counts as two different groups.

::: figure fig:han-find {fig=f4-11-find-the-centre width=1}
Four molecules with their centres marked. Menthol has three.
:::

::: example ex:han-find-menthol (The three centres of menthol)
Menthol has ten carbon atoms, and no double bond, so step 1 rules out nothing.

*Step 2.* The three free ends are $\ce{CH3}$. The three corners of the ring with two lines are $\ce{CH2}$. Four atoms are left: the corner with $\ce{OH}$, the two other corners with a branch, and the middle of the branch with two free ends.

*Step 3.* The middle of that branch carries two $\ce{CH3}$ groups. They are equal, so it is no centre. The corner with $\ce{OH}$ has $\ce{OH}$, $\ce{H}$ and the two ways round the ring. One way begins with the corner of the large branch, the other with a $\ce{CH2}$: four different groups. At the corner of the large branch one way begins with the $\ce{OH}$ corner and the other with a $\ce{CH2}$. At the corner with the single $\ce{CH3}$ both ways begin with a $\ce{CH2}$. After it, one way comes to the $\ce{OH}$ corner and the other to a second $\ce{CH2}$.

Menthol has three centres.
:::

Many molecules have none. @fig:han-none shows three from the kitchen and the medicine box. Ethanol has a $\ce{CH3}$ and a $\ce{CH2}$ and nothing more. The middle carbon of glycerol carries $\ce{H}$, $\ce{OH}$ and two equal arms. So does the middle carbon of citric acid, with $\ce{OH}$, $\ce{COOH}$ and two arms $\ce{CH2COOH}$. The arms are drawn in different directions, but a drawing has to put them somewhere.

::: figure fig:han-none {fig=f4-11-no-centre width=1}
Ethanol, glycerol and citric acid have no centre. The two equal arms are on a coloured band.
:::

A molecule with one centre is always chiral. With two or more centres it need not be, as you will see in Section 11.5. There are also chiral molecules without any centre, in which a chain or a ring is wound like a screw. They are less common, and this volume leaves them aside.

::: pitfall
"The carbon has two carbon neighbours, so two groups are equal." This is the most common slip. The first atoms are equal, and the groups may still differ further out. In lactic acid two neighbours of the centre are carbon atoms. One belongs to $\ce{CH3}$ and the other to $\ce{COOH}$.
:::

::: check chk:han-centres
1. Which of these have a hand: a shoe, a fork, a pair of scissors for cutting paper, a plain ball?
2. How many centres has butan-2-ol, $\ce{CH3CH(OH)CH2CH3}$?
3. Move the $\ce{OH}$ group of menthol to the corner with the single $\ce{CH3}$. Is this corner still a centre? Compare the two ways round the ring.
4. Glycerol has no centre. You replace one of its two outer $\ce{OH}$ groups with $\ce{Cl}$. What happens at the middle carbon?
:::
