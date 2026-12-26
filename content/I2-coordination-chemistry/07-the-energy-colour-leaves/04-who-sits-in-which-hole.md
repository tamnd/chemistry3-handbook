---
title: Who Sits in Which Hole?
---

Water always gave the ions six neighbours. In a solid an ion may have a choice. Can we foretell what it does?

## Two kinds of holes {#sec:hmp-holes}

Two famous red stones among the British crown jewels are called rubies, and they are not. They are spinel, an oxide of magnesium and aluminium, $\ce{MgAl2O4}$ [@wikipediaspinelgem2026]. A large family of minerals and materials has its name from it. The black iron ore that a magnet lifts, $\ce{Fe3O4}$, belongs to the family.

In all of them the oxygen ions are packed closely, in layers like oranges. Between them there are holes, and the metal ions sit in these holes. There are two kinds.

::: figure fig:hmp-holes {fig=i2-07-two-kinds-of-holes width=1}
Two places in one crystal, magnesium chromite, at 20 °C. Computed from the record 1543900 of the Crystallography Open Database [@cod1543900].
:::

A hole of the first kind has four oxygen ions around it, a tetrahedron. A hole of the second kind has six, an octahedron. Both are about equally wide here: 196.6 pm from magnesium to its four oxygen ions, and 199.3 pm from chromium to its six.

::: definition def:hmp-spinel (Spinel) {lean="none: a name for a crystal structure"}
A **spinel** is a solid $\ce{AB2X4}$ whose X ions, mostly oxide, are closely packed, and whose metal ions fill one hole with four neighbours and two holes with six for each formula. A and B stand for metals here. When both B ions sit in the holes with six neighbours, one calls the spinel *normal*. When one B sits in the hole with four, and A and the other B in the holes with six, one calls it *inverse* [@wikipediaspinel2026].
:::

::: figure fig:hmp-cell {fig=i2-07-spinel-cell width=1 interactive=spinel-cell}
One cube of magnesium chromite, built up in three steps. The edge is 832.9 pm. In the moving figure you can turn it.
:::

Count in @fig:hmp-cell: 8 magnesium, 16 chromium, 32 oxygen. Not all holes are filled. A cube like this has room for 64 ions with four neighbours and for 32 with six, so seven of eight small holes are empty, and half of the others [@tarantino2016]. There is plenty of room for the ions to sit differently. Why do they sit like this?

## What a hole is worth {#sec:hmp-worth}

Let us ask each ion what it would win in either hole. In a hole with six it is the stabilization that you know. In a hole with four the shelves are turned over: two low places at $-0.6$ and three high ones at $+0.4$, in units of the smaller gap $\Delta_\mathrm{t}$. If the oxygen ions are equally near in both holes, this gap is 4/9 of the larger one (@law:cfs-tetrahedron).

::: example ex:hmp-chromium-in-a-spinel (What chromium(III) would lose)
*The question.* Chromium(III) has three d electrons. How much better is a hole with six for it than a hole with four? The gap is about $\qty{17400}{cm^-1}$, the value with six water molecules [@libretextscrystalfield2022].

*Six neighbours.* Three electrons below: $3 \times 0.4 = 1.2$ gaps, or 250 kJ/mol.

*Four neighbours.* Two electrons on the two low places, and the third one above: $2 \times 0.6 - 0.4 = 0.8$ of the small gap. In the large unit this is $0.8 \times 4/9 = 0.356$, or 74 kJ/mol.

*The difference.* $1.2 - 0.356 = 0.844$ gaps, or 176 kJ/mol.

*What it says.* If chromium had to move to a hole with four, it would lose 176 kJ/mol. For nickel(II) the same sum with $\qty{8500}{cm^-1}$ gives 86. So these two ions should be found with six neighbours, if their shelves have a say.
:::

::: figure fig:hmp-preference {fig=i2-07-price-of-the-wrong-hole width=1}
How much more the d electrons win with six neighbours than with four, in gaps of the octahedron, with high spin.
:::

::: law law:hmp-site-preference (Which hole gives the d electrons more) {lean="none: a sum over two fillings, with 4/9 from a model"}
With high spin and equal distances, the d electrons never win more in a hole with four neighbours than in one with six. In gaps of the octahedron the advantage of six is 0.844 for three and eight d electrons, 0.422 for four and nine, 0.267 for two and seven, 0.133 for one and six, and zero for none, five and ten.
:::

Let us call this advantage the *vote* of an ion. It is an energy and not an opinion. So the d electrons only ever vote for six, or they do not vote. But in each formula one ion has to go into the hole with four. Who? The one that loses least.

::: example ex:hmp-magnetite (Who is squeezed out in the black iron ore?)
*The question.* $\ce{Fe3O4}$ holds one iron(II), with six d electrons, and two iron(III), with five each. Which of them sits in the hole with four?

*Iron(III).* Five electrons win nothing in either hole. No vote.

*Iron(II).* It wins 0.4 gaps with six neighbours and $0.6 \times 4/9 = 0.267$ with four.

*The sum.* If iron(II) sits in the small hole, the whole wins 0.27 gaps. If an iron(III) sits there and iron(II) goes to a hole with six, it wins 0.40. The second is better, by 0.133 gaps, or 17 kJ/mol with the gap 10,400.

*What it says.* $\ce{Fe3O4}$ should be inverse, and it is [@oneill1983].
:::

::: figure fig:hmp-magnetite {fig=i2-07-magnetite-puts-iron-two-in-six width=1}
The two ways to seat the three iron ions of @ex:hmp-magnetite. The triangle is the hole with four, and the diamonds are the holes with six. The hook marks what is found.
:::

The oxide of manganese with the same formula, $\ce{Mn3O4}$, goes the other way, and the rule says so too. Manganese(II) has five d electrons and does not vote. Manganese(III) has four and votes for six, with 0.422 gaps, or 106 kJ/mol with the gap 21,000 of its ion in water [@libretextscrystalfield2022]. So manganese(II) goes into the small hole, and the oxide is normal.

::: figure fig:hmp-hausmannite {fig=i2-07-manganese-oxide-has-both width=1}
The two kinds of manganese in $\ce{Mn3O4}$, from a natural crystal at 22 °C [@cod9001963].
:::

@fig:hmp-hausmannite shows both kinds. The one with four neighbours has them all at the same distance. The one with six has not. Two of its oxygen ions are 35 pm further away than the other four. Keep this picture. The next section is about nothing else.

## Half of the time {#sec:hmp-half}

It is tempting to stop here, with two good answers and a satisfied feeling. But a rule is worth what it does with *all* cases, and not with two that somebody picked.

Hugh O'Neill and Alexandra Navrotsky wrote about the simple spinels in 1983. In about half of the cases where one can use this theory, they say, it does not foretell the right places [@oneill1983]. For the count they point to a table that somebody else had made, Glidewell in 1976. We have not seen that table.

Half! A coin would do as well. So what is going on?

The 17 kJ/mol of the iron ore are a small vote among larger ones. An ion in a crystal feels the charges of all the others, and it matters how high its own charge is and how large it is. Some ions, such as zinc(II), are found with four neighbours although their shelves have nothing to say about it: O'Neill and Navrotsky list the zinc spinels as normal, all of them. A later computation on iron spinels comes to the same view: no single factor accounts for the places of the ions [@santoscarballal2015]. And in a warm crystal some ions sit in the wrong holes anyway, because disorder has its own advantage.

::: remark rem:hmp-when-to-trust (When to trust the rule)
Look at the size of the vote. Chromium(III) has 176 kJ/mol, and the four chromium spinels that we looked up, with magnesium, nickel, iron and copper as the other metal, are all normal [@oneill1983; @santoscarballal2015; @tarantino2016]. Nickel(II) with 86 goes to a hole with six in $\ce{NiFe2O4}$ and in $\ce{NiAl2O4}$. A vote of 17 can lose against nearly anything. And for $\ce{MgAl2O4}$, the gem that gave the family its name, the rule is silent. Neither of its metals has a d electron.
:::

So use the rule as you would use a weather proverb that works well for storms and badly for drizzle. For three and eight d electrons ask it first. For the others, look into a table.

::: figure fig:hmp-check-place {fig=i2-07-check-place-the-ion width=1}
Three spinels, with the d electrons of their ions.
:::

::: check chk:hmp-place
Fill in @fig:hmp-check-place.

1. Nickel ferrite, $\ce{NiFe2O4}$: which ion goes into the hole with four?
2. Nickel chromite, $\ce{NiCr2O4}$: both ions vote for six. Only one can lose. Which one loses less? Take 86 and 176 kJ/mol.
3. Spinel itself, $\ce{MgAl2O4}$: what does the rule say?
4. Which of your three answers are you surest of?
:::
