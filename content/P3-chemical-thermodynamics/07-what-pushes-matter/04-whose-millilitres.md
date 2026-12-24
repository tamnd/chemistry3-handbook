---
title: Whose millilitres?
---

Back to the litre that was only 965 mL. We asked whose room was lost. The last three sections have built the tool for it, and it was made for energy. It works for volume without a change.

The volume is a state function, and it doubles when the system doubles. That was all we used about $G$ in @sec:pot-plain-sum. So the volume must have a slope with each amount, and it must be a plain sum of amounts times slopes.

## The room that one mole takes {#sec:pot-room-of-a-mole}

::: definition def:pot-partial-molar (Partial molar quantity) {lean="none: a definition, with nothing to prove"}
Let $Z$ be a quantity that doubles when the system doubles, as the volume, the enthalpy or the Gibbs energy. The **partial molar quantity** of a substance B is the slope of $Z$ with the amount of B, while the temperature, the pressure and all other amounts stay the same:
$$ Z_\mathrm{B} = \left(\frac{\partial Z}{\partial n_\mathrm{B}}\right)_{T,\,p,\,\text{other } n}. $$ {#eq:pot-partial}
:::

The chemical potential is one of this family: it is the partial molar Gibbs energy. The *partial molar volume* $V_\mathrm{B}$ says how much the volume of a large lake of mixture grows when one more mole of B goes in. Put $V$ in the place of $G$ in @der:pot-plain-sum, and each step stays right:
$$ V = n_\mathrm{A}V_\mathrm{A} + n_\mathrm{B}V_\mathrm{B}. $$ {#eq:pot-volume-sum}
This is the answer to "whose". The first term is the room of the water and the second is the room of the alcohol, both *in this mixture*. The two rooms fill the glass and nothing is left over.

There is even a tie between the family members. A second derivative does not care about its order (@thm:var-schwarz in volume F1). So
$$ \left(\frac{\partial\mu_\mathrm{B}}{\partial p}\right)_{T,n} = \frac{\partial}{\partial p}\frac{\partial G}{\partial n_\mathrm{B}} = \frac{\partial}{\partial n_\mathrm{B}}\frac{\partial G}{\partial p} = \left(\frac{\partial V}{\partial n_\mathrm{B}}\right)_{T,p} = V_\mathrm{B}. $$ {#eq:pot-mu-and-volume}
In a mixture the partial molar volume says how fast the price of B rises when you squeeze. For a pure substance this is @eq:pot-dmu-dp again.

## A ruler on a curve {#sec:pot-tangent}

How do you find $V_\mathrm{B}$? You could add a drop of alcohol to a large pool and read the level. With the table of 1913 you need no pool. Take each row, compute the amounts in 100 g, and divide the volume by the total amount. The result is the volume of one mole of mixture, $V_\mathrm{m} = V/(n_\mathrm{A}+n_\mathrm{B})$. @fig:pot-volume-of-mixtures-1913 has it for all 101 rows.

::: figure fig:pot-volume-of-mixtures-1913 {fig=p3-07-volume-of-mixtures-1913 width=1}
Above, the volume of one mole of a mixture of water and alcohol at 20 °C against the mole fraction of alcohol, computed from the densities of 1913 [@osborne1913, pages 424 and 425]. The straight line joins the pure liquids. Below, the distance from this line, enlarged. All mixtures lie under it.
:::

The points sag below the straight line, by at most 1.1 cm³ for each mole of mixture, where the mole fraction is about 0.4. This curve has both answers in it. Divide @eq:pot-volume-sum by the total amount:
$$ V_\mathrm{m} = x_\mathrm{A}V_\mathrm{A} + x_\mathrm{B}V_\mathrm{B}. $$ {#eq:pot-molar-volume-sum}
And now the ruler of @fig:pot-tangent-two-amounts. Lay it on the curve at the composition that you care about, so that it touches the curve and does not cross it. Read it at the two edges of the picture.

::: figure fig:pot-tangent-two-amounts {fig=p3-07-tangent-two-amounts width=1 interactive=tangent-two-amounts}
The tangent rule. The ruler touches the curve at one composition. Where it meets the left edge you read $V_\mathrm{A}$, and where it meets the right edge you read $V_\mathrm{B}$, both for that composition. The curve is drawn with a sag eight times too large, so that you can see it, and the numbers beside it are the true ones.
:::

Here is the reason. A tangent is a straight line with the slope $\mathrm{d}V_\mathrm{m}/\mathrm{d}x_\mathrm{B}$. From the point $x_\mathrm{B}$ to the right edge it has the way $1 - x_\mathrm{B}$ to go, and to the left edge the way $x_\mathrm{B}$. So the two readings are
$$ V_\mathrm{B} = V_\mathrm{m} + (1 - x_\mathrm{B})\,\frac{\mathrm{d}V_\mathrm{m}}{\mathrm{d}x_\mathrm{B}}, \qquad V_\mathrm{A} = V_\mathrm{m} - x_\mathrm{B}\,\frac{\mathrm{d}V_\mathrm{m}}{\mathrm{d}x_\mathrm{B}}. $$ {#eq:pot-tangent}
That these readings are the slopes of @def:pot-partial-molar takes one page of careful derivatives. You do it in @exr:pot-tangent-rule, and the solution has each step. There is also a quick check that costs nothing: put both into @eq:pot-molar-volume-sum, and the terms with the slope cancel.

::: example ex:pot-alcohol-and-water (The missing 35 millilitres)
The system is the mixture of 500 mL of water and 500 mL of alcohol at 20 °C, 27.71 mol and 8.57 mol. The border is closed. Whose room is smaller now?

The mole fraction of alcohol is $8.57/36.28 = 0.236$. Take two rows of the table near this point, 40 and 48 percent. The one has $x_\mathrm{B} = 0.2068$ and $V_\mathrm{m} = \qty{25.467}{cm^3/mol}$, the other 0.2652 and 27.723. The slope between them is
$$ \frac{\qty{27.723}{} - \qty{25.467}{}}{\qty{0.2652}{} - \qty{0.2068}{}} = \qty{38.6}{cm^3/mol}. $$
Halfway, at 0.2360, the chord has the height 26.595. With @eq:pot-tangent
$$ V_\mathrm{B} = \qty{26.595}{} + \qty{0.764}{} \times \qty{38.6}{} = \qty{56.1}{cm^3/mol}, \qquad V_\mathrm{A} = \qty{26.595}{} - \qty{0.236}{} \times \qty{38.6}{} = \qty{17.5}{cm^3/mol}. $$
The pure liquids have 58.36 and 18.05 cm³/mol. So each mole of alcohol takes 2.3 cm³ less room than it did, and each mole of water about 0.6 cm³ less. Multiply by the amounts. The alcohol lost $8.57 \times 2.28 = \qty{19}{mL}$ and the water lost $27.71 \times 0.57 = \qty{16}{mL}$.

*Second way.* The sum of the rooms must be the volume that the density gives. The amounts times the rooms are $8.567 \times 56.10 + 27.706 \times 17.47 = \qty{964.7}{mL}$, and the density of the mixture gives $893.8/0.92652 = \qty{964.7}{mL}$.
:::

So both lost room, and nearly the same amount. For each mole the alcohol lost more, but there is three times as much water.

## The place where alcohol is smallest {#sec:pot-minimum}

Move the ruler along the curve and note both readings each time. @fig:pot-two-partial-volumes shows what comes out. For most of the way the picture is calm. At the left edge something odd happens: the room of the alcohol first shrinks and then grows.

::: figure fig:pot-two-partial-volumes {fig=p3-07-two-partial-volumes width=1}
The two partial molar volumes in mixtures of alcohol and water at 20 °C, found with tangents from the table of 1913. Each has its own scale. The dashed lines are the pure liquids. The small rise of the water stands above the hollow of the alcohol.
:::

::: example ex:pot-minimum (Alcohol in much water)
How much room does a mole of alcohol take in water that has next to no alcohol in it, and how much where the hollow is lowest? The system is a large pool of mixture at 20 °C, and one mole of alcohol crosses its border.

*Nearly pure water.* The rows for 0 and 2 percent have $x_\mathrm{B} = 0$ and 0.00792, with $V_\mathrm{m} = 18.047$ and $\qty{18.337}{cm^3/mol}$. The slope is $0.290/0.00792 = \qty{36.7}{cm^3/mol}$, and the chord halfway has 18.192:
$$ V_\mathrm{B} = \qty{18.192}{} + \qty{0.996}{} \times \qty{36.7}{} = \qty{54.7}{cm^3/mol}. $$
*In the hollow.* The rows for 10 and 20 percent have 0.0416 and 0.0891, with 19.537 and $\qty{21.177}{cm^3/mol}$. The slope is $\qty{34.6}{cm^3/mol}$, halfway the height is 20.357 and $x_\mathrm{B}$ is 0.065:
$$ V_\mathrm{B} = \qty{20.357}{} + \qty{0.935}{} \times \qty{34.6}{} = \qty{52.7}{cm^3/mol}. $$
Pure alcohol takes 58.4 cm³. So a mole of alcohol in such a mixture has nearly 6 cm³ less than at home. At the same place the water has $20.357 - 0.065 \times 34.6 = \qty{18.1}{cm^3/mol}$, a little *more* than at home.
:::

Why should molecules fit better together with a neighbour of another kind? The usual picture is a net. Water molecules hold each other at certain angles, so there are gaps between them, and a small part of another molecule can sit in a gap (@fig:pot-why-they-fit). This is a guess that fits the numbers. It is not something that a density can show. A volume says how much room there is, and it says nothing about who sits where.

::: figure fig:pot-why-they-fit {fig=p3-07-why-they-fit width=1}
A picture for the loss of room, and only a picture. On the left a net with gaps. On the right the end of an alcohol molecule sits in a gap. The numbers of this section would be the same if the picture were wrong.
:::

Can a partial volume be negative? Nothing in @eq:pot-partial forbids it. In 2025 a group measured the densities of thin solutions of sixteen salts with great care. For fifteen of them the volume was positive. One mole of table salt adds 16.4 mL to a large pool of water at 25 °C. The sixteenth, magnesium sulfate, gave −4.7 mL: put it into the pool, and the level *sinks* [@onuk2025]. @fig:pot-salt-that-shrinks-water shows three of the sixteen. The usual explanation is that a small ion with two charges pulls the water around it so close that the water loses more room than the salt takes.

::: figure fig:pot-salt-that-shrinks-water {fig=p3-07-salt-that-shrinks-water width=1}
What one mole of a salt adds to the volume of a large amount of water at 25 °C, from measurements of 2025 [@onuk2025]. The bar of magnesium sulfate goes down.
:::

## Two curves that hold hands {#sec:pot-gibbs-duhem}

Look once more at @fig:pot-two-partial-volumes. Where the alcohol goes down, the water goes up. Where the alcohol hardly moves, the water falls fast. Is this chance? The next lines say no, and they hold for each quantity that is a plain sum.

::: derivation der:pot-gibbs-duhem (The law of Gibbs and Duhem)
The plain sum is $G = \sum_\mathrm{B} n_\mathrm{B}\mu_\mathrm{B}$. Change the state a little, in any way. Both factors can change, so by the product rule
$$ \mathrm{d}G = \sum_\mathrm{B}\mu_\mathrm{B}\,\mathrm{d}n_\mathrm{B} + \sum_\mathrm{B}n_\mathrm{B}\,\mathrm{d}\mu_\mathrm{B}. $$
The same small change is @eq:pot-dg:
$$ \mathrm{d}G = -S\,\mathrm{d}T + V\,\mathrm{d}p + \sum_\mathrm{B}\mu_\mathrm{B}\,\mathrm{d}n_\mathrm{B}. $$
Subtract the second line from the first. On the left stands zero, and the sums with $\mathrm{d}n_\mathrm{B}$ cancel:
$$ S\,\mathrm{d}T - V\,\mathrm{d}p + \sum_\mathrm{B}n_\mathrm{B}\,\mathrm{d}\mu_\mathrm{B} = 0. $$ {#eq:pot-gibbs-duhem}
At constant temperature and pressure two substances are left with
$$ n_\mathrm{A}\,\mathrm{d}\mu_\mathrm{A} + n_\mathrm{B}\,\mathrm{d}\mu_\mathrm{B} = 0. $$
For the volume the steps are the same with $V_\mathrm{B}$ in the place of $\mu_\mathrm{B}$. At constant $T$ and $p$, $\mathrm{d}V = \sum V_\mathrm{B}\,\mathrm{d}n_\mathrm{B}$, and so $n_\mathrm{A}\,\mathrm{d}V_\mathrm{A} + n_\mathrm{B}\,\mathrm{d}V_\mathrm{B} = 0$.
:::

::: lean der:pot-gibbs-duhem
**A computer checked this.** Lean checked @eq:pot-gibbs-duhem for any number of substances. Temperature, pressure and all amounts may change at the same time. It used the plain sum and @eq:pot-dg, and nothing else about the substances.
:::

In words: at constant temperature and pressure the prices in a mixture cannot all move as they please. If one goes up, another must go down, and the substance that there is less of has to move further. Each $\mathrm{d}\mu$ is weighted with the amount.

Try it on the volumes. From 40 to 50 percent by weight, $V_\mathrm{B}$ rises from 55.68 to 56.53 and $V_\mathrm{A}$ falls from 17.59 to 17.32 cm³/mol. The mean mole fractions are 0.756 for water and 0.244 for alcohol:
$$ \qty{0.756}{} \times (\qty{-0.27}{}) + \qty{0.244}{} \times \qty{0.85}{} = -\qty{0.204}{} + \qty{0.207}{} = \qty{0.003}{}. $$
That is zero within the last digit. @fig:pot-one-up-one-down has this sum for the whole table.

::: figure fig:pot-one-up-one-down {fig=p3-07-one-up-one-down width=1}
The slopes of the two partial volumes with the mole fraction, each multiplied by its own mole fraction, from the table of 1913. One is the mirror image of the other, and their sum is zero.
:::

The law has a practical use, and it is a strict one. Somebody measures $\mu$ of the water over many solutions, which can be done with the vapour. Then the $\mu$ of the salt follows, although no salt ever evaporated. And if somebody measures both and the two do not fit together, there is an error in the work (@fig:pot-gibbs-duhem-as-check).

::: figure fig:pot-gibbs-duhem-as-check {fig=p3-07-gibbs-duhem-as-check width=1}
Two columns of a table are measured in two different ways. The law of Gibbs and Duhem ties them together. A mistake in one of them shows.
:::

::: check chk:whose-millilitres
1. @fig:pot-check-tangent shows the volume of one mole of a mixture of two liquids, with a ruler on it. Read $V_\mathrm{A}$ and $V_\mathrm{B}$ at the point where the ruler touches. How large are the volumes of the pure liquids?
2. In the same figure, is there a place where $V_\mathrm{A}$ and $V_\mathrm{B}$ are equal? Where would you lay the ruler?
3. Magnesium sulfate has a partial molar volume of −4.7 cm³/mol in thin solution. Does the salt itself have a negative volume?
4. In a mixture with 9 mol of water for each mole of alcohol, $\mu$ of the water falls by 10 J/mol when a little alcohol is added. By how much does $\mu$ of the alcohol rise?
:::

::: figure fig:pot-check-tangent {fig=p3-07-check-tangent width=0.85}
For questions 1 and 2. The volume of one mole of a mixture of two liquids, with a tangent.
:::
