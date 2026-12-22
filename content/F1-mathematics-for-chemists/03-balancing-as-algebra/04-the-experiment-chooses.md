---
title: The experiment chooses
---

Back to the chemist with her violet flask and her four equations. The table leaves two numbers free, and it is right to do so: all these equations keep all the atoms. What else can she ask, and whom?

## What two answers differ by {#sec:bal-difference}

Start with something that looks like play. Take the second equation of @fig:bal-four-equations and subtract the first, substance by substance:

| | $\ce{KMnO4}$ | $\ce{H2O2}$ | $\ce{H2SO4}$ | $\ce{K2SO4}$ | $\ce{MnSO4}$ | $\ce{O2}$ | $\ce{H2O}$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| second | −2 | −3 | −3 | 1 | 2 | 4 | 6 |
| first | −2 | −1 | −3 | 1 | 2 | 3 | 4 |
| difference | 0 | −2 | 0 | 0 | 0 | 1 | 2 |

The potassium, the manganese and the sulfur are gone. What is left is a reaction on its own (@fig:bal-what-differs):

$$ \ce{2H2O2 -> O2 + 2H2O}. $$

::: figure fig:bal-what-differs {fig=f1-03-what-differs width=1}
The three substances whose numbers are not the same in the first and in the second equation. In the frames stands what the second one has more: two $\ce{H2O2}$ in, one $\ce{O2}$ and two $\ce{H2O}$ out.
:::

Hydrogen peroxide does this in its own bottle, without any permanganate. It falls apart into oxygen and water, slowly in the dark and fast with a catalyst. The third equation minus the second gives the same, and so does the fourth minus the third (@fig:bal-family).

::: figure fig:bal-family {fig=f1-03-family width=0.95}
The answers for two $\ce{KMnO4}$, with the peroxide to the right and the oxygen gas upwards. All of them lie on one line. From each of the four points of the opening to the next it is one step of $\ce{2H2O2 -> O2 + 2H2O}$.
:::

This is no accident. If two columns both give zero in the table, their difference gives $0 - 0 = 0$, so it is balanced too. The two free numbers of the last section now have a face. One counts how often the permanganate reacts. The other counts how often peroxide falls apart beside it, without the help of any permanganate.

::: derivation der:bal-permanganate (All equations of the violet flask)
Let $s$ be the number of $\ce{K2SO4}$ and $h$ the number of $\ce{H2O2}$ that go in. We follow the elements one by one, and each needs one line.

Potassium: each $\ce{K2SO4}$ needs two $\ce{KMnO4}$, so $2s$ of them go in. Manganese: they give $2s$ of $\ce{MnSO4}$. Sulfur: the products hold $s + 2s = 3s$ sulfur atoms, so $3s$ of $\ce{H2SO4}$ go in.

Hydrogen: $2h$ atoms come with the peroxide and $6s$ with the acid. Water takes them in twos, so there are $h + 3s$ of $\ce{H2O}$.

Oxygen: $8s$ atoms come with the permanganate, $2h$ with the peroxide, $12s$ with the acid. The sulfates take $4s + 8s$ and the water takes $h + 3s$. What is left over is the gas:
$$ 8s + 2h + 12s - 12s - (h + 3s) = 5s + h. $$
Two atoms make one $\ce{O2}$, so there are $\tfrac12(5s + h)$ of them. The whole column, in the order of the table above, is
$$ \nu = s\,(-2,\ 0,\ -3,\ 1,\ 2,\ \tfrac52,\ 3) + h\,(0,\ -1,\ 0,\ 0,\ 0,\ \tfrac12,\ 1). $$ {#eq:bal-permanganate}
With $s = 1$ and $h = 1, 3, 5, 7$ you get the four equations of the opening. Every other balanced equation has its own $s$ and $h$.
:::

@eq:bal-permanganate has two parts, and each is a reaction. The second part is the peroxide on its own. The first part has no peroxide in it: permanganate and acid make oxygen from the atoms of the permanganate. The table allows any mixture of the two. Which mixture does the flask make?

## Follow the electrons {#sec:bal-electrons}

Here chemistry has to say something that is not in the table. Two pieces of knowledge are enough.

First: the oxygen gas is made from the peroxide and from nothing else. A molecule $\ce{H2O2}$ has its two oxygen atoms bonded to each other already. It gives up its two hydrogens, and what is left is $\ce{O2}$. Second: the manganese turns from $\ce{MnO4-}$ into $\ce{Mn^2+}$, and the four oxygen atoms go into water.

So we can write two half-reactions, one for each. A half-reaction has electrons in it, and an electron fits into our table with no trouble. It is a particle with no atoms and with the charge $-1$.

::: derivation der:bal-electrons (Five electrons and two)
Write the table for the manganese, with a column for the electron, $\ce{e-}$:

| | $\ce{MnO4-}$ | $\ce{H+}$ | $\ce{e-}$ | $\ce{Mn^2+}$ | $\ce{H2O}$ |
| --- | --- | --- | --- | --- | --- |
| Mn | 1 | 0 | 0 | 1 | 0 |
| O | 4 | 0 | 0 | 0 | 1 |
| H | 0 | 1 | 0 | 0 | 2 |
| charge | −1 | 1 | −1 | 2 | 0 |

Five substances, four rows, and none of them is the sum of others. One number is free. One $\ce{MnO4-}$ gives one $\ce{Mn^2+}$ and, for its four oxygen atoms, four $\ce{H2O}$. These need eight $\ce{H+}$. Last the charge. Let $x$ electrons go in. Then
$$ -1 + 8 - x = 2, \qquad x = 5. $$
The half-reaction of the peroxide is shorter. One $\ce{H2O2}$ gives one $\ce{O2}$ and two $\ce{H+}$. The left side has no charge, so the right side needs two electrons:
$$ \ce{MnO4- + 8H+ + 5e- -> Mn^2+ + 4H2O}, \qquad \ce{H2O2 -> O2 + 2H+ + 2e-}. $$
No electrons are lying about in the flask at the end. Those that the peroxide gives, the manganese must take. With $a$ of the first and $b$ of the second, $5a = 2b$. The smallest whole numbers are $a = 2$ and $b = 5$: ten electrons go over.
:::

::: figure fig:bal-electron-count {fig=f1-03-electron-count width=1}
Five peroxide molecules give two electrons each. Two permanganate ions take five each. Ten are given and ten are taken.
:::

::: lean der:bal-electrons
**A computer checked this.** Lean checked that no electron is left over exactly when the first half-reaction runs $2m$ times and the second one $5m$ times, for a whole number $m$. So two and five are the smallest numbers. It also checked that @eq:bal-permanganate holds every balanced equation of the violet flask. The two half-reactions went in as they are. That the oxygen gas comes from the peroxide is chemistry, and no proof can show it.
:::

So two permanganates use up five peroxides. Add the two half-reactions, twice the first and five times the second. The electrons go out, and ten of the sixteen $\ce{H+}$ go out as well:

$$ \ce{2MnO4- + 5H2O2 + 6H+ -> 2Mn^2+ + 5O2 + 8H2O} $$ {#eq:bal-violet}

This is the third of the four equations, with the potassium and the sulfate left out, because they stay in the water as they are. Many books balance it by these half-reactions [@purdue2013]. Now you know what the half-reactions bring. They are not another way to count the same atoms. They bring a fact, and this fact is about nature and not about numbers: where the oxygen gas comes from.

::: pitfall pit:bal-ghost-electrons (Did the half-reactions prove it?)
No. We put in that $\ce{O2}$ is made from $\ce{H2O2}$. Somebody who thinks that some of the gas comes from the permanganate writes other half-reactions, and gets another equation, and his electrons fit as well. Mathematics can show what follows from an idea. It cannot show that the idea is true.
:::

## Ask the flask {#sec:bal-titration}

Then let us test it. The four equations say different things about something that you can measure: how much permanganate a given amount of peroxide uses up. The violet colour helps. As long as there is peroxide in the flask, each drop of permanganate loses its colour. The first drop that stays pink shows the end. This is a titration.

::: example ex:bal-titration (Four equations, four burette readings)
This is a sum on paper about work in a laboratory. A flask holds \qty{10.0}{mL} of a hydrogen peroxide solution with \qty{0.100}{mol/L}, and sulfuric acid in excess. The burette holds permanganate with \qty{0.0200}{mol/L}. How much permanganate goes in before the pink stays?

The flask holds $10.0 \times 0.100 = \qty{1.00}{mmol}$ of peroxide. If $k$ peroxides go with two permanganates, the burette has to give $2/k$ mmol. The volume is
$$ V = \frac{2/k\ \text{mmol}}{\qty{0.0200}{mmol/mL}} = \frac{100}{k}\ \text{mL}. $$

| Equation | $k$ | Permanganate, mL |
| --- | --- | --- |
| first | 1 | 100 |
| second | 3 | 33.3 |
| third | 5 | 20.0 |
| fourth | 7 | 14.3 |

The readings lie many millilitres apart, and a burette is read to a few hundredths of a millilitre. One titration is enough to tell the four apart (@fig:bal-titration-choice).
:::

::: figure fig:bal-titration-choice {fig=f1-03-titration-choice width=1}
What each of the four equations says about the burette. The amounts are those of the example. Laboratories use the third one, with five peroxides for two permanganates.
:::

Laboratories measure hydrogen peroxide in this way as a routine, with five for two. If the first equation were the true one, every such result would be wrong by a factor of five, and somebody would have noticed.

A real flask can also give a number between the points. The peroxide may fall apart a little on its own, for example because of dust or of a trace of iron. Then more peroxide is used than five for two, and the ratio comes out as 5.1 or 5.3. The table allows this too. That is what the second free number is for.

Now we can draw both free numbers at once. In @fig:bal-plane each point is a balanced equation. How much permanganate goes in is read across, and how much peroxide is read upwards. The table allows every point. The burette measures a ratio, five to two, and a ratio is a straight line through zero. So the experiment picks one line out of the plane. Which point of it you write down is again a matter of taste, and the smallest whole numbers are two and five.

::: figure fig:bal-plane {fig=f1-03-plane-of-answers width=1 interactive=plane-of-answers}
The balanced equations of the violet flask. Open points have half a molecule of $\ce{O2}$. On the green line each $\ce{O2}$ was one $\ce{H2O2}$. The four equations of the opening are marked, and only the third is on the line.
:::

## Reactions add up {#sec:bal-hess}

If columns can be added, then everything that belongs to a column can be added too. The heat of a reaction is such a thing.

::: example ex:bal-hess (A heat that nobody can measure directly)
Carbon burns to carbon monoxide. How much heat comes with one mole of carbon? In the measurement some $\ce{CO2}$ always comes as well. But two other heats are easy to measure, each per mole of the substance that burns:
$$ \ce{C + O2 -> CO2}, \quad \qty{-393.5}{kJ/mol}; \qquad \ce{2CO + O2 -> 2CO2}, \quad \qty{-283.0}{kJ/mol}. $$
Write the columns for one mole, in the order $\ce{C}$, $\ce{O2}$, $\ce{CO}$, $\ce{CO2}$. The burning of carbon is $(-1, -1, 0, 1)$. The burning of $\ce{CO}$ is $(0, -\tfrac12, -1, 1)$. Subtract:
$$ (-1, -1, 0, 1) - (0, -\tfrac12, -1, 1) = (-1, -\tfrac12, 1, 0). $$
That is the reaction that we want: one C and half an $\ce{O2}$ give one $\ce{CO}$, all counted in moles. The $\ce{CO2}$ in the middle has gone out. So subtract the heats in the same way: $-393.5 - (-283.0) = \qty{-110.5}{kJ/mol}$ (@fig:bal-heat-steps).
:::

::: figure fig:bal-heat-steps {fig=f1-03-heat-steps width=1}
From carbon to carbon dioxide by one arrow or by two. Both ways end at the same level, so the arrow that nobody can measure directly is the difference of the other two.
:::

::: figure fig:bal-adding-reactions {fig=f1-03-adding-reactions width=1}
Columns are added row by row, and the heats go along. Red: what cancels.
:::

This is Hess's law, and volume P2 has a section about it (@sec:hess). In the language of this chapter it is one line: reactions are columns, and columns may be multiplied and added.

::: check chk:bal-iron
<!-- chb:allow Q003 the friend's equation has a wrong charge, and the reader looks for it -->
Iron(II) ions in acid also take the colour out of permanganate. The particles are $\ce{Fe^2+}$, $\ce{MnO4-}$, $\ce{H+}$, $\ce{Fe^3+}$, $\ce{Mn^2+}$ and $\ce{H2O}$. A friend writes $\ce{Fe^2+ + MnO4- + 8H+ -> Fe^3+ + Mn^2+ + 4H2O}$. Do the atoms fit? Does the charge? Find the right numbers with the help of the five electrons, and say if an experiment has to choose here.
:::
