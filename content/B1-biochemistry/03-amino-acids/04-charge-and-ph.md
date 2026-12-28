---
title: Charge and pH
---

At pH 7 lysine is positive and glutamate is negative. But a cell, a lemon and a bar of soap have different pH values. What is the charge of a molecule with *four* groups at pH 5, and how do you find the pH at which it is zero?

## Add the shares {#sec:ami-add-shares}

One group is a question of a share, and you have done it. With more groups you add the shares. A group with nitrogen is $+1$ when it *has* its proton. A group with COOH, SH or the OH of tyrosine is $-1$ when it has *lost* it. So the *mean charge* is
$$ z = \sum_{\text{plus}} \frac{1}{1 + 10^{\mathrm{pH} - \mathrm{p}K_\mathrm{a}}} \;-\; \sum_{\text{minus}} \frac{1}{1 + 10^{\mathrm{p}K_\mathrm{a} - \mathrm{pH}}} . $$ {#eq:ami-mean-charge}

The first sum runs over the amino end, Lys, Arg and His. The second one runs over the acid end, Asp, Glu, Cys and Tyr. No single molecule has a charge of 0.17. A molecule has a whole number of charges at each moment, and $z$ is the mean over many molecules, or over a long time for one.

Which $\mathrm{p}K_\mathrm{a}$ do you put in? Here is a trap that has caught many tables.

*A group in a free amino acid is not the same as the group in a chain.* In free glycine the acid group sits beside an $\ce{NH3+}$, which helps the proton to leave, and it has 2.35. At the end of a chain this neighbour is gone. There the measured value is 3.67. So there are two sets of numbers, and one sum takes all its numbers from *one* set.

| Group | In a chain | Free amino acid |
| ------------------- | ---------- | -------------------------------------- |
| acid end | 3.67 | 2.35 (Gly), 1.88 (Asp), 2.18 (Lys) |
| Asp, side chain | 3.67 | 3.65 |
| Glu, side chain | 4.25 | 4.25 |
| His, side chain | 6.54 | 6.00 |
| amino end | 8.00 | 9.78 (Gly), 9.60 (Asp), 8.95 (Lys) |
| Cys, side chain | 8.55 | 8.08 |
| Tyr, side chain | 9.84 | 10.07 |
| Lys, side chain | 10.40 | 10.53 |
| Arg, side chain | 12.3 | 12.48 |

The values for a chain were measured at 25 °C in short chains of alanine with one other group in them [@thurlkill2006], and only arginine is from another table [@wikipediaproteinogenic2026]. The free values are from two tables [@nkuaminoacids2026; @wikipediaproteinogenic2026]. A group in a *folded* protein can be somewhere else again, as you will see at the end of this section.

::: example ex:ami-little-chain (Five groups in one chain)
The chain His-Glu-Lys-Ala has an amino end, an acid end and three side chains with a charge. What is its mean charge at pH 7.0?

*Solution.* Take each group with its value for a chain.

| Group | $\mathrm{p}K_\mathrm{a}$ | Share with a charge | Adds |
| ------------ | -------- | ------------------- | ------- |
| amino end | 8.00 | $1/(1 + 10^{-1.00}) = 0.909$ | $+0.909$ |
| His | 6.54 | $1/(1 + 10^{0.46}) = 0.257$ | $+0.257$ |
| Lys | 10.40 | 1.000 | $+1.000$ |
| Glu | 4.25 | 0.998 | $-0.998$ |
| acid end | 3.67 | 1.000 | $-1.000$ |

The sum is $z = +0.17$.

*Check.* At pH 1 all plus groups are full and no minus group is, so $z$ must be $+3$. At pH 13 it must be $-2$. The formula gives $+3.00$ and $-2.00$.
:::

You can do the same at each pH and draw the result (@fig:ami-add and @fig:ami-charge). The curve begins high, falls in steps and never rises. Each step is one group that lets its proton go. At a $\mathrm{p}K_\mathrm{a}$ the curve is steep, and between two values that are far apart it is nearly flat.

::: figure fig:ami-add {fig=b1-03-shares-that-add width=1}
The five groups of His-Glu-Lys-Ala, one curve for each, and their sum. Computed with @eq:ami-mean-charge.
:::

::: figure fig:ami-charge {fig=b1-03-charge-against-ph width=0.95}
The mean charge of His-Glu-Lys-Ala against the pH. It is $+3.00$ at pH 1, $+1.17$ at pH 5, $-0.94$ at pH 9 and $-2.00$ at pH 13. It crosses zero at pH 7.27. Computed.
:::

## Where the charge is zero {#sec:ami-zero}

Somewhere on its way from plus to minus the curve crosses zero. This point has a name, and it is a kind of address of a molecule.

::: definition def:ami-isoelectric-point (Isoelectric point) {lean="none: a definition"}
The **isoelectric point** pI of a molecule is the pH at which its mean charge is zero. Below its pI the molecule is positive, and above its pI it is negative.
:::

Can a molecule have two such points? It cannot, and the shape of the shares shows why.

::: derivation der:ami-one-point (At most one point of zero charge)
Raise the pH by a small step. The share $1/(1 + 10^{\mathrm{pH} - \mathrm{p}K_\mathrm{a}})$ of each plus group gets smaller, because the power of ten below the line grows. The share $1/(1 + 10^{\mathrm{p}K_\mathrm{a} - \mathrm{pH}})$ of each minus group gets larger, and it counts with a minus sign.

So each group lowers $z$, and the sum falls at every step as long as there is at least one group. A curve that always falls has each height at most once. The height zero is one of them.

A chain has an amino end and an acid end. At a low pH its charge is above zero and at a high pH it is below zero, so its curve does cross, and it crosses once.
:::

::: lean der:ami-one-point
**A computer checked this.** Lean checked this for any number of groups. With at least one group the charge falls at each step to a higher pH, so it is zero at one pH at most. With at least one plus group and one minus group there is exactly one such pH. That each group follows its own share, and does not feel the others, went in as it is. In a real chain the groups feel each other a little.
:::

A molecule with only plus groups, or only minus groups, has no isoelectric point. Its curve comes near zero and never reaches it.

For an amino acid with two groups you do not need the curve.

::: theorem thm:ami-pi-two (The mean of two values) {lean="none: two lines of algebra, given here"}
A molecule has one group that is positive with its proton, with the value $\mathrm{p}K_2$, and one group that is negative without it, with the value $\mathrm{p}K_1$. Then
$$ \mathrm{pI} = \frac{\mathrm{p}K_1 + \mathrm{p}K_2}{2} . $$ {#eq:ami-pi-two}

::: proof
The charge is zero when the two shares are equal:
$$ \frac{1}{1 + 10^{\mathrm{pI} - \mathrm{p}K_2}} = \frac{1}{1 + 10^{\mathrm{p}K_1 - \mathrm{pI}}} . $$
Two such fractions are equal only when the exponents are equal, so $\mathrm{pI} - \mathrm{p}K_2 = \mathrm{p}K_1 - \mathrm{pI}$. Solve this for pI.
:::
:::

::: example ex:ami-glycine-pi (The zero of glycine)
What is the isoelectric point of glycine?

*Solution.* $(2.35 + 9.78)/2 = 6.065$, which the table gives as 6.06.

*Check.* Another table has 2.34 and 9.60, and it gives 5.97 [@nkuaminoacids2026]. Which of the two is right? Both sets were measured with care, at a different amount of salt or in another year. A pI is good to about 0.1, and a page that prints 6.065 as a fact says too much. It matters less than you may think. Between pH 5 and pH 7 the charge of glycine stays below 0.003 in size.
:::

With three groups there is a short way too. Look for the form *without* a charge, and take the two values on its two sides.

::: example ex:ami-asp-lys (Three groups)
Find the pI of free aspartic acid (1.88, 3.65, 9.60) and of free lysine (2.18, 8.95, 10.53).

*Solution.* *Aspartic acid.* At pH 1 it has one plus and no minus. The first proton leaves with 1.88, and then the molecule has one plus and one minus: this is the form without a charge. The next proton leaves with 3.65. So $\mathrm{pI} = (1.88 + 3.65)/2 = 2.77$.

*Lysine.* It begins with two plus charges. The first proton (2.18) brings it to $+1$ and the second (8.95) to zero. The third leaves with 10.53, so $\mathrm{pI} = (8.95 + 10.53)/2 = 9.74$.

*Check.* The group that we left out must not matter. At pH 2.77 the amino group of aspartic acid has lost only one proton in seven million. So the rule for two groups holds.
:::

The rule of "two neighbours" also works for our little chain. Around zero the two groups that change are His (6.54) and the amino end (8.00), and their mean is 7.27. That is the point where the curve of @fig:ami-charge crosses.

::: figure fig:ami-builder {fig=b1-03-peptide-builder width=1 interactive=peptide-builder}
Three chains and their curves. In the reader you choose three side chains and see the curve and its zero. In print, @fig:ami-charge shows one curve with its numbers.
:::

## Between two plates {#sec:ami-two-plates}

How do you *see* a charge that no eye can see? Put the molecules on a wet strip of paper between two plates with opposite charges. A positive molecule moves to the minus plate, a negative one to the plus plate, and one at its pI stays where it is (@fig:ami-plates). With one pH you can take a mixture apart. Chapter 13 makes a tool of it.

::: figure fig:ami-plates {fig=b1-03-between-two-plates width=1}
Aspartic acid, glycine and lysine between two plates at three pH values. Each pH is the pI of one of them, and this one stays. The number is the mean charge. How far each one goes is drawn in proportion to its charge.
:::

At pH 6.06 a mixture of the three comes apart in three directions: aspartate with $-1.0$ goes to the plus plate, glycine stays, and lysine with $+1.0$ goes to the minus plate. At pH 9.74 lysine stands still, and glycine moves with a mean charge of $-0.48$. The same three molecules, another pH, another order.

## Why milk curdles {#sec:ami-milk}

Now to the kitchen. Vinegar in milk makes white lumps. What has happened?

Milk has about 32 g of protein in each litre, and four fifths of it are *caseins* [@wikipediamilk2026; @wikipediacasein2026]. They swim in it as small balls, and milk is white because of them. The pH of milk is about 6.7, and the pI of casein is 4.6. So in milk the pH is two units above the pI, and each ball is negative. Two balls that come near each other push each other away.

Vinegar brings the pH down. The $\ce{COO-}$ groups take protons, the minus charges go, and near pH 4.6 as many plus as minus charges are left. Nothing pushes any more. The balls touch, oily places find each other, and they stay together (@fig:ami-sticks). You see the lumps, the *curd*.

::: figure fig:ami-sticks {fig=b1-03-less-soluble-at-zero width=1}
The same twelve balls of protein at three pH values. With many charges of one sign they stay apart. At the isoelectric point the plus and minus charges are equal, and the balls clump. A drawing of the idea, not to scale.
:::

This is a general rule. *A protein dissolves worst at its isoelectric point.* It is a rule for the surface of the molecule. It is not a law, and some proteins stay in solution even there, because their surface holds enough water.

::: example ex:ami-casein (How much can fall out?)
How much casein is in 200 mL of milk? How much vinegar does this casein need?

*Solution.* Four fifths of 32 g/L are 26 g/L, so 0.200 L hold $26 \times 0.200 = 5.2$ g.

For the vinegar, count charges. From their sequences the two most common caseins have a mean charge of $-10$ and $-6$ at pH 6.7. (Groups with phosphate, which they also carry, make it more negative.) Take $-10$ and 24,000 g/mol. Then 5.2 g are 0.22 mmol, and they need about 2.2 mmol of protons.

Vinegar with 50 g of acetic acid in a litre has 0.83 mol/L, so one small spoon of 5 mL holds 4.2 mmol. At pH 4.6 only 41 percent of it has given its proton away, that is 1.7 mmol.

*Check.* So the casein needs more than *one* small spoon. Milk also has phosphate and citrate, which take protons too, so expect several. You can count them in @lab:ami-casein.
:::

## Back to the two lists {#sec:ami-two-lists}

You can now read @fig:ami-opening like a chemist. The first list is *silk*, the heavy chain of the fibroin of the silkworm. Its list has 5263 letters. Glycine is 46 percent, alanine 30 percent and serine 12 percent of them [@uniprotfibroin2026]. These are the three smallest of the twenty. With so little in the way, chains can lie close together, sheet on sheet, as you will see in Chapter 4. And only 81 of the 5263 carry a charge at pH 7, which is 1.5 percent. Water finds little to hold.

The second list is *lysozyme*. It has 17 positive side chains and 9 negative ones among 129 parts. That is one in five, thirteen times as many as in silk, and most of them are on its surface, where the water is. It also has large oily parts, and they hold its inside together. So one of them is a rope and the other is a body with a wet outside and an oily inside. The parts are the same, and the *list* makes the difference.

One warning at the end. The numbers for a chain are for a group that is *surrounded by water*. In a folded protein a group can have an oily neighbour or a charge beside it, and its $\mathrm{p}K_\mathrm{a}$ can move by some units. One unit is 5.7 kJ/mol at 25 °C, about as much as a weak hydrogen bond. So a neighbour can do it, and enzymes make use of it (Chapter 7).

::: check chk:charge-and-ph
1. In @fig:ami-check-field each row has a molecule, its pI, a pH and an arrow. In which row does the arrow point the wrong way?
2. A chain has the amino end, the acid end, two Asp and one Lys. What is its charge at pH 1 and at pH 13?
3. A protein has a pI of 5.0. Is it positive or negative in blood with pH 7.4?
4. Why is the amino end of a chain at 8.00, while free glycine has 9.78? Think of the neighbour that the end of a chain does not have.
:::

::: figure fig:ami-check-field {fig=b1-03-check-charge-and-field width=1}
For check question 1. Four molecules between two plates.
:::
