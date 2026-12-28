---
title: Good coordinates
---

You tell a friend how to fold a paper plane. You say "fold the left wing down along this line". You do not say "move the tip 3 cm to the left, 2 cm down and 1 cm to the front, and now the next point". Both describe the same fold. This section is about the same choice for molecules, and it decides how many steps a walk needs.

## Stiff and soft {#sec:min-stiff-soft}

In @ex:min-step-too-long the trouble was a valley ten times as steep across as along. How is it in a molecule? Take ethanol at its best shape and move only the hydrogen atom of the $\ce{O-H}$ group, always by the same way. You can pull it away from the oxygen atom, or bend it to the side, or turn it round the $\ce{C-O}$ bond.

::: figure fig:min-stiff-soft {fig=q2-04-stiff-and-soft width=1}
The energy of ethanol when one hydrogen atom moves by up to 20 pm in three ways: a stretch, a bend and a twist. HF/STO-3G, computed here.
:::

Look at a way of 12 pm. The stretch costs 35 kJ/mol outward and 55 kJ/mol inward. The bend costs about 6 kJ/mol. The twist costs 0.3 kJ/mol, and you can hardly see it in @fig:min-stiff-soft. For small ways the stretch is 7 times as stiff as the bend, and the bend is 19 times as stiff as the twist. Between stretch and twist the factor is more than 130.

So a molecule is a narrow valley with extreme walls. The stretch sets the largest step, and the twist needs many steps of this size. A walker with one factor for all directions is lost here. But if she knows which direction is a stretch and which is a twist, she can take a short step in one and a long one in the other.

## Names for a shape {#sec:min-names}

In $x$, $y$ and $z$ she cannot know it. A twist of a methyl group moves three atoms on arcs. Written in $x$, $y$ and $z$ it is a list of nine changes, and if the twist is large, the atoms must go round a corner that no straight step can follow.

::: figure fig:min-twist-plain {fig=q2-04-twist-in-plain-coordinates width=1}
One twist of the methyl group of ethanol by 60°. The straight arrows are the change in $x$, $y$ and $z$. A walk along them would press the $\ce{C-H}$ bonds together on the way.
:::

A chemist describes ethanol in another way: this bond is so long, this angle is so wide, this twist is so large. These are the names that you used when you built your first model, and a program can use them too.

::: definition def:min-internal (Internal coordinates) {lean="none: a definition, with nothing to prove"}
*Internal coordinates* describe a shape by the lengths of bonds, the angles between two bonds, and the twists round a bond. They do not change when the whole molecule moves or turns.
:::

How does the program find them? The program geomeTRIC does it in three steps [@geometricdocs2026]. Two atoms count as bonded if they are closer than 1.2 times the sum of their radii. Two bonds at one atom make an angle. Three bonds in a row make a twist. For ethanol that gives 8 lengths, 13 angles and 12 twists, 33 names in all (@fig:min-names).

::: example ex:min-count-names (Count the names of ethanol)
*Ethanol has nine atoms: $\ce{CH3}$, $\ce{CH2}$ and $\ce{OH}$ in a chain. How many lengths, angles and twists does it have, and how many numbers fix its shape?*

*Lengths.* Nine atoms in a tree without a ring have eight bonds: five $\ce{C-H}$, one $\ce{C-C}$, one $\ce{C-O}$ and one $\ce{O-H}$.

*Angles.* An atom with $n$ neighbours has $n(n-1)/2$ pairs of bonds. Each carbon atom has four neighbours and gives 6, and the oxygen atom has two and gives 1. That makes 13.

*Twists.* Look along each bond in the middle of the chain. The $\ce{C-C}$ bond has three neighbours on one end and three on the other, so $3 \times 3 = 9$ twists. The $\ce{C-O}$ bond has $3 \times 1 = 3$. That makes 12.

*Needed.* Only $3 \times 9 - 6 = 21$ numbers fix a shape.

*Compare.* The list has 33 names for 21 free directions. Twelve of them say something that the others have said already.
:::

::: figure fig:min-names {fig=q2-04-names-for-a-shape width=1}
Ethanol and its names: 8 lengths, 13 angles and 12 twists.
:::

Is it bad to have too many names? A person who wants to name each place in a town once would say so. The program says no. It keeps them all, because each name follows a direction that is either stiff or soft. Before each step it works out which changes fit together and belong to a real shape. The word for this is *redundant*. In a ring you cannot avoid it at all.

::: figure fig:min-ring-names {fig=q2-04-ring-has-too-many-names width=1}
Cyclohexane, a liquid that burns easily [@wikipediacyclohexane2026], here only as a drawing of six carbon atoms in a ring. The six lengths, six angles and six twists of the ring are 18 names, and $3 \times 6 - 6 = 12$ of them are free. Turn one bond, and the others must follow.
:::

## The same walk in two languages {#sec:min-two-languages}

Internal names have a second advantage. The first guess of the curvatures is good at once. A bond gets a large number, an angle a smaller one and a twist a small one. The guess is rough, but it already knows what is stiff. The walk does not have to learn it.

We let ethanol and butane walk from the same rough start three times, with Hartree-Fock and the small set STO-3G. One walk used the internal names. One used $x$, $y$ and $z$ and the same careful program. And one used $x$, $y$ and $z$ and a plain learning rule that began with equal stiffness for all, as our walker in @sec:min-learned did.

How many calculations does each walk need until the energy is less than 1 kJ/mol above the end, and how many until its rule says stop?

| Walk | Ethanol, 1 kJ/mol | Ethanol, stop | Butane, 1 kJ/mol | Butane, stop |
| --- | ---: | ---: | ---: | ---: |
| internal names | 4 | 12 | 8 | 13 |
| $x$, $y$, $z$, careful program | 7 | 37 | 31 | 54 |
| $x$, $y$, $z$, equal first guess | 10 | 24 | 32 | 38 |

::: figure fig:min-two-languages {fig=q2-04-same-walk-two-languages width=1}
Ethanol and butane walk to the nearest valley from the same start, each in three ways. The height above the lowest end is drawn with powers of ten. HF/STO-3G, computed here.
:::

Butane has five atoms more than ethanol. With internal names that costs one more calculation until the stop. In $x$, $y$ and $z$ it costs about four times as many until the last 1 kJ/mol. The reason is in the start. Our rough butane is twisted out of shape, and its long chain must turn round soft bonds.

The two walks in $x$, $y$ and $z$ are nearly alike, although one program is much more careful than the other. (The third walk stops earlier because its stopping rule is looser. It ends 0.08 kJ/mol too high for ethanol and 0.18 kJ/mol for butane.) So the cleverness of the rule did little here. The language did nearly everything, together with the better first guess that comes with it.

For you this has a practical side. If a walk takes 150 steps and does not end, look at the coordinates before you blame the method. Two molecules that only lean on each other have no bond between them, and then the names say nothing about how one lies on the other. The program that we use adds six more numbers for each molecule in such a case, three shifts and three turns [@geometricdocs2026].

::: check chk:min-names
1. How many lengths, angles and twists has propane, $\ce{C3H8}$? How many free numbers fix its shape?
2. Why does a guess of the curvatures in $x$, $y$ and $z$ know less than one in lengths and twists?
3. Fill in the table of @fig:min-check-count.
4. A walk in internal coordinates and one in $x$, $y$ and $z$ end at the same energy. Which of the two structures is better?
:::

::: figure fig:min-check-count {fig=q2-04-check-count-the-numbers width=1}
Atoms, coordinates and free numbers. Four boxes are empty.
:::
