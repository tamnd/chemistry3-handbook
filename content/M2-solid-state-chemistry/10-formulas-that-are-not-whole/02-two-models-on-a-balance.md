---
title: Two models on a balance
---

A formula like $\mathrm{Fe_{0.95}O}$ says that there is less iron than oxygen. It does not say how this came about. Did iron leave, or did oxygen come in? In the formula both look alike.

## Two crystals, one formula {#sec:fex-two-models}

Look at the two layers in @fig:fex-two-ways. Each of them has 14 ions of iron and 15 of oxygen. An analysis finds the same percent by mass in both, and so it can never tell them apart.

::: figure fig:fex-two-ways {fig=m2-10-two-ways-to-the-same-formula width=1}
The same 29 ions, in two ways. Left: all oxide ions are on their places and one place for iron is empty. Right: all places are full, and one oxide ion more is squeezed in between.
:::

But count the *places*. The left layer has 30 of them, and the right one 28. With the same mass the left crystal is larger. So it has the lower density, by a factor of $28/30$. This is a difference of 7 percent, and a balance sees it easily.

You used the same idea for calcium in salt (@sec:vac-density). There the two lines lay close together. Here they run far apart, because a share of 0.05 is a large share.

## Who pays for the missing charge? {#sec:fex-charges}

Before we weigh, settle the charge. A $\ce{Fe^2+}$ that leaves takes two positive charges with it. What is left is a place that counts as $-2$, or $\mathrm{V_{Fe}^{\prime\prime}}$ (@eq:vac-charge). The crystal as a whole must be neutral. Who gives the two positive charges back?

::: figure fig:fex-three-charges {fig=m2-10-iron-with-three-charges width=1}
One empty place and two iron ions with three charges. In the signs of Chapter 9 the sum is zero.
:::

Iron can do it. An iron ion can lose a third electron, and then it is $\ce{Fe^3+}$. On a place where $+2$ belongs, it counts as $+1$, so its sign is $\mathrm{Fe_{Fe}^{\bullet}}$. For each empty place *two* iron ions go from $+2$ to $+3$:
$$ [\mathrm{Fe_{Fe}^{\bullet}}] = 2\,[\mathrm{V_{Fe}^{\prime\prime}}] . $$ {#eq:fex-neutral}

As in Chapter 9 the brackets mean the share among the places of this kind.

Now you can judge your prediction. The third answer is right. The first one forgets how strong charges are: one ion in twenty without a partner would be a huge charge. The second one sounds good, for ions leaving in pairs is what happens in salt. But then the formula would stay whole. A crystal with *less* iron than oxygen needs an ion that can change its charge. This is why wide ranges belong to metals such as iron, titanium and cerium, which have more than one charge. Sodium and magnesium do not have it.

::: example ex:fex-charges (All numbers of one formula)
*What is inside $\mathrm{Fe_{0.95}O}$?* Take 100 oxide ions.

*Places.* There are 100 places for iron, and 95 have an ion. So 5 are empty.

*Charge.* The oxide ions have $-200$. If all 95 ions of iron had $+2$, they would give $+190$. Ten charges are missing, so 10 ions have $+3$. Check: $85 \times 2 + 10 \times 3 = 200$.

*Share.* Of the *iron ions* $10/95 = 10.5$ percent have three charges. Of the *places for iron* it is 10 percent.

*Mass.* The iron weighs $95 \times 55.845 = 5305$ and the oxygen $100 \times 15.999 = 1600$. Iron has 76.8 percent.

*Look back.* A balance that must see the empty places has to tell 76.8 from 77.7 percent. And one more thing: for any $x$, the share of places with $\ce{Fe^3+}$ is $2x$.
:::

So a crystal of wüstite holds two kinds of iron ions. Is it a mixture of $\ce{FeO}$ and $\ce{Fe2O3}$, then? No. In such a mixture there would be grains of each, and X-rays would show the lines of both. Here the two ions share one pattern, and there is one set of lines.

## Two lines and six points {#sec:fex-density}

Now to the balance. The cell of wüstite has the pattern of salt, with four places for iron and four for oxygen. If places for iron are empty, all four oxide ions are there, and the cell weighs
$$ m_\mathrm{empty} = \frac{4\,[(1-x)\,M_\mathrm{Fe} + M_\mathrm{O}]}{N_\mathrm{A}} . $$ {#eq:fex-empty}
If oxygen was added, all four iron ions are there, and there are $4/(1-x)$ oxide ions. Then
$$ m_\mathrm{added} = \frac{4\,[M_\mathrm{Fe} + M_\mathrm{O}/(1-x)]}{N_\mathrm{A}} = \frac{m_\mathrm{empty}}{1-x} . $$ {#eq:fex-added}

The volume of the cell is $a^3$, measured with X-rays, and it is the same in both cases. So the two densities differ by the factor $1/(1-x)$. For $x = 0.05$ this is 5 percent. No other number is needed for the decision.

::: example ex:fex-density (One sample of 1933)
*A sample had 0.944 iron for each oxygen, an edge of 429.97 pm and a density of 5.72 g/cm³ [@jette1933]. Which model fits?*

*Volume.* $(4.2997 \times 10^{-8}\,\mathrm{cm})^3 = 7.949 \times 10^{-23}$ cm³.

*Empty places.* The four units weigh $4 \times (0.944 \times 55.845 + 15.999) = 274.9$ g/mol. Divide by $6.022 \times 10^{23}$ and by the volume, and you get 5.74 g/cm³.

*Added oxygen.* $5.74/0.944 = 6.08$ g/cm³.

*Decision.* The measured value is 0.4 percent below the first number and 6 percent below the second one. The places for iron are empty.

*Look back.* The decision does not hang on the last digit. A density that is good to 2 percent would do.
:::

::: figure fig:fex-two-densities {fig=m2-10-two-densities width=1}
The two models as lines, and the six samples of 1933 as points [@jette1933]. The lines use the edges of @fig:fex-edge.
:::

In @fig:fex-two-densities you see all six samples. They lie on the lower line, or a little below it. Why below? A real piece has pores and small cracks, and they make it lighter. A piece can hide some empty room, and so it can be lighter than its cells. It can never hide additional mass. This makes the decision even safer, since the wrong model would need a piece that is a tenth empty.

Look at the result once more, for most people have it the other way round. In a solid with "too much oxygen" there is no additional oxygen. The oxide ions make a stack without a gap, and the small iron ions leave.

## The cell shrinks {#sec:fex-shrink}

::: figure fig:fex-edge {fig=m2-10-edge-against-x width=1}
The edge of the cell against $x$. Dots: six samples of 1933 [@jette1933]. Square: a sample from another laboratory [@cod9009767]. The dashed part has no sample.
:::

The points in @fig:fex-edge lie close to a line. From it the edge falls by 0.57 pm for each percent of iron that is missing. Take out ions, and the crystal gets smaller. This has a good reason: $\ce{Fe^3+}$ is smaller than $\ce{Fe^2+}$, 64.5 against 78 pm [@wikipediaionicradius2026], and it pulls the oxide ions closer.

So there is a second way to $x$, without any analysis. Measure the edge, and read $x$ from the line. But be careful. The square comes from another laboratory. Its $x$ is 0.075, and it lies 1.8 pm above the line. By the line you would read $x = 0.044$ from this edge. Is the sample different, or the way of measuring? The numbers do not tell. A line is only as good as the samples behind it.

You may also ask for the edge of $\ce{FeO}$ with all places full. The line gives 433.2 pm at $x = 0$. A database lists a record with this edge, and it calls the solid a *hypothetical* end [@jette1933]. No such crystal was in the hand of anybody there. It is the point where a ruler hits the axis.

::: figure fig:fex-check-model {fig=m2-10-check-which-model width=0.75}
An invented oxide $\mathrm{MO_{2-x}}$, and one measured point.
:::

::: check chk:fex-which-model
1. In @fig:fex-check-model one line stands for metal ions between the places, and the other one for empty oxygen places. Which one is A, and why?
2. What does the measured point tell?
3. For each empty oxygen place in $\mathrm{MO_{2-x}}$, how many ions $\ce{M^4+}$ become $\ce{M^3+}$?
4. A piece of wüstite has a density of 5.3 g/cm³, lower than both models. What do you think of first?
:::
