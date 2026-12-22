---
title: Close the Ring
---

Put your finger on any carbon of cyclohexane and start to walk. After six steps you stand where you began. The first carbon is on the paper already, and there is no sign for *this one again*. Write a new `C` and you have added an atom that does not exist. Stop before it, and `CCCCCC` is hexane, an open chain.

Your friend on the phone had the same trouble, and one word solved it: a number.

## A cut and a number {#sec:smi-ring}

Take a pair of scissors and cut the ring at one bond, as in @fig:smi-cut. What is left is a chain, and you can write a chain. The cut must not get lost, so both of its ends get the same number.

::: figure fig:smi-cut {fig=f4-12-cut-the-ring width=1}
Cyclohexane. One bond is cut, the walk goes round, and the two ends of the cut carry the same number.
:::

::: definition def:smi-ring-number (Ring number) {lean="none: a rule for writing"}
A digit after an atom in a SMILES is a *ring number*. Two atoms with the same ring number are joined by a bond, as if they stood next to each other.
:::

So cyclohexane is `C1CCCCC1`. The digit belongs to the letter before it. It does not count anything, and it does not say which atom comes first. It is a label like the two halves of a torn ticket: find the two that fit, and join them.

The cut takes nothing away. The bond at the cut is a bond like the others, so the carbon at each end has two carbon neighbours and two hydrogens.

How many cuts do you need? Look at the numbers of atoms and bonds. A walk through $n$ atoms goes along $n - 1$ bonds, since each new atom costs one step. All other bonds must be cuts. Aspirin has 13 atoms and 13 bonds, so it needs $13 - 12 = 1$ cut. Naphthalene has 10 atoms and 11 bonds, so it needs two, and @fig:smi-two-rings shows where they can be.

::: figure fig:smi-two-rings {fig=f4-12-two-rings-two-numbers width=1}
Naphthalene, `C1=CC=C2C=CC=CC2=C1`. The first cut closes the outer edge, and the second is the bond that both rings share.
:::

Two habits make a line easier to read. Cut a single bond when you can, because then no bond sign is needed at the cut. And when a number has done its work, you may use it again. The line `C1CC1C1CC1` has two rings of three carbons, one after the other, and both use the number 1.

::: pitfall
Two digits after one letter are two numbers. In `C12` the carbon has one end of cut 1 and one end of cut 2. For a ring number above 9 you write `%` first, as in `C%12`, but you need this only when so many cuts are open at once that the digits run out.
:::

::: example ex:smi-caffeine (The line of the phone call)
Caffeine has 14 atoms and 15 bonds. The walk takes 13 of them, so there are two cuts. @fig:smi-caffeine has the whole walk.

*Start.* A methyl group, `C`, and then the nitrogen it hangs on. This nitrogen will be the end of a cut, so it is `N1`.

*Round the small ring.* `C=N` and `C2=C1`. Two digits stand here. The first carbon opens cut 2. The next one closes cut 1: it is bonded to the first nitrogen, and the ring of five is complete.

*Round the large ring.* `C(=O)N` is a carbon with an oxygen at its side, and a nitrogen. That nitrogen has a long side trip, `(C(=O)N2C)`: a carbon with its oxygen, a nitrogen that closes cut 2, and the methyl group on it. The ring of six is complete.

*Back at the second nitrogen* there is one atom left, its methyl group, `C`. Together: `CN1C=NC2=C1C(=O)N(C(=O)N2C)C`.
:::

::: figure fig:smi-caffeine {fig=f4-12-caffeine-walk width=1 interactive=line-to-drawing}
The walk through caffeine with its two cuts. The numbers under the line count the atoms.
:::

## Small letters {#sec:smi-small}

At the end of Section 12.1 a trouble was left. You can draw the double bonds of a benzene ring in two ways, and nobody should have to choose. Drawings have the same trouble, and @sec:ske-circle had an old answer to it, the circle. In a line the answer is a small letter.

A small `c` is a carbon in a ring like that of benzene. Benzene is `c1ccccc1`. Between two small letters you write no sign for the bond, because no sign would be right: the bond is neither single nor double, and all six are the same.

Mind the hydrogens. A carbon of such a ring has three neighbours. Two are in the ring, and the third is a hydrogen unless you write something else. @fig:smi-small puts the two rings of six side by side.

::: figure fig:smi-small {fig=f4-12-small-letters width=1}
The same signs in large and in small letters. Six hydrogens hang on the difference.
:::

::: example ex:smi-small-letter (Large or small)
`C1CCCCC1` has six carbons, each with two bonds in the ring. Each needs two hydrogens, so the formula is $\ce{C6H12}$. It is cyclohexane.

`c1ccccc1` has six carbons of a benzene ring, each with one hydrogen. The formula is $\ce{C6H6}$, benzene.

The only difference is whether you press Shift.
:::

::: example ex:smi-toluene (Two lines for toluene)
Toluene is benzene with a methyl group. Start outside, and the line is `Cc1ccccc1`. The first small letter has three neighbours that are carbons, so it carries no hydrogen. Start in the ring next to the methyl group, and you write `c1ccccc1C`.

Do you see why the last `C` hangs on the last ring atom and not on the first? After the digit you still stand on the sixth atom of the ring. The digit adds a bond and does not move you.
:::

Which rings may have small letters? Benzene rings, and rings such as that of pyridine, `n1ccccc1`, where a nitrogen takes the place of a carbon. For other rings the programs follow a rule about electrons that you meet in volume O2, and they do not all draw the border at the same place. You need not worry about it. Large letters with `=` are correct for every ring, as OpenSMILES says too [@opensmiles2016], so aspirin can be `CC(=O)Oc1ccccc1C(=O)O` or `CC(=O)OC1=CC=CC=C1C(=O)O`.

::: remark
Sometimes two benzene rings are joined by a single bond, as in biphenyl. Then two small letters stand next to each other without being in one ring. Here you write the single bond, and it is the only place where you must: `c1ccccc1-c1ccccc1`.
:::

## Three hundred lines for one tablet {#sec:smi-many}

Ethanol had four lines. How many has aspirin? Guess before you look at @fig:smi-many.

::: figure fig:smi-many {fig=f4-12-aspirin-many-lines width=1}
One square is one correct line without needless signs. All walks through each molecule were made by a program and counted, with small letters for the rings.
:::

A longer molecule has more places to start and more forks, and at each fork the choices multiply. For aspirin there are 304 lines, and for caffeine the count is above one thousand. (With both large and small letters allowed, there are more.)

This is awkward for a collection of 119 million compounds. If two people send aspirin in two of its lines, the program must see that it is one compound. So it needs a recipe: number the atoms by a fixed rule, start at the first, and at each fork go the same way each time. The line that comes out is called the *canonical SMILES*. Whatever line of aspirin you give to the program RDKit 2026.09.3, it always writes `CC(=O)Oc1ccccc1C(=O)O`.

The catch is in the words *a recipe*. There are many programs, and each has its own. On the page of aspirin in PubChem stands `CC(=O)OC1=CC=CC=C1C(=O)O` [@pubchem2026]. Both lines are correct and both are canonical, each for its own program. So you may compare canonical lines from one program, and never those from two. Section 12.5 tells how chemists got out of this.

## When a line breaks {#sec:smi-breaks}

You make a mistake in a line sooner or later. Some mistakes give a line that means nothing, and a program tells you so. @fig:smi-breaks has six of them.

::: figure fig:smi-breaks {fig=f4-12-line-breaks width=1}
Six lines that RDKit refuses to read. The mark shows where to look.
:::

The dangerous mistakes are the others: lines that are correct and mean another molecule. Leave out the last `C` of the line for caffeine, and you have `CN1C=NC2=C1C(=O)N(C(=O)N2C)`. A program reads it without complaint. It is theobromine, a bitter substance of cocoa [@pubchem2026]. For this reason you should always read your own line back into a drawing.

::: check chk:cuts
1. How many ring numbers does a line for menthol need? It has 11 atoms that are not hydrogen and 11 bonds between them.
2. Draw `C1CCC=CC1`. What is its formula?
3. Your friend writes `Cc1ccccc1` with a large letter at every place, `CC1CCCCC1`. Which molecule is it now, and how many hydrogens did it gain?
4. Is `C1CC1CC` the same molecule as `CCC1CC1`?
:::
