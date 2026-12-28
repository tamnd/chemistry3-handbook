---
title: A Molecule From Groups
---

Take propane and make its chain longer, one $\ce{CH2}$ at a time: butane, pentane, hexane and so on. What happens to the heat of formation?

You could reason like this. In a long chain every new $\ce{CH2}$ sits between two others that look just like it. It cannot know how long the chain is. So each one should change the heat by the same amount.

That is a prediction, and it can fail. If the ends of the chain were felt a long way inside, or if long chains curled up and rubbed against themselves, the steps would grow or shrink.

::: figure fig:str-each-ch2 {fig=o3-02-each-ch2-the-same-step width=1}
Heats of formation of eight open chains, from ethane to decane, against the number of $\ce{CH2}$ groups [@linstrom2026]. Below, the distances from the line, drawn forty times larger. Nothing is left that has a shape.
:::

It does not fail. In @fig:str-each-ch2 the eight heats lie on a straight line, and the largest distance from it is 0.5 kJ/mol, less than the errors of most of the flames. Each step is −20.7 kJ/mol. We will need this number all through the chapter.

And where does the line start? At −84.2, with no $\ce{CH2}$ at all. That is what the two *ends* cost. Remember the ends. A ring has none.

## Cut between the carbon atoms {#sec:str-cut}

So one $\ce{CH2}$ in a chain is as good as another. Then we can give it a price, and the end of a chain another one. Only the nearest neighbours should count.

::: figure fig:str-cut {fig=o3-02-cut-into-groups width=1}
2-Methylbutane cut into groups. A group is one carbon atom with its hydrogen atoms, and with the *names* of its neighbours. The cuts go through the C−C bonds, so no bond is left out and none is counted twice.
:::

::: definition def:str-group-additivity (Group additivity) {lean="none: a definition of a way to estimate a heat"}
A *group* is an atom with at least two neighbours in the molecule, together with the hydrogen atoms on it. Its price depends on which atoms are its neighbours.

**Group additivity** is the estimate of a property of a molecule as the sum of the prices of its groups.
:::

In an alkane every neighbour is carbon or hydrogen, so four prices are enough. S. W. Benson and H. E. O'Neal give them in a report of 1970, fitted to the measured heats of many molecules [@benson1970].

| Group | Where you find it | Price in kJ/mol |
| --- | --- | --- |
| $\ce{CH3}$ | at an end | −42.2 |
| $\ce{CH2}$ | in a chain | −20.7 |
| $\ce{CH}$ | where a chain branches | −7.9 |
| $\ce{C}$ | where two branches start | +2.1 |

The −20.7 of the table was fitted by other people, to other molecules too, and it is the slope of our line. And twice −42.2 is −84.4, the two ends.

::: law law:str-groups (A heat of formation is a sum over groups) {evidence=lab:str-price-of-a-ring lean="none: a rule found from measured heats, with exceptions that the text names"}
For the gas at 298 K the heat of formation of a molecule is nearly the sum of the prices of its groups, plus a correction for each place where groups that are *not* neighbours press on each other.

For alkanes with open chains the sum is usually right within 3 kJ/mol. For all kinds of molecules together, expect 10 kJ/mol [@wikipediabenson2026].
:::

The word "nearly" has to earn its place, so let us make a bill and look at the bottom line.

::: example ex:str-bill (The bill of 2-methylbutane)
*What heat of formation do the groups give? The measured value is −153.7 kJ/mol [@linstrom2026].*

*Solution.* @fig:str-cut has three ends, one $\ce{CH2}$ and one branch:
$$ 3 \times (\qty{-42.17}{}) + (\qty{-20.71}{}) + (\qty{-7.95}{}) = \qty{-155.2}{kJ/mol}. $$

*Check.* The sum is 1.5 kJ/mol below the measured heat. Another set of prices, made from only four small molecules, is −10.01, −4.99, −2.03 and −0.12 kcal/mol [@wikipediabenson2026]. It gives −37.05 kcal/mol, or −155.0 kJ/mol. So the bill does not hang on the taste of one author.
:::

::: figure fig:str-sum {fig=o3-02-sum-of-groups width=1}
The same molecule as a bill. The last line but one is a correction that the next section explains. With it the sum is −151.8 kJ/mol, and without it −155.2. The measured heat lies between the two.
:::

Notice what has become of hexane and 2,2-dimethylbutane, the pair that the bag of bonds could not tell apart. Hexane is two ends and four links, −167.2. The other one is four ends, one link and one carbon atom with four neighbours, −187.3 without a correction. Now they differ, and the difference has the right sign and nearly the right size.

Build a few more yourself.

::: figure fig:str-builder {fig=o3-02-group-builder width=1 interactive=group-builder}
Twelve alkanes from two choices: how the chain ends, and how many $\ce{CH2}$ groups it has. The bill and the measured heat stand side by side [@benson1970; @linstrom2026].
:::

Go through all twelve and look only at the last number, the gap. For the chains without a branch it stays below 1 kJ/mol. With one branch it is at most 2. And with two branches at one carbon atom it goes up to 5. Something is missing there, and it always has to do with crowded places.

## When groups press on each other {#sec:str-crowd}

A group knows the names of its nearest neighbours and nothing more. What about the neighbours of its neighbours?

::: figure fig:str-crowd {fig=o3-02-neighbours-too-close width=1}
2,2,3,3-Tetramethylbutane, seen along its middle bond, and from the side. Three $\ce{CH3}$ groups in front, three behind. Each one in front stands between two behind, so there are six close pairs.
:::

Look along the middle bond of @fig:str-crowd. Six pairs of $\ce{CH3}$ groups stand only 60° apart, and no turn can help. Turn one half, and it gets worse. You know such a pair from butane: its form with the two ends at 60° costs about 3 kJ/mol more than the stretched one (@sec:trn-steric). The bill needs a line for this. Benson and O'Neal take 3.3 kJ/mol for each close pair, counted in the best form of the molecule.

For our crowded molecule the groups without a correction give −248.9 kJ/mol. The measured heat is −225.9. The gap of 23 is far more than any error of a flame. With six close pairs the bill says −228.8, and only 2.9 are left.

So the correction is needed. Is it also *right*? Here be careful. In 2-methylbutane there is one close pair, and the correction makes the bill slightly worse: a gap of 1.9 instead of 1.5. In 2,2-dimethylbutane it goes the right way for the wrong amount. It turns a gap of 2 below into a gap of 5 above, and that is worse as well. In 2,3-dimethylbutane, with two pairs, it is right on the spot. One number for all close pairs is a rough tool.

::: remark rem:str-how-good (How far off may a bill be?)
Take all fourteen alkanes of this section. The gaps are between −5.0 and +2.9 kJ/mol, and their root mean square is 2.3. So for a new alkane, write "within 5 kJ/mol", not "within 0.1", although the prices have two decimals. When the bill of a molecule is off by 20, then something is in the molecule that no group knows about. A ring, for example.
:::

This is the real use of the bill. It is not there to replace the flame. Its job is to say what a molecule would cost if there were *nothing special* about it. Then somebody burns the substance and measures the heat, and the gap is what is special.

::: figure fig:str-check-bill {fig=o3-02-check-the-bill width=1}
For @chk:str-bill. Somebody made this bill for 2,3-dimethylbutane, and it does not fit the measured heat.
:::

::: check chk:str-bill
1. One line of @fig:str-check-bill is wrong. Find it without the measured heat, and then check your answer with it.
2. Make the bill for 2-methylpropane. The measured heat is −134.2 kJ/mol. How large is the gap?
3. A bill for hexane is 60 kJ/mol too low. Is there something special in hexane, or something special in the person who made the bill?
4. An alkane with an open chain has $T$ carbon atoms where it branches once and $Q$ where it branches twice. Show that it has $2 + T + 2Q$ ends.
:::

One thing remains from the first figure of this section. Join the two ends of a chain, and the ends are gone. What is the bill for a ring?
