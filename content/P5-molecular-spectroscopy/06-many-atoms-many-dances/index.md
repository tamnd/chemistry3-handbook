---
title: Many Atoms, Many Dances
---

::: figure fig:nmd-opening {fig=p5-06-opening-three-lines-of-steam width=1}
What steam does to infrared light. Three groups of lines stand around 1595, 3657 and 3756 cm⁻¹ [@nistwatervib2026]. The three places and the three strengths [@cccbdbfundamentals2022] are measured. The fine lines are calculated for a stiff molecule that turns, so this is not a measured spectrum.
:::

A molecule of water has two O-H bonds, and they are equal. So you would expect *one* line where these bonds are stretched. Steam has two, at 3657 and at 3756 cm⁻¹. They are 99 cm⁻¹ apart.

Which bond makes which line? Perhaps one of the two is a little stiffer. But you can turn the molecule around, and nobody can say which one it was. And there is something odder. Later in this chapter you find out where the line of *one* O-H bond stands when the other bond leaves it in peace. It is at about 3707 cm⁻¹. Look at @fig:nmd-opening again. At 3707 there is no group of its own. It is just the middle between the two.

So the question was wrong. No bond makes a line. What makes it, then?

::: figure fig:nmd-three-views {fig=p5-06-no-bond-of-its-own width=1}
Three views of one fact. Left: two equal bonds that share an atom. Middle: two equal weights on two springs, with a weak spring between them. Right: two equal levels that push each other apart.
:::

You have seen this before, in a room with two pendulums on one string (@sec:eig-beats). When one swings, the other one starts. In a molecule of water the string is the oxygen atom. In this chapter you give each bond a number for its stiffness and let a computer tell you the lines. Then comes the best part. You keep the same springs, exchange two atoms, and say where the new lines are *before* you look.

All the work here is done with numbers. No gas of this chapter needs to be in the room.

## Goals

After this chapter you can:

- count the dances of a molecule, and draw them for water and for carbon dioxide;
- write the table of the springs and the table of the masses for three atoms, and get the lines from them;
- foretell the lines of heavy water from those of water, and say why you are about 1 % too low;
- explain a line too many, by two levels that push each other apart, or by a dance with two steps;
- say which lines belong to a group of atoms, which ones to the whole molecule, and how sure you are.

## Are you ready?

You need the matrix of two bonds that share an atom (@sec:eig-co2) and its eigenvalues. You need the count of the vibrations from F7 (@def:wig-freedom), and the rule that infrared light needs a dipole that changes. And you need the spring of one bond, with its reduced mass and its tired top, from Chapter 4.

1. A matrix has 5 in both places of the diagonal and 1 in the two other places. What are its eigenvalues?
2. How many numbers say where the atoms of ammonia, $\ce{NH3}$, are?
3. A spring stays the same, and the mass on it becomes four times as large. What happens to the frequency?
4. Two atoms of one element shake against each other. Does the dipole change?

The answers: 6 and 4. Twelve, three for each atom. It becomes half as large. No, the two ends are equal at all times, so this shake takes no infrared light.

## Predict

You replace both H atoms of water by D, which are twice as heavy. By what factor do the three lines fall: by 2, by about 1.4, or not at all? Do all three fall by the same factor? Write it down, with a reason. The answer stands in @sec:nmd-turn-the-page.
