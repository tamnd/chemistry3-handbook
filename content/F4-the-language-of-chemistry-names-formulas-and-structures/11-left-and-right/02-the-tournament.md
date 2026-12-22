---
title: The Tournament
---

You telephone a friend who builds models. "Take a carbon atom with $\ce{H}$, $\ce{CH3}$, $\ce{NH2}$ and $\ce{COOH}$. Put $\ce{H}$ at the back. Then the others go round with the clock." Your friend asks at once: from which one to which one? You have to name an order of the three. If you say $\ce{NH2}$, $\ce{COOH}$, $\ce{CH3}$, the job is done. If you do not, each of you may think of another order, and two different models are built.

So the word for a hand needs an order of the four groups that everybody finds again. It must work for every group that a chemist may meet, also for those that nobody has made yet. That is why a list of groups will not do. What works is a rule.

The rule in use today was worked out by Robert Cahn, Christopher Ingold and Vladimir Prelog, and their paper of 1966 is its main source [@cahn1966]. It is called the CIP rule, after their initials. It looks at one property of an atom only, the atomic number. @fig:han-steps shows the atoms that you meet most often.

::: figure fig:han-steps {fig=f4-11-rank-by-number width=1}
Atoms by atomic number. Hydrogen is below all others.
:::

## Round by round {#sec:han-rounds}

Think of the centre as the middle of a target, as in @fig:han-spheres. The four atoms on the centre are on the first circle. The atoms bonded to these are on the second circle, and so on. Chemists call the circles *spheres*.

::: figure fig:han-spheres {fig=f4-11-spheres width=0.85}
The atoms of cysteine round their centre. The pale O with a broken edge is a copy, and you will soon see where it comes from.
:::

::: definition def:han-ranking (The ranking of the neighbours) {lean="none: the statement about trees of atoms is part of the program of this chapter"}
Compare the groups of a centre sphere by sphere, from the inside to the outside. Stop as soon as there is a difference.

1. *First sphere.* The atom with the higher atomic number wins.
2. *Second sphere.* Only groups that are still equal go on. For each one, list the three atoms that are bonded to its first atom, without the centre, the highest first. Compare the first atoms of the two lists, then the second ones, then the third ones. The first difference decides.
3. *Next spheres.* If the lists are equal, go one atom further out and compare in the same way. Begin with the branch that stood higher in the last list.

An atom with a *double bond* counts the atom at the other end twice, and with a *triple bond* three times. The added atoms are copies.

The winner gets rank 1 and the last one rank 4.
:::

Carbon has three atoms besides the centre, but nitrogen has only two and oxygen one. The places that are left over stay empty, and an empty place loses to every atom, even to hydrogen.

It works like a tournament. Most groups are out after the first round. Only those with a tie play again.

::: example ex:han-rank-alanine (The four groups of alanine)
*First sphere.* The four atoms are N, C, C and H. Nitrogen has the highest number, 7, so $\ce{NH2}$ has rank 1. Hydrogen has the lowest, so it has rank 4. The two carbon atoms are equal.

*Second sphere.* The carbon atom of $\ce{COOH}$ has one O with a double bond and one O with a single bond. The first counts twice, so the list is (O, O, O). The carbon atom of $\ce{CH3}$ has (H, H, H). O beats H at the first place.

The ranks are: 1 for $\ce{NH2}$, 2 for $\ce{COOH}$, 3 for $\ce{CH3}$, 4 for $\ce{H}$. @fig:han-alanine shows the two rounds.
:::

::: figure fig:han-alanine {fig=f4-11-tournament-alanine width=1 interactive=rank-any-four}
The tournament of alanine. A group goes on to the next sphere only while it is tied.
:::

Why are there copies? A double bond should count for more than a single one, or $\ce{CHO}$ and $\ce{CH2OH}$ would be nearly alike. The copy is the way to say so with atoms only. It is a mark on paper, and no such atom is in the molecule. @fig:han-copies has the three cases that you need. Notice the group in the middle: each end of $\ce{C=C}$ gets a copy of the other end.

::: figure fig:han-copies {fig=f4-11-double-counts-twice width=1}
Above, the group as it is. Below, the group as it is counted. The line at the left goes to the centre.
:::

## The first difference decides {#sec:han-first}

Now try $\ce{CH2OH}$ against $\ce{C(CH3)3}$, at the left of @fig:han-first-point. The second group is larger and heavier. If you add the atomic numbers of the three atoms, you get $8 + 1 + 1 = 10$ for the first and $6 + 6 + 6 = 18$ for the second. But the rule does not add. It compares place by place, and at the first place O beats C. So $\ce{CH2OH}$ wins.

::: figure fig:han-first-point {fig=f4-11-first-point-of-difference width=1}
Two comparisons in the second sphere. Read each list from the left, and stop at the first difference.
:::

This is how words stand in a dictionary. "Az" comes after "abzzzz", because the second letter decides and nobody looks at the rest. The size of a group, its weight and the number of its atoms play no part.

::: example ex:han-rank-cysteine (One sulfur against three oxygens)
Cysteine has $\ce{CH2SH}$ where alanine has $\ce{CH3}$. @fig:han-cysteine shows its tournament.

*First sphere.* Again N, C, C and H. $\ce{NH2}$ has rank 1, $\ce{H}$ has rank 4, and the two carbon atoms are tied.

*Second sphere.* $\ce{CH2SH}$ has (S, H, H). $\ce{COOH}$ has (O, O, O). At the first place S meets O, 16 against 8. Sulfur wins, and the two hydrogen atoms are never asked.

The ranks are: 1 for $\ce{NH2}$, 2 for $\ce{CH2SH}$, 3 for $\ce{COOH}$, 4 for $\ce{H}$. In alanine $\ce{COOH}$ was second. In cysteine it is third.
:::

::: figure fig:han-cysteine {fig=f4-11-tournament-cysteine width=1}
The tournament of cysteine. One sulfur atom puts $\ce{CH2SH}$ before $\ce{COOH}$.
:::

Keep this in mind for the prediction of this chapter. No group has moved. The places in space are those of alanine. Only the ranks have changed.

## When the second sphere is a tie {#sec:han-tie}

The centre of limonene has three carbon neighbours and one hydrogen. @fig:han-tie shows them with the lists.

::: figure fig:han-tie {fig=f4-11-limonene-tie width=1}
The tournament of limonene. The two arms of the ring are equal in two spheres, and the third decides.
:::

In the second sphere the group outside the ring has (C, C, C), because its first carbon atom has a double bond and counts one carbon twice. It has rank 1. The two arms of the ring both have (C, H, H), so they go on. There is one carbon atom in each list, and we go out to it. On the way toward the double bond this carbon has a double bond itself, so its list is (C, C, H). On the other way it is a plain $\ce{CH2}$ with (C, H, H). At the second place C beats H, and the arm toward the double bond has rank 2.

If a branch splits, you get more than one list in the next sphere. Compare the lists of the higher branches first. In a ring, you may walk round until you come back to an atom that you have passed. Write it once more as a copy, and stop there.

Are three spheres enough? For nearly all centres in this volume they are. Some molecules need more, and some need further rules, for example for two groups that differ only in their own hand. The authors of the rule published a stricter form in 1982, after attempts to teach it to computers had shown that some points were not clear enough [@prelog1982]. In 2018 the writers of several programs compared their results and put together a set of 300 test molecules on which programs can be checked [@hanson2018]. The letters in this chapter were found by a program too, and a second program checked them.

::: check chk:han-ranking
1. Rank $\ce{OH}$, $\ce{CH3}$, $\ce{H}$ and $\ce{Cl}$.
2. Which stands higher, $\ce{CH2Br}$ or $\ce{CF3}$?
3. Which stands higher, $\ce{CHO}$ or $\ce{CH2OH}$? Write both lists.
4. A friend says that $\ce{C(CH3)3}$ stands above $\ce{CH2F}$, because it has more carbon. What do you answer?
:::
