---
title: Count the atoms in a ball
---

There are $2.1527754\times10^{25}$ atoms in a certain ball of silicon. If you counted a million of them in each second, you would need 680 thousand million years. Yet somebody knows this number to eight digits. How can you count what nobody can count?

You have met the trick in Volume P1. A crystal is built of equal cubes, and in silicon each cube has eight atoms (@fig:mol-silicon-cell). So nobody counts atoms. You measure a large volume and a small one, divide, and multiply by 8. In this chapter we ask how far one can trust such a count, and for that we need the ball itself.

::: figure fig:con-three-views-ball {fig=f3-13-three-views-ball width=1}
One ball in three views. The atoms in (b) are drawn in simple rows, so that you can count two times two times two in each cell. Their true places are in @fig:con-silicon-cell. Data: [@bartl2017].
:::

## A ball that you can hold {#sec:con-a-ball}

The ball was measured in Germany and in Japan, and the results were printed in 2017 [@bartl2017]. @fig:con-ball-and-water shows it beside a litre of water. The two are almost equally heavy, but the ball is smaller, because silicon is 2.3 times as dense as water.

::: figure fig:con-ball-and-water {fig=f3-13-ball-and-water width=1}
The ball and one litre of water, to the same scale. Data for the ball: [@bartl2017].
:::

Why a ball, and not a cube, whose volume is easier to compute? A cube has twelve edges and eight corners, and each of them can chip. A ball has none, and one length tells you its volume. You only have to find out if this length is the same in all directions.

But how do you measure the width of a ball to eight digits? A caliper would press on it and scratch it. So only light may meet its sides. The ball stands between two glass plates, and laser light measures three distances: from plate to plate without the ball, and then the two gaps that stay free beside it (@fig:con-width-from-gaps). You subtract the gaps and have the width $D$ [@azuma2015, Section 2.5].

::: figure fig:con-width-from-gaps {fig=f3-13-width-from-gaps width=1}
The width $D$ of a ball from three distances. The gaps are drawn larger than they need to be.
:::

Then somebody turns the ball a little and measures again. The flat plates of the figure belong to the institute in Japan. The institute in Germany uses plates that are curved like the ball, and so it sees many widths at once. One set has about a hundred thousand of them, in all directions [@azuma2015]. Their mean gives the volume.

## A ruler of atoms {#sec:con-a-ruler-of-atoms}

The small volume is harder. The edge of a cell is half a nanometre, and no light microscope can show it. But you do not have to see the cell. Suppose that you could turn a block of silicon until its atoms fall into rows, as in @fig:con-silicon-cell. The rows are layers of atoms, seen from their edge, and the layers are like the marks on a ruler.

::: figure fig:con-silicon-cell {fig=f3-13-silicon-cell width=1 interactive=silicon-layers}
A block of 64 silicon atoms. The eight atoms of one cell are red. In (b) some of them hide behind others.
:::

X-rays can count these marks. A thin piece of the crystal is moved, and an X-ray beam behind it gets bright and dark again each time one layer has gone by. At the same time laser light measures how far the piece has moved. The distance divided by the number of layers is $d$, and geometry leads from $d$ to the edge of the cell: $a_\mathrm{Si} = \sqrt{8}\,d$ [@azuma2015, Section 2.3]. For our ball $d$ is 192.015 pm and $a_\mathrm{Si}$ is 543.0996 pm.

Now go from the ball to the cell in @fig:con-ball-to-cell. Each picture is 100 times larger than the one before. For a long time there is nothing to see. The edge is straight and smooth, and at 200 nm a thin skin appears. It is oxide, and it will give trouble in the next section. Then, all at once, there are atoms.

::: figure fig:con-ball-to-cell {fig=f3-13-ball-to-cell width=1 interactive=ball-to-cell}
From the ball to one cell. The number below each picture is its width. The oxide is drawn thicker than it is, or you would not see it here. The red square is one cell, and eight atoms belong to it.
:::

Suppose that the first picture showed the ball in its true size. Then the ball of the last one would be 9372 km wide, three quarters of the Earth. And 172.6 million cells lie side by side from one side of the ball to the other.

## Five numbers {#sec:con-five-numbers}

Four measured numbers and one count are enough.

::: derivation der:con-ball (The Avogadro constant from a ball) {lean="none: quotients of measured quantities, written out in the text"}
The ball has the width $D$, so its volume is
$$ V = \frac{\pi}{6}\,D^3. $$
One cell has the volume $a_\mathrm{Si}^3$ and 8 atoms. The ball has $V/a_\mathrm{Si}^3$ cells, and so the number of its atoms is
$$ N = \frac{8\,V}{a_\mathrm{Si}^3}. $$ {#eq:con-atoms}
The ball has the mass $m$, and one mole of this silicon has the mass $M$. The amount in the ball is $n = m/M$. The Avogadro constant is the number of atoms in each mole:
$$ N_\mathrm{A} = \frac{N}{n} = \frac{8\,V\,M}{m\,a_\mathrm{Si}^3}. $$ {#eq:con-ball}
:::

This is @eq:mol-silicon once more, with $m/V$ for the density. We keep $m$ and $V$ apart here, because different people measure them and each has an uncertainty of its own.

::: example ex:con-silicon (The ball of 2017)
The ball Si28kg01a has $V = \qty{431.0694336}{cm^3}$, $a_\mathrm{Si} = \qty{543.0996218}{pm}$, $m = \qty{1000.110721}{g}$ and $M = \qty{27.976942674}{g/mol}$ [@bartl2017]. How many atoms are in it, and what is $N_\mathrm{A}$?

*The cell.* The edge is $\qty{5.430996218e-8}{cm}$, and its cube is $\qty{1.6019114e-22}{cm^3}$.

*The atoms.* With @eq:con-atoms
$$ N = \frac{8\times \qty{431.0694336}{}}{\qty{1.6019114e-22}{}} = \qty{2.1527754e25}{}. $$

*The amount.* $n = \qty{1000.110721}{g}/\qty{27.976942674}{g/mol} = \qty{35.747677}{mol}$.

*The constant.* $N_\mathrm{A} = 2.1527754\times10^{25}/\qty{35.747677}{mol} = 6.0221405\times10^{23}\ \mathrm{mol^{-1}}$.

*Look back.* The paper gives 6.022140516(85), in the same unit. We have the same number to eight digits, with nothing but a calculator. All the work is in the four numbers.
:::

@fig:con-number-by-number shows the way as two roads. One road counts atoms and needs only lengths. The other counts moles and needs a scale. They meet at the end.

::: figure fig:con-number-by-number {fig=f3-13-number-by-number width=1}
From the ball to the constant. Above: lengths lead to the atoms. Below: a mass leads to the moles.
:::

## Which number needs the most care? {#sec:con-most-care}

Suppose one of the numbers is wrong by one part in a million. How wrong is the result? That depends on the number. The mass comes in once, so the result moves by one part in a million too. But the edge of the cell is multiplied by itself three times, and so is the width of the ball. An error in one of them counts three times (@fig:con-which-number-pulls).

::: figure fig:con-which-number-pulls {fig=f3-13-which-number-pulls width=1}
What the result does when one number is too large by one part in a million, and all the others are right.
:::

The number 8 is the only one without an uncertainty. It is a count, and you can check it with your eyes.

Do this for the ball itself. The uncertainty of its volume is 7 parts in a thousand million. The width has a third of that, 2.3 parts in a thousand million. For 94 mm this is 0.2 nm. So the mean width of the ball is known to *less than the distance between two neighbouring atoms*, and that is 0.235 nm. You cannot lay an atom beside the ball and have it go unnoticed.

And now compare our result with the number in the table. The ball says 6.022140516 and the table says 6.02214076. The ball is lower by 0.000000244, and its uncertainty is 0.000000085. The gap is 2.9 times as large as the uncertainty. If you read an uncertainty as you learned it in this volume, a gap of three should be rare. Is the ball wrong? Is the table wrong? Or did somebody leave a line out of the budget? Keep this question. It needs the next three sections.

::: check chk:count-the-atoms-in-a-ball
1. Somebody takes 18 atoms for each cell and not 8, but does the rest right. What $N_\mathrm{A}$ comes out?
2. You make a mistake of 1 percent in the width of a ball. How large is the mistake in its volume, about?
3. Which of the four measured numbers could you find with a good kitchen scale, at least to four digits?
4. The room is one degree warmer when you measure the ball than when you measure the cell. Why does this spoil the count?
:::
