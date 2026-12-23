---
title: Count first
---

Ask somebody to draw carbon dioxide with dots, and you will often see the same thing. The person writes O, C, O, puts dots wherever there is room, and stops when it looks right. That is how you decorate a cake. A molecule has a budget. The atoms bring a fixed number of outer electrons, and this number is settled before your pencil touches the paper.

Think of the electrons as coins. In water, oxygen brings six outer electrons and each hydrogen atom brings one. That makes eight coins on the table, as in @fig:lew-coins-as-electrons. You may push them around. You may not add a ninth, and none may fall on the floor.

::: figure fig:lew-coins-as-electrons {fig=p1-10-coins-as-electrons width=1}
Water, played with coins. No coin is new and none is lost. The two pairs in the overlaps count for both atoms, so the counts are 8, 2 and 2, although only eight coins are there. The colours tell where a coin came from. Real electrons have no such colours: nobody can say which electron came from which atom.
:::

Two kinds of pairs lie on the table now. A [shared pair]{.idx} lies between two atoms and holds them together, as you saw in Chapter 9. A [lone pair]{.idx} belongs to one atom only. Water has two of each. The drawing with letters, where each shared pair is a line and each lone electron is a dot, is the **Lewis structure** of water. @fig:lew-three-views-carbon-dioxide shows one for the gas in fizzy water.

::: figure fig:lew-three-views-carbon-dioxide {fig=p1-10-three-views-carbon-dioxide width=1}
Carbon dioxide in three views. The drawing on the right is the shortest of them, and it leaves out the most: no sizes, no motion and no cloud of electrons.
:::

## Why eight? {#sec:lew-why-eight}

Look at the counts again. Oxygen counts eight and each hydrogen counts two. For the atoms of the second row, eight comes back in nearly every molecule.

The reason lies in Chapter 7. The second shell has one 2s orbital and three 2p orbitals. That is four orbitals, and each has room for two electrons. So the shell has eight places, and a ninth electron would have to go one shell higher, where it is held weakly. Hydrogen has only the 1s orbital, with two places. On the other side, each shared pair lowers the energy, so atoms go on sharing as long as there are places. Nothing in this needs a wish. An atom does not count, and @mis:bon-want-eight has two measured numbers against the idea that it does.

For carbon, nitrogen, oxygen and fluorine this gives a rule with few exceptions, the **octet rule**: count the lone electrons and both electrons of each shared pair, and each of these atoms has eight. For the heavier atoms of the main groups it is a good first guess. For the metals in the middle of the table it is of no use. The last section of this chapter collects the failures.

::: model mod:lew-lewis (Dots and lines)
The outer electrons of a molecule are drawn as pairs. A pair is shared between two atoms, or it is a lone pair of one atom. The number of electrons is fixed by the atoms and by the charge. In most molecules of the main groups H counts two electrons and each other atom counts eight.

The drawing says which atoms are bonded and with how many pairs. It does not say where the atoms lie in space, how long a bond is in picometres, or where an electron is.
:::

## How many bonds? {#sec:lew-how-many-bonds}

You can find the number of shared pairs before you draw. All you need is that a shared pair is counted twice, once by each atom.

::: derivation der:lew-bond-count (The number of shared pairs)
Let $A$ be the number of outer electrons that are there. Let $b$ be the number of shared pairs, and $L$ the number of electrons in lone pairs. Each electron is in one of the two groups, so
$$ A = L + 2b. $$

Now let each atom count, and add up the counts. A lone electron is counted once. An electron in a shared pair is counted by two atoms, so a shared pair gives four. If each atom has its full count, the sum is the number of places $W$, which is 2 for each H and 8 for each other atom:
$$ W = L + 4b. $$

Subtract the first line from the second. The lone electrons fall out:
$$ b = \frac{W - A}{2}. $$ {#eq:lew-bond-count}
:::

::: lean der:lew-bond-count
**A computer checked this.** Lean is a program that checks a proof, step by step. It took any drawing with any number of atoms, in which each shared pair lies between two different atoms and each atom has its full count. Then @eq:lew-bond-count holds. For a molecule that breaks the octet rule Lean promises nothing, and the last section of this chapter has such molecules.
:::

In words: the atoms are short of electrons, and each shared pair makes up for two of them. @fig:lew-wanted-available does the count for three molecules. In nitrogen, $\ce{N2}$, there are 16 places and 10 electrons. Six are missing, so there are three shared pairs. That is the triple bond that costs 945 kJ/mol, by far the strongest of the eleven bonds in @fig:bon-length-and-depth. You have found the number of its pairs by counting.

::: figure fig:lew-wanted-available {fig=p1-10-wanted-available width=1}
Places against electrons. The upper bar of each pair has one square for each place, the lower one a square for each electron that is there. Half of the difference is the number of shared pairs.
:::

## Five steps {#sec:lew-five-steps}

The formula tells you how many atoms there are. It does not tell you which atom holds which. For small molecules this helps: H is always at the edge, because it has room for one pair only, and the atom of which there is only one often sits in the middle. When the formula leaves two orders open, you need more knowledge, from an experiment or from a name.

Here are the steps, with formaldehyde, $\ce{H2CO}$, in @fig:lew-five-steps.

1. *Count.* Add up the outer electrons. Take one more for each minus charge of an ion and one less for each plus charge. Here $4 + 6 + 1 + 1 = 12$.
2. *Order.* Write the letters with the bonded ones side by side.
3. *One pair each.* Draw one line between each two neighbours. Three lines use six electrons, and six are left.
4. *Fill outside.* Give lone pairs to the atoms at the edge until each has its full count, and then give what is left to the middle. Here all six go to oxygen.
5. *Mend the middle.* If the atom in the middle is short, turn a lone pair of a neighbour into a second or third line. Carbon had only six. Now it has eight.

::: figure fig:lew-five-steps {fig=p1-10-five-steps width=1 interactive=dot-builder}
Formaldehyde in five steps. The last step uses no new electron. It moves a pair that was lone into the space between two atoms. On the web page you move the pairs in five molecules.
:::

At the end, count twice. First all dots and lines together: the number must be that of step 1. Then the count of each atom. Most wrong drawings fail at one of these two counts, and it takes ten seconds to find it.

::: example ex:lew-carbon-dioxide (Carbon dioxide)
Draw $\ce{CO2}$.

*Count.* Carbon brings 4 and each oxygen brings 6, so $4 + 2 \times 6 = 16$ electrons.

*Foretell the bonds.* The three atoms have $3 \times 8 = 24$ places. So there are $(24 - 16)/2 = 4$ shared pairs.

*Order.* There is one carbon atom, and it goes in the middle: O C O. One line on each side uses 4 electrons, and 12 are left. Three lone pairs on each oxygen use them up.

*Mend.* Carbon now counts only 4, so it is short of two pairs. Take one lone pair from the left oxygen and one from the right. The result is O=C=O, with two lone pairs on each oxygen.

*Check.* There are 4 lines and 4 lone pairs, so $2 \times 4 + 2 \times 4 = 16$ electrons. Each atom counts eight. The number of lines is the four that we foretold.
:::

There was a choice in the step before the last. You could have taken both pairs from the same oxygen. That drawing also has 16 electrons and full counts. Keep it in mind, because the next section starts with it.

@fig:lew-gallery has twelve molecules and ions that you will meet again and again. Cover the drawings, take the number of electrons under each one, and see how many you can draw.

::: figure fig:lew-gallery {fig=p1-10-gallery width=1}
Twelve Lewis structures. The number behind each formula is the number of outer electrons. In each drawing it is equal to two for each line plus one for each dot. The minus sign at the oxygen of $\ce{OH-}$ is the topic of the next section.
:::

## What the drawing does not show {#sec:lew-not-a-shape}

Is the first drawing in @fig:lew-not-a-shape right for water, or the second? Both are, and so is the third. A Lewis structure says who is bonded to whom, and with how many pairs. In all three, oxygen has two single bonds and two lone pairs. They are one and the same structure. The fourth drawing is another one, and it is wrong, because there hydrogen has two bonds.

::: figure fig:lew-not-a-shape {fig=p1-10-not-a-shape width=1}
Four drawings with the letters of water. The first three say the same thing. The true angle between the bonds is 104.5° [@nistgeometry2022, water], and nothing in the dots tells you so.
:::

In nature water is bent, with one angle and no other. To find the angle you need one more idea, that the pairs round an atom keep away from each other. Chapter 11 starts from your drawings and adds it.

::: misconception mis:lew-photograph (A Lewis structure is a picture of the molecule)
*"The dots show where the electrons are, and the lines show how the molecule looks."* Then the three drawings of water would be three molecules. There is only one kind of water.

A Lewis structure is nearer to the map of an underground railway. It shows which station is next to which. It does not show the curves of the tunnel, and nobody measures distances on it. A study looked at how students at all levels draw these structures, and at what use they see in them [@cooper2010]. Students still have trouble with the drawing, and many do not connect it with the reasons for learning it. One good reason is that the drawing leads to the properties of the substance. So after each drawing ask one question more: what does it foretell? You have a first answer already, the number of bonds from @sec:lew-how-many-bonds.
:::

::: check chk:count-first
1. How many outer electrons are there in $\ce{PH3}$, in $\ce{HOCl}$ and in the ion $\ce{NO3-}$?
2. Use @eq:lew-bond-count for $\ce{C2H2}$. How many shared pairs does it have, and how many of them lie between the two carbon atoms?
3. A drawing of $\ce{O2}$ has a double bond and three lone pairs on each atom. Which of the two counts at the end finds the fault?
4. Why does a hydrogen atom never stand in the middle of one of these drawings?
5. Your friend draws $\ce{H2O2}$ in a straight row, and you draw it with a zigzag. Who is right?
:::
