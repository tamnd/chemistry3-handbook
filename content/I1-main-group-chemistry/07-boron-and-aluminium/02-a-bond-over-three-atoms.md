---
title: A bond over three atoms
---

You cannot see a molecule of diborane, and you cannot hold a ruler to it. But a beam of fast electrons can. In 1951 Kenneth Hedberg and Verner Schomaker at Pasadena sent one through the gas and measured the rings behind it.

## Rings instead of a ruler {#sec:bor-rings}

An electron is a wave as well as a particle. When it passes a molecule, each atom throws a small wave of its own, and the waves from two atoms add up or cancel. For the same two atoms, what comes out depends only on the *distance* between them, for the molecules in a gas point in all directions. So the rings on the plate are a list of distances. A calculation turns the rings into hills on a line, one hill for each distance that occurs in the molecule.

::: figure fig:bor-rings {fig=i1-07-electrons-as-a-ruler width=1}
What such rings would give for two molecules, computed for this book from the places of the atoms. Upper curve: the real molecule with its bridges. Lower curve: a molecule built like ethane. The first hill is where they differ most.
:::

@fig:bor-rings has the hills for two candidates. If diborane were built like ethane, it would have six equal links between boron and hydrogen and one sharp first hill. With bridges it has four short links and four long ones. The hill is wide and leans to the right. The rings of the real gas fitted the second one only.

::: example ex:bor-lengths (Two lengths for the same two atoms)
Hedberg and Schomaker found 118.7 pm for the hydrogens at the ends, 133.4 pm for the ones in the middle and 177.0 pm between the boron atoms [@hedberg1951]. The errors that they gave were 3.0, 2.7 and 1.3 pm. In 1965 Bartell and Carroll measured again and found 119.6, 133.9 and 177.5 [@bartell1965].

*Are the two lengths different?* The gap is $133.4 - 118.7 = \qty{14.7}{pm}$. If the two errors work against us, $3.0 + 2.7 = \qty{5.7}{pm}$ of it can be lost. The gap stays. The second paper gives $133.9 - 119.6 = \qty{14.3}{pm}$.

*Is a hydrogen in the middle bound to both?* Its distance to each boron is the same, 134 pm. It is 12 percent longer than an ordinary link, and far too short for two atoms that only touch.
:::

::: figure fig:bor-two-lengths {fig=i1-07-two-lengths width=0.95}
The middle of the molecule at one scale, with the lengths of 1965 in picometres. The bridges stand in the plane of the paper. The four ends in truth stick out of it, to the front and to the back. Here they are turned into the paper, so that you can compare the lengths.
:::

So the shape is this. Take two boron atoms and four end hydrogens and lay them flat on the table. Now put one hydrogen above the middle and one below it. @fig:bor-diborane-3d lets you turn the model until you believe it. Each boron has four neighbours, nearly as in a tetrahedron, and nobody has a stick to nowhere.

::: figure fig:bor-diborane-3d {fig=i1-07-diborane-3d width=0.9 interactive=diborane-3d}
Diborane from the front and along the line of the two boron atoms. In the right-hand view you see the two planes: the end hydrogens in one, the bridges in the other.
:::

## One cloud from three orbitals {#sec:bor-one-cloud}

Now the electrons. Look at one of the two bridges: boron, hydrogen, boron. The end bonds use two electrons and two orbitals of each boron atom. Every boron has four outer orbitals, one 2s and three 2p, so two are left. Mix them as in @mod:mag-hybrid, and each boron points one lobe at the upper hydrogen and one at the lower.

So over the bridge three orbitals meet: a lobe from the left, the round 1s of the hydrogen, a lobe from the right. In P1 two orbitals gave two sums (@der:mag-two-levels). Three orbitals give three.

::: figure fig:bor-three-orbitals {fig=i1-07-three-orbitals-one-cloud width=1}
Three ways to add three orbitals. The two colours are the two signs of the wave. Where equal signs meet, the wave grows. Where opposite signs meet, it is cancelled, and a node lies between the atoms.
:::

In the first sum all three have the same sign. The wave grows in both gaps, and nothing cancels. An electron there is near all three nuclei, and its level is low. In the second sum the two boron lobes have opposite signs. The hydrogen in the middle would have to agree with both, so it stays out. That level is neither lower nor higher than before. In the third sum the hydrogen disagrees with both, and the level is high.

::: figure fig:bor-three-levels {fig=i1-07-three-levels width=0.95}
Left, two orbitals and their two levels, as in the hydrogen molecule. Right, three orbitals in a row and their three levels. In both cases one pair is enough to fill what helps. Heights in units of the coupling of two neighbours.
:::

How many electrons does the low level hold? Two. And two is what the bridge has: four electrons for two bridges. The pair that was missing is not needed, because the only levels that it could fill bring nothing. That is the answer to the opening question.

::: definition def:bor-three-centre-bond (Three-centre bond) {lean="none: a definition, with nothing to prove"}
A **three-centre bond** is one pair of electrons in an orbital that spreads over three atoms and holds all three together.
:::

::: figure fig:bor-one-cloud {fig=i1-07-one-cloud-three-atoms width=0.9}
The cloud of one pair over boron, hydrogen and boron, computed from the first sum of the figure before. The darker the colour, the more often the pair is met there. There is no gap and no edge between a "first" and a "second" bond.
:::

How strong is it? A small model tells you.

::: model mod:bor-three-orbitals (Three orbitals in a row) {lean="none: a model of chemistry with one invented scale"}
Three orbitals stand in a row at the same height. Each one couples with its neighbour with the strength $\beta$, and the first does not feel the third. Then the three levels lie lower by $\sqrt{2}\,\beta$, at zero, and higher by $\sqrt{2}\,\beta$. Two orbitals by themselves would give one level lower by $\beta$ and one higher by $\beta$.

*It leaves out* that boron and hydrogen do not start at the same height, that the two boron atoms push each other, and that lengths change.
:::

You will derive the square root yourself in @exr:bor-three-in-a-row. Count with it: a pair in the bridge gains $2 \times 1.41\,\beta = 2.83\,\beta$, a pair in a plain bond gains $2\,\beta$. So one pair over three atoms gives *more* than one pair over two. But it has two links to serve, and each link gets only 1.41, which is 71 percent of a plain bond. Weaker links are longer. So the 134 pm are no surprise.

## What a bridge pays {#sec:bor-price-of-a-bridge}

Does nature agree with the model? The tables have the heats of $\ce{BH3}$ and $\ce{B2H6}$ as gases, 24 and 8.5 kcal/mol [@wagman1968]. In kilojoules,
$$ \ce{2BH3(g) -> B2H6(g)}, \qquad \Delta H = \qty{35.6}{} - 2 \times \qty{100.4}{} = \qty{-165}{kJ/mol}. $$

So two molecules of $\ce{BH3}$ do join, and there are two new places where they hold each other, not one. That is your prediction settled: about 200, and the bond is in the middle twice. For the heat of $\ce{BH3}$ the old table prints no decimal, so do not trust the last digits.

Split the bill as we did with other molecules (@sec:bon-mean-energies). One plain bond of boron with hydrogen has 372 kJ/mol, taken from $\ce{BH3}$. Four of them sit at the ends of diborane. Take them off the whole bill, and 455 is left for each bridge, or 227 for each of its two links.

| | one pair in all | for each link |
| --- | --: | --: |
| plain bond, measured (kJ/mol) | 372 | 372 |
| bridge, measured (kJ/mol) | 455 | 227 |
| bridge against plain, measured | 1.22 | 0.61 |
| bridge against plain, model | 1.41 | 0.71 |

The model has the right order and the right story, and it promises too much. With a model of one line, that is a fair result. It left out that two boron atoms with their charges sit close together, and we said so before we looked.

::: figure fig:bor-student {fig=i1-07-student-longuet-higgins width=1}
Oxford, during the war: a student brings an essay to his tutor. Drawn from the bare facts, and not from a picture.
:::

Who saw it first? The idea of a bridge had been in the air for years, and nobody could say why it should hold. At Oxford a student, Christopher Longuet-Higgins, wrote about it for his tutor R. P. Bell. He was born in 1923, and the paper of the two came out in 1943 [@longuethiggins1943; @wikipedialonguethiggins2026]. He was twenty at most. Eight years later the rings of Hedberg and Schomaker had their say.

::: misconception mis:bor-line-is-pair (Each line is a pair, and eight is the rule)
<!-- chb:allow W006 the wrong idea in the words of the people who hold it -->
*"A line between two atoms is two electrons. If there are not enough electrons, there is no molecule."* It comes from good teaching. Lines and pairs fit nearly every molecule that you meet in the first years. A study of bonds in salts found that learners from school to doctoral level have wrong ideas of some kind and like simple models best [@coll2003]. And in interviews with 56 students of chemistry some wrong ideas on bonds outlived all their courses [@nicoll2001]. (We read the abstracts of both. Neither asked about diborane.)

@fig:bor-misconception-line shows both readings. In diborane the two lines that meet at a bridge hydrogen are *not* four electrons. Together they are two (@sec:bor-one-cloud). Test it with the count of @ex:bor-count: with pairs on all eight links you would need sixteen electrons, and there are twelve. A line says "these two are neighbours and hold each other". How many electrons do it is a second question, and only a count answers it.
:::

::: figure fig:bor-misconception-line {fig=i1-07-misconception-line-is-pair width=1}
Left, crossed out: every line read as a pair, with sixteen electrons. Right: four pairs at the ends, and one pair for each bridge.
:::

::: figure fig:bor-check-bridge {fig=i1-07-check-bridge-or-end width=0.75}
For the check: diborane with four of its hydrogens numbered.
:::

::: check chk:a-bond-over-three-atoms
1. Which of the numbered hydrogens in @fig:bor-check-bridge is held by a plain bond, and which by a bridge? Which *links* are weaker?
2. You take one electron out of the low level of a bridge. Does the bridge get stronger or weaker? And what happens if you add one to the middle level?
3. In a molecule the link from an atom X to hydrogen is 12 percent longer than in all its relatives. What would you suspect, and what would you count?
4. "Two bridges, four electrons." Why is there no third bridge in diborane?
:::

Two boron atoms helped each other out, because nobody else was there. What do they do when a neighbour has a pair to spare?
