---
title: The Shares
---

You dip a strip of indicator paper into an open glass of lemonade with some baking soda in it, and the scale beside it says pH 5. From now on this glass is a sample and not a drink. How much citric acid is in the glass? The strip cannot tell you. But ask another question, and it knows nearly everything. Of 100 citric acid molecules in this glass, how many still have all three protons, how many have two, how many one, and how many none?

You do not need the concentration for that. You need the pH, three constants from a table, and the fact that 100 is 100.

## A ladder of four terms {#sec:spc-ladder}

Take the first two forms. The equilibrium between them has a constant, as in @def:pro-ka:
$$ K_1 = \frac{h\,[\mathrm{H_2Cit^-}]}{[\mathrm{H_3Cit}]}, \qquad\text{so}\qquad \frac{[\mathrm{H_2Cit^-}]}{[\mathrm{H_3Cit}]} = \frac{K_1}{h}. $$ {#eq:spc-first-step}
Here $h$ is the concentration of $\ce{H3O+}$ divided by 1 mol/L, as in Volume P2. Read the right half aloud: the number of neighbours that have lost one proton more is $K_1/h$ times as large. The second constant ties the second form to the third in the same way, and the third constant ties the third to the last. So the four forms stand on a ladder. You climb a rung when you multiply by $K/h$ (@fig:spc-ladder).

::: figure fig:spc-ladder {fig=a1-04-ladder-of-terms width=1}
From one form to the next you multiply by the constant between them, divided by $h$. The numbers are for pH 5. Start with one molecule of the first form, and the ladder gives the rest.
:::

It does not matter that you do not know how many molecules of the first form there are. Say that there is one, and count the others against it. In the end you divide by the total. This is what a cook does who writes "one part vinegar, three parts oil".

::: derivation der:spc-shares (The share of each form)
Set the first form to 1. The rungs of the ladder give the four terms
$$ 1, \qquad \frac{K_1}{h}, \qquad \frac{K_1K_2}{h^2}, \qquad \frac{K_1K_2K_3}{h^3}. $$ {#eq:spc-terms}
Call their sum $D$. No molecule of the acid is anywhere else, so $D$ stands for all of them. The share of a form is its own term divided by $D$:
$$ \alpha_0 = \frac{1}{D}, \quad \alpha_1 = \frac{K_1/h}{D}, \quad \alpha_2 = \frac{K_1K_2/h^2}{D}, \quad \alpha_3 = \frac{K_1K_2K_3/h^3}{D}. $$ {#eq:spc-shares}
The small number at $\alpha$ counts the protons that are gone. An acid with one proton has two terms, one with two protons has three, and an acid with six, which you meet in Chapter 7, has seven.
:::

::: lean der:spc-shares
**A computer checked this.** Lean checked this for an acid with any number of protons and at any pH. The shares add up to 1, and each form is $K/h$ times as common as its neighbour with one proton more. That no molecule of the acid is anywhere else went in as it is.
:::

::: law law:spc-shares-add-to-one (The shares add to one) {evidence=xp:eqp-sealed-vessel lean="none: a rule of bookkeeping; its content is that no molecule of the acid is lost"}
If $c_\mathrm{T}$ is all of the acid in a litre, in whatever form, then the form that has lost $i$ protons has the concentration $\alpha_i\,c_\mathrm{T}$, and
$$ \alpha_0 + \alpha_1 + \alpha_2 + \dots = 1. $$ {#eq:spc-sum-one}
The shares depend on the pH and on the constants. They do not depend on $c_\mathrm{T}$.
:::

The last sentence is easy to read over, and it is the most useful one. A drop of the drink and a bathtub of syrup have the same four shares if they have the same pH. Whoever knows the pH has the shares, and whoever needs the concentrations multiplies by $c_\mathrm{T}$.

::: example ex:spc-shares-at-ph-5 (Four shares at pH 5)
The constants of citric acid at 25 °C are $\mathrm{p}K_1 = 3.128$, $\mathrm{p}K_2 = 4.761$ and $\mathrm{p}K_3 = 6.396$ [@harveyacpka2026]. The pH is 5, so $h = 10^{-5}$.

*The rungs.* $K_1/h = 10^{5 - 3.128} = 74.5$. In the same way $K_2/h = 10^{0.239} = 1.73$ and $K_3/h = 10^{-1.396} = 0.0402$.

*The terms.* $1$, then $74.5$, then $74.5 \times 1.73 = 129$, then $129 \times 0.0402 = 5.19$. The sum is $D = 209.8$.

*The shares.* $1/209.8 = 0.005$, $74.5/209.8 = 0.355$, $129.1/209.8 = 0.616$ and $5.19/209.8 = 0.025$.

In a hundred molecules, 62 have one proton left to give, 35 or 36 have two, two or three have none, and you need two hundred molecules to find one that is still whole. The four shares add to 1.001, because each was rounded.
:::

If you chose the form with one proton at the start of the chapter, you were right. If you chose the whole molecule, you are in the best company: the label says "citric acid", and at pH 5 only one molecule in 210 still deserves the formula on the label.

Look at the exponents once more. You never needed $10^{-3.128}$. The rung is ten to the power of a difference, $\mathrm{pH} - \mathrm{p}K$. At pH = p$K$ it is 1, and the two neighbours are equal. One unit higher it is 10, one unit lower 0.1.

## Four curves with a pencil {#sec:spc-four-curves}

Do the same sum for eight values of the pH, and you have a table that you can draw (@fig:spc-shares-table). It takes a quarter of an hour. Do two of the rows yourself, for example pH 3 and pH 6. The curves of @fig:spc-citric-shares make more sense afterwards.

::: figure fig:spc-shares-table {fig=a1-04-shares-in-a-table width=1}
The four shares of citric acid in percent, one row for each pH. The darker a field, the larger the share. The row for pH 5 is the example above.
:::

::: figure fig:spc-citric-shares {fig=a1-04-citric-shares width=1}
The shares of the four forms of citric acid against the pH. Neighbours cross where the pH equals the constant between them, at 3.13, 4.76 and 6.40. The dots are the rows of @fig:spc-shares-table.
:::

What does @fig:spc-citric-shares say? Follow one curve at a time. The whole molecule only goes down. The last ion only goes up. The two in the middle rise and fall again, because they are made from one side and used up on the other.

Now look at the tops of the two hills. Neither reaches 100. The form $\mathrm{H_2Cit^-}$ is at its best near pH 3.9, half way between the two constants beside it, and even there it is only 77 percent of the acid. There is no pH at which a glass holds this ion and no other form. A chemist who writes "a solution of dihydrogen citrate" is speaking of what came out of the bottle, and not of the crowd in the glass.

In @fig:spc-slider the crowd turns over under your hand.

::: figure fig:spc-slider {fig=a1-04-ph-slider-crowd interactive=ph-slider-crowd width=1}
A hundred molecules of citric acid at the pH of your choice. In print you see pH 3, 5 and 7. In the web edition you move the pH and choose the acid.
:::

::: check chk:spc-rungs
1. At which pH are $\mathrm{HCit^{2-}}$ and $\mathrm{Cit^{3-}}$ equally common? How many times more common is the last form one unit above this pH?
2. Two glasses have pH 4. One has 0.5 g of citric acid in a litre, the other 50 g. In which is the share of $\mathrm{H_2Cit^-}$ larger?
3. Someone computes the shares of an acid at pH 6 and finds 0.12, 0.55 and 0.43. Without knowing the acid, what can you say?
:::

## Constants far apart, constants close together {#sec:spc-far-near}

Phosphoric acid has three protons too. But its constants are 2.15, 7.20 and 12.35, about five units from one to the next [@harveyacpka2026]. In citric acid they are 1.6 units apart. @fig:spc-far-near has both on one scale.

::: figure fig:spc-far-near {fig=a1-04-far-and-near-constants width=1}
Above, phosphoric acid: three steps with wide plains between them. Below, citric acid: each step begins before the last one has ended. The brackets show where a form is more than 90 percent of the acid.
:::

On the plains of phosphoric acid one form has the glass nearly to itself. At pH 4.7 the ion $\ce{H2PO4-}$ is 99.4 percent of all phosphate. So "a solution of dihydrogen phosphate" is an honest name there. You may also treat such an acid as three acids with one proton each, and do one at a time. With citric acid this is wrong at nearly every pH that a kitchen knows. Volume F1 showed what it means for a titration: three acid groups and one step (@sec:num-three-protons).

Why does one molecule keep its protons so far apart, and the other does not? In phosphoric acid all the acid OH groups sit on one phosphorus atom. When a proton leaves, the charge stays close by, and it holds the next proton strongly. In citric acid the three groups sit on different carbon atoms, and a charge on one of them is felt less by the others.

::: example ex:spc-cola (Which phosphate is in a cola?)
A cola gets its sour taste mainly from phosphoric acid. Take one with pH 2.5. Only the first constant is near, so two forms are enough. The rung is $10^{2.5 - 2.148} = 2.25$. The shares are $1/3.25 = 31$ percent of $\ce{H3PO4}$ and $2.25/3.25 = 69$ percent of $\ce{H2PO4-}$. The next rung is $10^{2.5 - 7.199} = 0.00002$, so there is practically no $\ce{HPO4^2-}$.

The list on the bottle says "phosphoric acid". Two of three particles are an ion with one charge.
:::

## The mean charge {#sec:spc-mean-charge}

Four shares are four numbers. In the next section one number is enough, and you know it from Volume F1.

::: definition def:spc-mean-charge (Mean charge) {lean="none: a definition, with nothing to prove"}
The **mean charge** $\bar{z}$ of an acid is the mean number of protons that one of its molecules has given away:
$$ \bar{z} = 0\cdot\alpha_0 + 1\cdot\alpha_1 + 2\cdot\alpha_2 + 3\cdot\alpha_3 + \dots $$ {#eq:spc-mean-charge}
If the form with all its protons has no charge, then $-\bar{z}$ is the mean charge of a particle, in units of the charge of a proton.
:::

For pH 5 the four shares give $\bar{z} = 0.355 + 2 \times 0.6155 + 3 \times 0.0247 = 1.66$. No molecule has 1.66 charges. The number is a mean, like 1.7 children in a family. But a litre with $c_\mathrm{T} = 0.050$ mol of citric acid carries $1.66 \times 0.050 = 0.083$ mol of minus charge on the acid, and this is a real amount of charge.

Some acids begin with a charge. The ammonium ion $\ce{NH4+}$ has charge +1 when it has all its protons. Then the mean charge of the particle is $1 - \bar{z}$. So write down first what the full form carries, and take away $\bar{z}$. Over the whole pH range the mean charge makes a curve that you can read like a stair (@fig:spc-stairs).

::: figure fig:spc-stairs {fig=a1-04-mean-charge-stairs width=1}
The mean charge against the pH. Phosphoric acid climbs stairs, and you can stand on each. Citric acid climbs a ramp. Both end at 3.
:::

@fig:spc-stairs shows the same difference as before, now in one line for each acid. A flat piece means that the acid holds its protons while the pH moves. A steep piece means that it gives protons away as soon as somebody asks for them. In Chapter 5 you will see these curves again, turned on their side.

::: example ex:spc-blood (The same spoon in blood)
Blood has a pH of 7.4. For citric acid the rungs are $10^{4.272} = 18{,}700$, $10^{2.639} = 436$ and $10^{1.004} = 10.1$. The first two forms are gone, and the last two stand as 1 to 10.1. So 9 percent have one proton left, and 91 percent have none. The mean charge is $2 \times 0.09 + 3 \times 0.91 = 2.91$.

The word on the label names a molecule without a charge. In blood there is one such molecule in 90 million.
:::

Check the last sentence, because it looks like a slip of the pen. The three rungs multiplied give $18{,}700 \times 436 \times 10.1 = 8.2 \times 10^{7}$, so for each whole molecule there are 82 million of the last form and 8 million of the one before. It is right.

There is a small print to these numbers. The constants are for water with hardly any ions in it. Lemon juice, cola and blood are full of ions, and a crowd of ions pulls the protons off a little earlier. Volume F1 therefore used 2.96, 4.38 and 5.68 for water with some salt. This volume starts from the values for thin solutions, and Chapter 6 computes the shift. In real blood the last form has even more than 91 percent.

::: check chk:spc-read-shares
@fig:spc-check-shares is a diagram without names.

1. How many protons can the acid give away? How do you see it?
2. Read its constants.
3. At which pH is its mean charge 1.0, and at which 1.5?
4. Which one is it: tartaric acid (3.04 and 4.37), phthalic acid (2.95 and 5.41) or carbon dioxide in water (6.35 and 10.33)?
:::

::: figure fig:spc-check-shares {fig=a1-04-check-read-shares width=1}
For the check. The shares of the forms of one acid.
:::

You now have all four shares, as soon as somebody tells you the pH. But who tells you the pH? So far a strip of paper did. In the next section the acid itself does it.
