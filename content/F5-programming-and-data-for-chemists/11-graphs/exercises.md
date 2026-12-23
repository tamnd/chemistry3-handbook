---
title: Exercises
---

You need a pencil for all of these problems and a computer for none. Atoms count from 1, in the order of the letters. "Atoms" are the atoms besides hydrogen, unless a problem says something else. The substances are here to be written as lists, and no problem is a plan for something to do with them.

## First steps

::: exercise exr:gph-lactic-table {level=1 kind=computation}
Lactic acid from sour milk is `CC(O)C(=O)O`.

(a) Write the list of atoms and the list of bonds, with the orders.

(b) Make the table of neighbours. Check the number of entries.

(c) Which atoms have three neighbours? What do you see at these places in a drawing?
:::

::: exercise exr:gph-draw-maltol {level=1 kind=computation}
Maltol gives baked bread and caramel a part of their smell. This is its table of neighbours. The sign = stands before a neighbour at the other end of a double bond.

| Atom | Neighbours |
| -- | ------ |
| 1 C | 2 |
| 2 C | 1, =3, 9 |
| 3 C | =2, 4, 5 |
| 4 O | 3 |
| 5 C | 3, =6, 7 |
| 6 O | =5 |
| 7 C | 5, =8 |
| 8 C | =7, 9 |
| 9 O | 8, 2 |

(a) How many bonds are there? Do not draw anything yet.

(b) How many rings?

(c) Now draw the molecule. Give its formula.
:::

::: exercise exr:gph-three-lines {level=1 kind=computation}
Fill in the hydrogens and write the formula.

(a) `OCC(O)CO`, glycerol

(b) `O=Cc1ccccc1`, benzaldehyde, the smell of bitter almonds in marzipan

(c) `OC(=O)c1cccnc1`, nicotinic acid, a vitamin
:::

::: exercise exr:gph-broken-line {level=1 kind=context views=true}
A line in a file reads `CC1CCC(C(C)C)C(O)C`. It should be menthol, $\ce{C10H20O}$. @fig:gph-problem-broken has the line with the places counted.

(a) What does our program say, and which place does it name?

(b) Mend the line with one sign. Where does it stand?

(c) A program that is too kind passes over the digit and says nothing. Draw the molecule that it makes. What is its formula?

(d) Put your two drawings side by side. Which numbers differ: atoms, bonds, hydrogens, rings?
:::

::: figure fig:gph-problem-broken {fig=f5-11-problem-broken-line width=1}
For @exr:gph-broken-line. A line of 18 signs, with their places from 1 on.
:::

## One more idea

::: exercise exr:gph-sugar {level=2 kind=computation}
(a) A molecule in one piece has 20 atoms and 23 bonds. How many rings has it?

(b) @fig:gph-problem-sugar has table sugar with a number at each atom. Count the bonds that are not in a ring. Then count the bonds in the rings, and the rings.

(c) Write the neighbours of atoms 5, 9 and 21. Which atom joins the two halves of the molecule?

(d) In water with some acid, sugar slowly takes up one molecule of water and falls into two sugars with six carbons each. Look at the graph before and after, with the water molecule counted as a piece. How do $V$, $E$, $P$ and $R$ change?
:::

::: figure fig:gph-problem-sugar {fig=f5-11-problem-sugar width=0.95}
For @exr:gph-sugar. Table sugar, sucrose, with the numbers that the line in @ex:gph-rings gives to the atoms.
:::

::: exercise exr:gph-two-counts {level=2 kind=derivation views=true}
In F4 you found the rings together with the extra bonds from nothing but the formula (@eq:ske-unsaturation). Now you have a second way, from the graph.

(a) Take cholesterol, $\ce{C27H46O}$. What does the formula say? What does the graph say? Which bond explains the difference?

(b) Do the same for caffeine, $\ce{C8H10N4O2}$, with 14 atoms and 15 bonds.

(c) Now derive the one from the other, for a molecule in one piece with $C$ carbon, $N$ nitrogen, $O$ oxygen and $H$ hydrogen atoms. All bonds of an atom together are 4, 3 or 2. Add them up over all atoms besides hydrogen. Which bonds did you count twice, and which once?

(d) Show in a drawing of cholesterol which bonds each of the two ways has counted.
:::

::: exercise exr:gph-tree {level=2 kind=derivation}
A molecule without a ring, in one piece, is called a *tree* in mathematics.

(a) Show that a tree with $V$ atoms has $V - 1$ bonds. Use @thm:gph-ring-count.

(b) Show it again without the theorem. Begin with one atom, and hang on one atom after the other.

(c) Now count the hydrogens as atoms, too. An alkane with $n$ carbons is a tree in which each carbon has four bonds and each hydrogen one. Get the number of hydrogens from (a).

(d) Does your derivation need to know whether the chain has branches?
:::

::: exercise exr:gph-most-bonds {level=2 kind=estimation}
How many bonds can 30 carbon atoms have among themselves?

(a) Give an upper limit from the four bonds of carbon. How many rings would that make?

(b) If you forget chemistry and join each point to every other one, how many lines are there between 30 points?

(c) In the football molecule $\ce{C60}$ each carbon has three neighbours. Compute the bonds and the rings.

(d) The surface of $\ce{C60}$ has 12 rings of five and 20 rings of six. Compare with (c). Where have you seen this difference in the chapter?
:::

::: exercise exr:gph-two-rounds {level=2 kind=computation}
Two alcohols with the formula $\ce{C4H10O}$ are `CCC(C)O` and `CC(C)CO`.

(a) Write the number of neighbours at each atom. Write the labels of both molecules, sorted. Do they differ?

(b) Do one round. Write the sorted labels again.

(c) Which label settles it, and what does it say in words of chemistry?

(d) Do the sums differ if you leave the symbols out?
:::

::: exercise exr:gph-five-bonds {level=2 kind=data}
Someone typed the list of bonds of 3-methylbutyl ethanoate, the smell of ripe bananas. The formula is $\ce{C7H14O2}$. The list is invented, and one number in it is wrong.

| Atoms | |
| -- | -- |
| 1 to 9 | C, C, O, O, C, C, C, C, C |

| Bond | Order | | Bond | Order |
| -- | -- | -- | -- | -- |
| 1, 2 | 1 | | 5, 6 | 1 |
| 2, 3 | 2 | | 6, 7 | 1 |
| 2, 4 | 1 | | 7, 8 | 1 |
| 4, 5 | 1 | | 2, 9 | 1 |

(a) Add up the bonds of each atom. Which atom has too many?

(b) Which row is probably wrong? The name of the substance helps you to mend it.

(c) A colleague says: "I put atom 9 on atom 5, then no atom has five bonds and the formula is right as well." Test both parts of his sentence. What did he forget?

(d) Which faults in a list of bonds can a count of bonds find, and which not? Give one example of each.
:::

## One step further

::: exercise exr:gph-ring-bonds {level=3 kind=derivation}
(a) Prove: a bond is in a ring if and only if the molecule does not fall apart without it. Use steps 1 and 3 of the proof of @thm:gph-ring-count.

(b) A molecule in one piece has $R$ rings. Take away all the bonds that are in no ring. Into how many pieces does it fall, if there are $B$ such bonds?

(c) Test (b) with menthol and with cholesterol.

(d) `InRing` counts the pieces two times for each bond, with the bond and without it. Suppose that one count needs about one step for each atom and two for each bond. How many steps are that for cholesterol, and for a protein with 5,000 atoms and 5,100 bonds? A hint: only the order of magnitude matters.
:::

::: exercise exr:gph-twelve-cage {level=3 kind=computation views=true}
Take two rings of six carbon atoms and put one above the other. Number the lower ring 1 to 6 and the upper ring 7 to 12, so that 7 stands above 1, 8 above 2, and so on. Three posts hold them together: the bonds 1 to 7, 3 to 9 and 5 to 11. All bonds are single.

(a) Give $V$, $E$ and $R$.

(b) How many hydrogens are there? Write the formula.

(c) Draw the cage from the side and from above. How many rings can you point to in each drawing? Count the lower and the upper ring and the windows between the posts.

(d) Compare with $R$. Compare with adamantane. What is the rule for such cages?

(e) Which atoms get the same number in every round of @alg:gph-refine? A hint: how many kinds of atoms are there at the start?
:::

::: exercise exr:gph-charges {level=3 kind=context}
Our reader stops at the first square bracket. Let us teach it to go on. In a bracket everything is written: the symbol, then `H` with a number if there is more than one, then the charge with `+` or `-`.

(a) Read by hand: `[Na+].[Cl-]`, `[NH4+]` and `[NH3+]CC(=O)[O-]`. Write the atoms, their hydrogens and their charges.

(b) Write a rule for the card in @alg:gph-read. Which new boxes does an atom need?

(c) Which step of @alg:gph-fill must *not* be done for such an atom, and why?

(d) Three inputs are wrong: `[Na+`, `[+Na]` and `[Nx]`. Write the message for each: what, where, what was expected.

(e) In a full line an `@` can stand in the bracket for a left or right hand. Should your reader pass over it, or stop? Give a reason for a list of medicines.
:::

::: exercise exr:gph-two-faults {level=3 kind=data}
Go back to the two rows of @lab:gph-fifty-lines.

(a) Carvone is `CC1=CCC(CC=O)C(C)=C` in the file, and its formula is $\ce{C10H14O}$. Put the missing `1` behind the second `C` in the bracket `(CC=O)`, and compute the formula. Then take the line from the file again and put the `1` behind its last letter. Which formula comes out now?

(b) What do you learn from (a) about the formula as a witness? What tells you the right place?

(c) Ibuprofen is `CC(C)Cc1ccc(CC(=O)O)cc1` in the file, and its formula is $\ce{C13H18O2}$. Name three places where one more `C` gives this formula.

(d) Ibuprofen has a methyl group beside the acid group. Write its line.

(e) You have a file with 50,000 rows. Make a plan with at most three steps that finds as many faults as possible without looking at a drawing. Which faults still remain?
:::

::: exercise exr:gph-twenty-orders {level=3 kind=estimation}
Two molecules have 20 atoms each, and you want to try all lists of partners.

(a) Estimate $20!$, the product of all whole numbers from 1 to 20. A hint: @sec:gph-two-orders has the product up to 10. Then pair 11 with 20, 12 with 19, and so on.

(b) A computer checks a thousand million lists in each second. How long does it need?

(c) Now you know the labels. There are ten labels, and each belongs to two atoms. How many lists are left?

(d) And if there are only five labels, each for four atoms? What makes the search short: few atoms, or many different labels?
:::
