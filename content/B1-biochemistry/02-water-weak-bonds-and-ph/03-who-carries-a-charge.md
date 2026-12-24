---
title: Who carries a charge?
---

A cook puts a slice of lemon beside the fish. A small molecule, trimethylamine, $\ce{(CH3)3N}$, has a large part in the smell of fish [@wikipediatrimethylamine2026]. Drip lemon juice on the fish, and the smell gets weaker at once. The acid has not destroyed the molecule. It has handed it a proton:

$$ \ce{(CH3)3N + H+ <=> (CH3)3NH+} $$

The form on the right has a charge. Water holds on to it, so it cannot leave for the air, and what does not reach the nose has no smell. One proton decides whether the molecule stays in the water or goes.

In a cell this happens everywhere. A group with a proton more or less has another charge, so it holds on to other partners and hides in other places. To know what a large molecule does, you must know which of its groups carry a charge *at the pH where it lives*. Is there a quick way to see it?

## One formula for every group {#sec:wat-one-formula}

Take any acid $\ce{HA}$. @eq:pro-ka says

$$ K_\mathrm{a} = \frac{[\ce{H+}]\,[\ce{A-}]}{[\ce{HA}]}, \qquad \text{so} \qquad \frac{[\ce{A-}]}{[\ce{HA}]} = \frac{K_\mathrm{a}}{[\ce{H+}]} = 10^{\mathrm{pH} - \mathrm{p}K_\mathrm{a}}. $$

The ratio of the two forms depends on nothing but the *difference* between the pH and the $\mathrm{p}K_\mathrm{a}$. How strong the solution is does not matter. Now we want the share, the part of the whole that has given its proton away. If there are $q$ of $\ce{A-}$ for each one of $\ce{HA}$, the share is $q/(1+q)$. Divide above and below by $q$:

$$ \text{share without } \ce{H+} = \frac{1}{1 + 10^{\,\mathrm{p}K_\mathrm{a} - \mathrm{pH}}} $$ {#eq:wat-share}

Try three values. At $\mathrm{pH} = \mathrm{p}K_\mathrm{a}$ the power is 1, and the share is one half. One unit of pH above, it is $1/1.1 = 0.91$. One unit below, it is $1/11 = 0.09$. Outside of these two the group has practically decided.

::: figure fig:wat-share {fig=b1-02-share-curve interactive=slide-the-pka width=0.95}
The share of a group that has given its proton away, against the pH, for three values of the $\mathrm{p}K_\mathrm{a}$. All three curves have the same shape and stand at different places. Computed with @eq:wat-share. On the screen you can push the $\mathrm{p}K_\mathrm{a}$ step by step and see how the share at pH 7.4 moves.
:::

@fig:wat-share holds a second fact. The curve is always the same. A strong acid and a weak one differ only in the place where it stands. Learn it once, and you know it for all groups of all proteins.

::: figure fig:wat-three-rules {fig=b1-02-three-rules-of-one width=1}
Three rules to keep in your head. At the $\mathrm{p}K_\mathrm{a}$ half of the group has given its proton away. One unit above it is ten to one without the proton, and one unit below it is ten to one with it. Each frame has 22 groups.
:::

## With the proton or without: which one is charged? {#sec:wat-which-one}

Here many people slip. @eq:wat-share counts the form *without* the proton. It does not say that this form carries the charge. There are two families:

- An acid such as acetic acid, $\ce{CH3COOH}$, is neutral *with* its proton and has a minus charge without it. Above its $\mathrm{p}K_\mathrm{a}$ it is charged.
- A base such as ammonia, $\ce{NH3}$, has a plus charge *with* the proton, as $\ce{NH4+}$, and is neutral without it. *Below* the $\mathrm{p}K_\mathrm{a}$ it is charged.

So do it in two steps, always. First compare the pH with the $\mathrm{p}K_\mathrm{a}$: is the proton on or off? Then write the form down and look at its charge. Never guess the charge from the word acid.

The table below has the groups that you will meet again and again. They stand in a chain of amino acids, and the values were measured in short chains of five.

| Group | With the proton | Without it | $\mathrm{p}K_\mathrm{a}$ | At pH 7.4, most of it is |
| --- | --- | --- | --- | --- |
| acid end of a chain | $\ce{-COOH}$ | $\ce{-COO-}$ | 3.7 | minus |
| aspartic acid | $\ce{-COOH}$ | $\ce{-COO-}$ | 3.7 | minus |
| glutamic acid | $\ce{-COOH}$ | $\ce{-COO-}$ | 4.3 | minus |
| histidine | ring with $\ce{NH+}$ | ring with $\ce{N}$ | 6.5 | neutral |
| amino end of a chain | $\ce{-NH3+}$ | $\ce{-NH2}$ | 8.0 | plus |
| cysteine | $\ce{-SH}$ | $\ce{-S-}$ | 8.6 | neutral |
| tyrosine | $\ce{-OH}$ | $\ce{-O-}$ | 9.8 | neutral |
| lysine | $\ce{-NH3+}$ | $\ce{-NH2}$ | 10.4 | plus |

Table: Groups in a chain at 25 °C, in water with 0.1 mol/L of potassium chloride [@thurlkill2006]. Chapter 3 explains the names. You need no more of them here than their numbers.

Most of these numbers are far from 7. At the pH of a cell the acids are bare and the amines are full, and they stay so when the pH moves a little. One line of the table is different, and @sec:a-cell-holds-its-ph comes back to it.

::: example ex:wat-phosphate (Phosphate in blood)
Phosphate has a $\mathrm{p}K_\mathrm{a}$ of 7.2 for the step from $\ce{H2PO4-}$ to $\ce{HPO4^2-}$. Which share is $\ce{HPO4^2-}$ at pH 7.4? What is the mean charge of the phosphate?

*Solution.* The share without the proton is $1/(1 + 10^{7.2 - 7.4}) = 1/(1 + 0.631) = 0.61$. So 61 percent carries two minus charges and 39 percent carries one. The mean charge is $-(0.61 \times 2 + 0.39 \times 1) = -1.61$.

*Check.* The pH lies above the $\mathrm{p}K_\mathrm{a}$, so more than half must have lost the proton. It lies only 0.2 above, so it must be far less than ten to one. Both are true. In this example both forms are charged, and the word "charged" would not tell them apart.
:::

::: example ex:wat-vinegar (Vinegar in a cell)
Acetic acid has a $\mathrm{p}K_\mathrm{a}$ of 4.76. Which share still has its proton at pH 4.76, at pH 3 and in a cell at pH 7.2?

*Solution.* At pH 4.76 it is one half. At pH 3 the share *without* is $1/(1 + 10^{1.76}) = 0.017$, so 98 percent have the proton. At pH 7.2 the ratio of $\ce{A-}$ to $\ce{HA}$ is $10^{2.44} = 275$, so one in 276 has it, 0.4 percent.

*Check.* From pH 3 to 7.2 the ratio must grow by $10^{4.2} = 15800$. At pH 3 it is $10^{-1.76} = 0.0174$, and $0.0174 \times 15800 = 275$.
:::

This last example explains an old use of vinegar. The form with the proton has no charge, so it can cross the oily skin of a cell. The form without it is held back by the water. In something sour most of the acid is neutral and slips in. Inside, at pH 7.2, it loses its proton at once and is caught there with its charge. The cell must then get rid of more and more protons. A food in vinegar keeps well for this reason and because of the low pH itself. The sum does not tell which food is safe to keep, and for how long. For that people follow tested recipes.

## A number that can move {#sec:wat-moving-pka}

One warning about the table. A $\mathrm{p}K_\mathrm{a}$ belongs to a group *in its surroundings*. In water a charge wears its coat and is comfortable to have. Deep in an oily place there is no coat. There the neutral form is favoured, and the $\mathrm{p}K_\mathrm{a}$ moves: up for an acid, down for a base.

How far can it move? People put a glutamic acid into the oily core of a small protein, where it does not belong. Its $\mathrm{p}K_\mathrm{a}$ went up by 4.3 units [@dwyer2000]. By the step of ten this is $4.3 \times 5.7 = 25$ kJ/mol, the price for a charge in a poor place. With a $\mathrm{p}K_\mathrm{a}$ near 8.6 such a group is neutral at pH 7.4, although the table says "minus". A neighbour with a charge has a similar effect. A plus nearby makes it easier for an acid to become minus.

So the table is a good first guess for a group on the outside of a protein. It is a poor one for a group inside. Nature uses the difference: in Chapter 7 you will see groups that work *because* their $\mathrm{p}K_\mathrm{a}$ is wrong.

::: check chk:who-carries-a-charge
1. @fig:wat-form shows three groups. Draw each of them as it looks at pH 7.4, with its charge.
2. A group has $\mathrm{p}K_\mathrm{a} = 9.4$. Which share has given its proton away at pH 7.4?
3. Trimethylamine has $\mathrm{p}K_\mathrm{a} = 9.8$ for the form with the proton. Is most of it charged at pH 7? Why does the fish smell all the same?
4. A lysine sits deep in the oily core of a protein. Does its $\mathrm{p}K_\mathrm{a}$ go up or down?
:::

::: figure fig:wat-form {fig=b1-02-check-form-at-ph width=0.9}
Three groups with their $\mathrm{p}K_\mathrm{a}$. All of them are drawn with the proton on.
:::
