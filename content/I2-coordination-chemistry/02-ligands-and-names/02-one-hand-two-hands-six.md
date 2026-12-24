---
title: One Hand, Two Hands, Six
---

Some molecules have more than one atom that passes the three questions. If two of them can hold the *same* metal at the same time, something new begins: the ligand closes a ring.

## Teeth {#sec:lig-teeth}

F4 told you the pictures for it, teeth and a claw (@sec:cpx-teeth). Now we need the number.

::: definition def:lig-denticity (Denticity) {lean="none: a definition, with nothing to prove"}
The **denticity** of a ligand is the number of its donor atoms that are bound to one and the same metal atom. The word comes from the Latin word for tooth. A ligand with two or more of them on one metal is a **chelate** ligand.
:::

Read the definition once more and look for the small word *are*. It does not say "can be". The denticity belongs to a ligand *in a complex*. Carbonate holds cobalt with two of its oxygen atoms in $\ce{[Co(CO3)(NH3)4]+}$ and with only one in $\ce{[Co(CO3)(NH3)5]+}$. It is the same ion. In the first complex four ammonia leave two places free, and carbonate takes both. In the second one five ammonia leave only one, and the other hand of carbonate stays empty. So when somebody asks "how many teeth has carbonate", the honest answer is a question: where?

::: figure fig:lig-hands {fig=i2-02-hands-of-ligands width=1}
Ligands with one, two, three, four and six hands. Each has its short name, if it has one. The number is the largest one that is common for *one* metal; a ligand can also use fewer.
:::

::: rule rule:lig-count-donors (Count the donor atoms)
The coordination number of a metal is the sum of the donor atoms that touch it. For each kind of ligand multiply the number of ligands by the denticity, and add up:
$$
\text{coordination number} = n_1 d_1 + n_2 d_2 + \cdots
$$ {#eq:lig-count}
Do not count the ligands, and do not count the pairs of electrons that a ligand has somewhere else.
:::

::: example ex:lig-count-en (Three ligands, six neighbours)
*The question.* How many neighbours has nickel in $\ce{[Ni(en)3]^2+}$? The short sign en is ethane-1,2-diamine, $\ce{H2N-CH2-CH2-NH2}$.

*The donor atoms.* Each en has two nitrogen atoms with one lone pair each. The carbon atoms have none. So the denticity is at most 2.

*The sum.* Three ligands with two donor atoms: $3 \times 2 = 6$.

*Does the crystal agree?* In the record 2300357 there are six nitrogen atoms round the nickel, each at 213.2 pm [@cod2300357]. The next atoms are carbon atoms of the same ligands, at 294 pm, and they hold nothing. Six it is.
:::

## A molecule that bites {#sec:lig-bite}

So far en was a word with two hands. Now look at it.

::: figure fig:lig-en-bites {fig=i2-02-en-bites-nickel width=1 interactive=en-bites-nickel}
The ion $\ce{[Ni(en)3]^2+}$ from a crystal at 293 K. One of the three ligands is in colour. On the screen you can turn the ion and measure: from the nickel to a nitrogen, from nitrogen to nitrogen, and the angle between them. The hydrogen atoms are left out. Crystallography Open Database, record 2300357 [@cod2300357].
:::

Five atoms make a ring: nickel, nitrogen, carbon, carbon, nitrogen. The angle at the nickel in this ring is called the **bite**. If the six neighbours stood at the corners of a perfect octahedron, each angle between two that are side by side would be 90°. The bite of en on nickel is 81.9°. The molecule is a little too short for the place. It pulls its two nitrogen atoms together, and the octahedron leans.

::: example ex:lig-bite-of-en (How far apart are the two hands?)
*The question.* The nitrogen atoms are 213.2 pm from nickel, and the angle at the nickel is 81.9°. How far are the two nitrogen atoms from each other?

*The drawing.* Nickel and the two nitrogen atoms make a triangle with two equal sides. Cut it in the middle. Each half has a right angle, the long side 213.2 pm, and the angle $81.9°/2 = 41.0°$ at the nickel.

*The sum.* $2 \times 213.2 \times \sin 41.0° = 2 \times 213.2 \times 0.656 = 280$ pm.

*Compare.* The crystal says 279.6 pm. For a bite of 90° they would have to be $2 \times 213.2 \times \sin 45° = 302$ pm apart. So 22 pm are missing, and the ligand has no more to give.
:::

Has it really no more to give? Here is something that surprised us. By itself, in its own cold crystal, the molecule en is stretched out. Its nitrogen atoms are 384.5 pm apart [@cod2100664]. They look away from each other. To bite, it must first *fold*: turn round the bond in the middle until both hands are on one side. Then the distance is about 280 pm. You could say that en has no bite of its own. It gets one when there is something to bite.

Now give the same molecule to five metals.

::: figure fig:lig-bite-graph {fig=i2-02-bite-against-chain width=1}
The same ligand on five metals. To the right the distance from the metal to a nitrogen, upwards the bite. The line is what a chain of a fixed length would do. The points fall more slowly than the line, for the chain gives way a little. Each point is the mean of one crystal.
:::

| Metal | Metal to N, pm | Bite | N to N, pm | Record |
| --- | --- | --- | --- | --- |
| cobalt(III) | 196.8 | 85.2° | 266.4 | [@cod2200710], 123 K |
| chromium(III) | 207.5 | 82.6° | 274.0 | [@cod7052006], 90 K |
| nickel(II) | 213.2 | 81.9° | 279.6 | [@cod2300357], 293 K |
| zinc(II) | 218.3 | 80.4° | 281.9 | [@cod2104880], 140 K |
| manganese(II) | 227.0 | 78.2° | 286.3 | [@cod7710003], 150 K |

Read the table from top to bottom. The metal gets larger, and the nitrogen atoms move out by 30 pm, or 15 percent. The distance between the two hands grows as well, but only by 20 pm, or 7 percent. The chain gives way, but it does not give enough. So the angle must close, from 85° to 78°.

(The five crystals were measured at five temperatures, and the ions have different neighbours. A difference of half a degree means nothing here. Seven degrees do.)

Think of a pair of compasses. The metal is the hinge, the legs are the bonds, and a short thread joins the two points. Make the legs longer and keep the thread. What happens to the angle?

## Rings of four, five, six and seven {#sec:lig-rings}

The length of the thread is the number of atoms between the hands. Count the ring with the metal in it.

::: figure fig:lig-rings {fig=i2-02-rings-of-four-to-seven width=1}
A metal and one ligand for each size of ring. Carbonate has one atom between its two donor atoms and makes a ring of four. Then come rings of five, of six and of seven. The first three are drawn with angles from crystals. The last one is what the drawing on paper would like, with a question mark.
:::

| Atoms in the ring | Ligand | Metal | Bite | Record |
| --- | --- | --- | --- | --- |
| 4 | carbonate | cobalt(III) | 67.2° | [@cod1541970] |
| 5 | ethane-1,2-diamine | cobalt(III) | 84.7° to 85.4° | [@cod2200710] |
| 5 | oxalate | iron(III) | 79.4° to 81.1° | [@cod7704756], 100 K |
| 6 | acetylacetonate | cobalt(III) | 96.6° to 96.8° | [@cod2016055], 110 K |
| 6 | propane-1,3-diamine | nickel(II) | 86.6° to 88.7° | [@cod2201443], 298 K |

A ring of four is tight. In carbonate the two oxygen atoms belong to the same carbon, they are 212 pm apart, and nothing can be done about it. The octahedron has to come down from 90° to 67°. It exists, and you can keep such a salt in a bottle, but the angle tells you that it is a compromise.

Rings of five and of six come near to 90°, from below and from both sides. No wonder that they are the common ones. In a five-ring the chain is a little short and in a six-ring it is about right or a little long.

::: figure fig:lig-oxalate-acac {fig=i2-02-oxalate-and-acac width=1}
Two ligands that hold with two oxygen atoms and make flat rings. Oxalate is stiff: its ring has five atoms. Acetylacetonate, short acac, makes a ring of six. Its charge is spread over both oxygen atoms, so the two bonds to the metal are alike.
:::

And seven? Add one more carbon to the chain, and you have butane-1,4-diamine. On paper it closes a ring of seven atoms without trouble. In a crystal with silver it did not do it. Each silver ion there has two nitrogen neighbours, at 213.4 and 213.8 pm, and they belong to *two different molecules* [@cod2203000]. Each molecule holds one silver with its left hand and the next silver with its right hand, and so on through the whole crystal. A long chain has so many ways to lie that its second hand seldom comes back to the first metal by itself. Let us be fair to the seven-ring, though. Silver with two neighbours has them across from each other, and no short chain can reach that far. The crystal shows what the ligand *can* do instead. It does not show that a ring of seven is impossible, and with other ligands such rings exist.

::: rule rule:lig-ring-size (The size of the ring)
Rings of five and of six atoms, the metal counted, fit two neighbouring places of an octahedron with little strain. A ring of four fits badly and still occurs. From seven on the second hand often holds another metal.
:::

How much energy a ring brings, and why it brings any at all, is the subject of Chapter 11. Here we measured only angles.

## Six hands in one molecule {#sec:lig-edta}

Back to the bottle in the shower. The word EDTA stands for a molecule with *two* nitrogen atoms in the middle and four arms that end in acid groups (@def:edt-edta).

::: figure fig:lig-edta {fig=i2-02-edta-six-hands width=1}
The ion $\ce{edta^4-}$ with its six hands marked: two nitrogen atoms, and one oxygen atom from each of the four acid groups. The other four oxygen atoms have lone pairs too, but a second hand of the same group would need a ring of four. How the molecule looks when it is closed round a metal you see in F4 (@sec:cpx-six) and, with its energy, in Chapter 11.
:::

Count the rings that close. One goes over the bridge of the two nitrogen atoms, and one goes over each arm. That makes five, and each of the five has five atoms. Somebody has planned this molecule with @rule:lig-ring-size in his head, or he had luck.

But be careful with "six". EDTA has ten atoms with lone pairs, and it uses six. And a metal that is large enough can take still more neighbours beside it. Iron(III) with edta keeps one water as well, and then it has seven [@wikipediaedta2026]. The hands of the ligand and the places of the metal are two numbers, and they need not be equal.

## Two hands that cannot meet {#sec:lig-cannot-reach}

Does a molecule with two donor atoms always make a ring? Look at pyrazine.

::: figure fig:lig-cannot-reach {fig=i2-02-cannot-reach width=1}
Above, en on a metal: the two pairs look to one point. Below, pyrazine: a ring of six with a nitrogen at each end. The two nitrogen atoms are about as far from each other as those of en, but their pairs look in opposite directions. Pyrazine holds two metals and never one with both hands.
:::

This is a nice trap. The ring of pyrazine is nearly a regular hexagon, and its sides are close to the 139 pm of benzene. The two nitrogen atoms sit at opposite corners, and in a regular hexagon opposite corners are two sides apart: about $2 \times 139 = 278$ pm. In en on nickel it is 279.6 pm. That is as good as the same distance! If distance were all, pyrazine would bite as well as en does. It cannot, because of the third question of @sec:lig-three-things. The pairs look the wrong way. A distance is a number, a hand is an arrow.

So a ligand can have two hands and hold two metals. That opens a door to something new.

::: figure fig:lig-check-count {fig=i2-02-check-count-neighbours width=1}
For @chk:lig-count. Five formulas, and for each ligand a small card with its donor atoms.
:::

::: check chk:lig-count
Use the five formulas and the cards of @fig:lig-check-count.

1. How many neighbours has the metal in each, if every ligand uses all the hands on its card?
2. Which two of the five have the same number of ligands and a different number of neighbours?
3. In one of them water is written behind a dot. Does it count?
4. Glycinate, $\ce{H2N-CH2-COO-}$, holds copper(II) with its nitrogen and one oxygen. How many atoms has the ring?
:::
