---
title: Which model for which question?
---

You now have four pictures of one molecule. Chapter 10 has the dots. Chapter 11 has the groups that push each other. This chapter added the hybrids and the molecular orbitals. A beginner asks which of them is true. The question sounds good, but it does not lead anywhere: none of the four is the molecule. Ask a smaller question first, and then ask which picture answers it.

Here is a molecule on which we can test this.

## Ozone sees all four

Ozone, $\ce{O3}$, came up twice before, and each time something was left open. Its measured numbers are these: both bonds are equally long, 127.8 pm, the angle is 116.8° [@nistgeometry2022], and the dipole moment is 0.53 D [@nelson1967].

*Dots.* You can draw 18 outer electrons with a single bond on one side and a double bond on the other. The mirror image is just as good. One drawing does not fit equal bonds, so Chapter 10 uses both together. The dots tell you who is bound to whom, and that there is about one and a half bond on each side. And 127.8 pm lies between the 120.8 pm of $\ce{O2}$ and the 145.2 pm of the single bond in $\ce{H2O2}$.

*Groups.* The middle atom has three groups, and one of them is a lone pair. So expect an angle a little below 120°. That takes ten seconds, and it is right.

*Hybrids.* Three sp² mixes on the middle atom make two $\sigma$ bonds and hold the lone pair. One p wave is left on each of the three atoms, across the plane.

*Molecular orbitals.* And what do three p waves in a row do? They do not choose a partner. Three waves go in, so three orbitals come out, as in @fig:mag-ozone-three-waves. The lowest one is spread over all three atoms. The highest one has a node between each two neighbours. The one in the middle has nothing on the central atom: a node goes through it, and the two ends stand too far apart to feel each other. So it neither binds nor loosens. It is a **nonbonding orbital**.

::: figure fig:mag-ozone-three-waves {fig=p1-12-ozone-three-waves width=1}
Three p waves of ozone, and the three orbitals that they make. Four electrons fill the lower two. The size of a lobe shows the height of the wave at that atom.
:::

Four electrons are left for these three orbitals. Two go into the lowest, and it binds both sides, half a bond each. With the $\sigma$ bond this makes 1½ on each side, and no second drawing is needed. The other two electrons sit in the nonbonding orbital, and this one is found *only at the ends*. So the ends have more electrons than their share, and the middle atom has less. That is why a molecule of three equal atoms can be polar.

The groups gave the angle and said nothing about the charge. The orbitals gave the charge. To get the angle from them you need a computer.

## Two unequal partners

All diagrams so far had equal atoms on the left and on the right. In most molecules they are not equal. @fig:mag-carbon-monoxide-diagram shows carbon monoxide, CO.

::: figure fig:mag-carbon-monoxide-diagram {fig=p1-12-carbon-monoxide-diagram width=0.95}
The levels of carbon monoxide that come from 2p. The oxygen level lies deeper, so the $\pi$ orbitals lean toward the oxygen and the $\pi^*$ orbitals toward the carbon. The distances between the levels are not to scale.
:::

Oxygen holds its electrons harder. To free one takes 13.6 eV, and for carbon 11.3 eV [@linstrom2026]. So the levels of oxygen start lower. When two unequal levels act on each other, they still part. But the sums are no longer half and half. The lower orbital has more of the lower atom in it, and the higher one more of the higher atom. This is the shared pair that is pulled to one side, which you know from Chapter 9. Move the two levels far apart, and the pair sits on one atom. Then you have ions. Share and give are the two ends of one scale, and @exr:mag-unequal-levels computes it.

Now count. CO has ten outer electrons, exactly as $\ce{N2}$. They fill the same levels, and the bond order is 3. So the two should be alike, and they are: the bonds are 112.8 pm and 109.8 pm long, and breaking them costs 1076 and 945 kJ/mol. The bond of CO is the stronger one. Many people do not expect that, because CO is a poison that reacts in the blood and nitrogen is not. But that has little to do with breaking the bond. The molecule stays whole when it binds to the iron in the blood.

::: pitfall pit:mag-pi-star-place (Lower atom, lower orbital, and then the reverse)
In a bond between unequal atoms, the filled bonding orbital leans to the atom that pulls harder. The *antibonding* one leans to the other atom. So the empty place of CO, where a partner can put electrons, is mostly at the carbon. If you remember only "oxygen gets the electrons", you will look at the wrong end.
:::

## A table to choose from

@fig:mag-model-chooser puts six questions against the four pictures. A full dot means that the picture answers the question with a pencil. Half a dot means that it helps.

::: figure fig:mag-model-chooser {fig=p1-12-model-chooser width=1}
Which picture answers which question? A full dot answers it with a pencil, half a dot helps, and an empty ring says nothing or misleads.
:::

Read the columns. No column is full. The molecular orbitals have the most full dots, and they are the only ones that explain why oxygen stays at the magnet. The dots have half a dot in this row. If the number of electrons is odd, one of them is single, and the dots show it. If the number is even, as in $\ce{O2}$, the dots can mislead you. Should we then throw away the rest? Take the sugar glucose, with 24 atoms and 72 outer electrons. Nobody draws its 36 filled orbitals with a pencil. But with dots and groups you have its shape in a few minutes. A person who makes a medicine works with lines and corners all day, and calls the computer for the few questions where the lines are silent.

Teachers disagree about this. In 2011 Alexander Grushow asked in a journal for teachers if it was time to retire the hybrid orbital [@grushow2011]. One reason is the spectrum of methane that you have seen. Several short articles answered him, and one of them was by Donald Truhlar [@truhlar2012]. He held that the bonds of methane are well described by hybrids, and that the spectrum does not say otherwise. In 2019 he and four others put their answer into one sentence, which you read in the last section. We could read only the summaries of the first two texts. This chapter keeps the hybrids and says what they cannot do. You may decide for yourself, and @exr:mag-teach-first asks you to.

## Back to the magnet

So which one was wrong, the magnet or the drawing? Neither. The dots of $\ce{O2}$ show two shared pairs, and the bond order is 2. That is true. The drawing was made to count bonds, and we asked it about single electrons. It has no place for the answer: two electrons that are single while the count of the bonds still gives two.

And the question from the start of the chapter? Two helium atoms bring four electrons, two for the way down and two for the way up, and nothing is gained. You can now give this reason without the words "noble gas".

::: check chk:which-model-for-which-question
1. You want to know if a molecule of $\ce{SO2}$ is bent. Which picture do you take first?
2. Somebody asks if a magnet pulls on the molecules of nitrogen monoxide gas, NO. Can the dots answer this one?
3. In ozone, take one electron out of the nonbonding orbital. What happens to the count of the bonds?
4. Hydrogen fluoride: hydrogen holds its electron with 13.6 eV, and fluorine with 17.4 eV. To which atom does the filled bonding orbital lean, and to which one the empty antibonding orbital?
5. "Molecular orbitals are the truth, and dots are for children." Give one question for which you would still take the dots.
:::
