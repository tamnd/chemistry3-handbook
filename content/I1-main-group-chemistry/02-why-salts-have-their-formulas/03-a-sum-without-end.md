---
title: A sum without end
---

Sit on one sodium ion inside a grain of salt. Six chloride ions pull on you, twelve sodium ions behind them push, eight more chloride ions pull, and so on, through millions of layers. What is the total?

You know the answer from P1: 1.7476 times the pull of one single neighbour. You also know the trick, which was to count in neutral cubes (@sec:bon-adding-up). Here we ask what P1 left open. Why must it be neutral cubes? And is there one number for salt, or one number for each kind of crystal?

## Shell after shell {#sec:cyc-shells}

@fig:cyc-shells-around-an-ion counts the neighbours by their distance. All distances are multiples of the shortest one, $r_0$, by $\sqrt2$, $\sqrt3$, $\sqrt4$ and so on.

::: figure fig:cyc-shells-around-an-ion {fig=i1-02-shells-around-an-ion width=1}
The first five shells around a sodium ion in rock salt. Under each: how many ions, how far, and their share when one neighbour at the shortest distance counts as 1.
:::

The shares are $+6$, $-8.49$, $+4.62$, $-3$, $+10.73$. They do not get smaller. The number of ions in a shell grows with the square of the distance, and the pull of each falls only with the distance itself. So the far shells matter *more* than the near ones, and the sum in @fig:cyc-sum-that-jumps swings wilder with each step. Up to ten times $r_0$ it runs between −10 and +13.

::: figure fig:cyc-sum-that-jumps {fig=i1-02-sum-that-jumps width=1}
The sum over all ions inside a ball, for larger and larger balls. It never settles. The dashed line is 1.7476.
:::

You may read in some places that this sum "slowly converges". It does not, and our figure shows the first ten steps of why. What is going on?

Count the charge in the ball. After the first shell it has one sodium and six chloride ions: a charge of −5. After the second it is +7. A ball cut out of salt nearly always has a charge, and its edge is covered with it. You add up the energy of a charged lump, and the lump gets larger. No grain of salt has such a charge.

## Neutral blocks {#sec:cyc-neutral-blocks}

The cure is a promise: each step adds only blocks without a charge. In @fig:cyc-neutral-cubes the ions on the border of the cube are cut. Half of an ion on a face is inside, a quarter on an edge, an eighth at a corner. Each cube has the charge zero.

::: figure fig:cyc-neutral-cubes {fig=i1-02-neutral-cubes width=1}
A cube around one ion, with its border ions cut, and the next larger one. The parts that count are drawn full. You see the middle layer: a corner of the square is an edge of the cube, and the eighths lie in the layers over and under it.
:::

With this cut, the sum obeys. The cubes with one, two, three, four and five steps to each side give

$$ \qty{1.4560}{}, \quad \qty{1.7518}{}, \quad \qty{1.7470}{}, \quad \qty{1.7477}{}, \quad \qty{1.7475}{}, $$

and @fig:cyc-sum-that-settles shows how fast the line becomes flat.

::: figure fig:cyc-sum-that-settles {fig=i1-02-sum-that-settles width=1 interactive=grow-the-cube}
The sum in neutral cubes. $n$ counts the steps from the middle to the wall. After the third cube you see no change on this scale. In the small frame the scale is a hundred times finer.
:::

::: derivation der:cyc-why-cubes-settle (Why a neutral block is soon forgotten) {lean="none: an argument for the size of the terms, not a proof"}
How strongly does a far block act on the ion in the middle? Take first a block with a charge $q$ at the distance $R$. Its energy goes with $q/R$.

Now a block with one $+$ and one $-$ in it, at the distance $a$ from each other. From far away the two nearly cancel. What is left is a difference:
$$ \frac1R - \frac1{R+a} \approx \frac{a}{R^2}. $$
This is smaller than $1/R$ by the factor $a/R$. And if beside this block stands another one with the order turned round, even this difference is nearly cancelled by the next, and the rest goes with $a^2/R^3$.

The number of blocks at the distance $R$ grows with $R^2$. With charged blocks the total per shell grows with $R^2 \times 1/R = R$, and it runs away. With neutral blocks it goes with $R^2 \times a^2/R^3 = a^2/R$, so each shell adds less than the one before. That is not yet enough, since $1 + \tfrac12 + \tfrac13 + \dots$ grows without end. But the cube looks the same from its six sides. What the blocks on one pair of sides add, those on the others take away, and what is left falls off much faster.
:::

There is a lesson in this that goes beyond salt. The sum has infinitely many pulls and infinitely many pushes, and what comes out depends on the order in which you add them. Mathematics by itself does not choose the order. The thing on your table does: a grain of salt is neutral, whichever way you cut it.

## One number for each pattern {#sec:cyc-one-number}

Look at what the sum needs. It needs signs, and distances as multiples of $r_0$. It does not need the length $r_0$ itself, and it does not know which elements sit there. So the number belongs to the *pattern*.

::: definition def:cyc-madelung-constant (Madelung constant) {lean="none: a definition, with nothing to prove"}
Ions with the charges $z_+$ and $z_-$ stand as points in a crystal with the shortest distance $r_0$. The energy of one mole of formula units, counted from ions that are far apart, is
$$ E = -M_\mathrm{A}\,\frac{C\,\lvert z_+ z_-\rvert}{r_0}, \qquad C = \frac{N_\mathrm{A}e^2}{4\pi\varepsilon_0} = \qty{138935}{kJ.pm/mol}. $$ {#eq:cyc-madelung}
The number $M_\mathrm{A}$ is the **Madelung constant** of the pattern.
:::

Erwin Madelung found the first such number in 1918 [@libretextsionic2026]. @fig:cyc-three-patterns has three patterns with their constants, and here are four.

| Pattern | Neighbours | $M_\mathrm{A}$ per formula unit |
| --- | --- | --: |
| rock salt, NaCl | 6 and 6 | 1.7476 |
| caesium chloride, CsCl | 8 and 8 | 1.7627 |
| zinc blende, ZnS | 4 and 4 | 1.6381 |
| fluorite, CaF₂ | 8 and 4 | 2.5194 |

::: figure fig:cyc-three-patterns {fig=i1-02-three-patterns-three-numbers width=1 interactive=turn-three-patterns}
Three ways to pack ions. In rock salt each ion has six neighbours, in caesium chloride eight, and in fluorite the metal ion has eight and the fluoride ion four. Sodium has a cross, calcium is half dark and fluoride has a ring.
:::

Two things in this table are worth a second look. First, eight neighbours are hardly better than six: 1.763 against 1.748, less than one percent. The two extra ones pull, but the ions of the same sign come closer too. Second, $\ce{CaF2}$ seems to be far ahead. But a formula unit of it has three ions and not two. Per ion the four patterns have 0.87, 0.88, 0.82 and 0.84, and that is nearly one number. Keep this in mind for Section 2.5.

::: example ex:cyc-pull-of-mgo (Magnesium oxide against sodium fluoride)
Both have the rock salt pattern, and their distances are similar: 231.7 pm in $\ce{NaF}$ and 210.65 pm in $\ce{MgO}$ [@swanson1953a]. By @eq:cyc-madelung the pull is
$$ \ce{NaF}: \quad \qty{1.7476}{} \times \frac{\qty{138935}{}}{\qty{231.7}{}} = \qty{1048}{kJ/mol}, $$
$$ \ce{MgO}: \quad \qty{1.7476}{} \times \frac{\qty{138935}{} \times 4}{\qty{210.65}{}} = \qty{4611}{kJ/mol}. $$
The factor is 4.4. The charges give 4, since both are doubled. The shorter distance gives the other 1.1. No wonder that magnesia, which is $\ce{MgO}$, lines ovens.
:::

## A trap with caesium {#sec:cyc-caesium-trap}

Neutral cubes seem to be a safe recipe. Try them for caesium chloride, and @fig:cyc-caesium-trap shows what you get. The sum settles, but not on one value. It jumps between two, for ever.

::: figure fig:cyc-caesium-trap {fig=i1-02-caesium-trap width=1}
Neutral cubes in caesium chloride. $m$ counts the half cells from the middle to the wall. Each cube has a wall of one kind of ion, and the sum jumps between two values. Their mean is right.
:::

Each cube is neutral. But all of its outer walls are of one kind, once caesium and once chloride. The wall of a cube with caesium outside has its plus outside and its minus one step further in, on all six sides. This skin of two layers does not cancel. It lifts the energy of everything inside by the same amount, however large the cube is. With chloride outside it goes the other way. So the mean of the two is the right number, 1.763.

You need not remember this. Remember the question that found it: *what is on the border of my piece?* When you add up something with far partners, the border is a part of the sum.

::: figure fig:cyc-check-line-of-ions {fig=i1-02-check-line-of-ions width=1}
For the check: a row of ions, with a bracket around the piece that counts.
:::

::: check chk:a-sum-without-end
1. In the row of @fig:cyc-check-line-of-ions the two ions at the ends of the bracket are cut in half. What is the sum for the ion in the middle? The value for an endless row is 1.386.
2. Potassium chloride and magnesium oxide have the same Madelung constant. How can that be, when one is so much harder to melt than the other?
3. Why does the sum over balls not become better when you make the ball larger?
4. A crystal changes from the rock salt pattern to that of caesium chloride, and $r_0$ stays the same. By how many percent does the pull grow? What if $r_0$ grows by 3 percent at the same time?
:::

Now we can turn one length into an energy: 282.0 pm for salt gives 861 kJ/mol. The ladder said 787. And there is something else that should worry you. By our formula the energy becomes deeper and deeper when $r_0$ gets smaller. Why does the crystal stop at 282 pm at all?
