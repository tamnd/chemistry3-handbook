---
title: A Curve Becomes Numbers
---

Now we open the certificate of the bottle and look at the table under the two numbers.

## Fifty-seven lines {#sec:avg-fifty-seven}

Each line has two numbers. The first is the logarithm of a molar mass. The second says how many percent of the *mass* sit in chains up to this molar mass. Three of the 57 lines are these:

| $\log M$ | mass below, in percent |
|---|---|
| 3.900 | 10.50 |
| 4.400 | 43.4 |
| 5.016 | 88.9 |

A chain with $\log M = 3.900$ has 7940 g/mol. So 10.5 percent of the mass lies in chains lighter than this. @fig:avg-cumulative shows all lines. The curve starts at 0, because nobody lies below the lightest chain, and it ends at 100. It can only go up.

::: figure fig:avg-cumulative {fig=m1-03-cumulative-curve-1475 width=1}
The 57 lines of the certificate, measured with a gel column. Each point says which part of the mass lies in chains lighter than this. The first points are so low that they seem to lie on the axis.
:::

You can read a lot from it with a finger. Half of the mass lies below $\log M = 4.47$, that is about 29,500 g/mol. And 6.3 percent of the mass lies above $\log M = 5.16$, where the chains have more than 145,000 g/mol. Remember these 6.3 percent.

## One strip is a difference {#sec:avg-strips}

A curve that goes up from 0 to 100 has all the information, but it does not look like a crowd. To see the crowd, take the difference of two lines. Between $\log M = 4.400$ and $4.454$ the curve climbs a little. This climb is the mass of the chains *between* the two (@fig:avg-strips). It is one strip.

::: figure fig:avg-strips {fig=m1-03-from-steps-to-strips width=1}
The climb between two lines becomes the area of one strip. On the left a few lines of the certificate, on the right the strips made from them. Computed from the measured table.
:::

If you divide the climb by the width of the strip, you get its height, and all strips together are the picture of @fig:avg-curve. You know this trick from @sec:are-one-strip: the area of a strip is an amount, and all areas together are the whole.

::: figure fig:avg-curve {fig=m1-03-curve-of-1475 width=1}
The bell that leans. Each strip has the mass that lies between two lines of the certificate. The two marks show the averages of the certificate. Neither of them stands at the top of the hill. Measured with a gel column, differences computed.
:::

It is a bell, but it leans, and the scale helps it to look good. Remember that the axis is logarithmic. The strip at the far right holds chains that are a thousand times heavier than those at the far left. On an ordinary axis the hill would be a needle at the left with a tail that runs out of the page.

The top of the hill lies at 26,700 g/mol. The number average, 18,310, is to the left of it, and the mass average, 53,070, far to the right.

## Two sums {#sec:avg-two-sums}

The rest is @eq:avg-from-shares, line by line. Each strip has a share $w_i$ of the mass. Its chains do not all have one mass, but they are nearly alike, so we give all of them the mass $M_i$ in the middle of the strip. (The middle of the logarithms, that is. It is a little below the middle of the masses.) Then

$$ M_\mathrm{w} = \sum_i w_i M_i , \qquad M_\mathrm{n} = \frac{1}{\sum_i w_i/M_i} . $$ {#eq:avg-strip-sums}

::: example ex:avg-one-strip (One strip, all the way)
Take the two lines $\log M = 4.292$ with 33.7 percent and $\log M = 4.560$ with 58.3 percent.

*Share.* $w = 0.583 - 0.337 = 0.246$. A quarter of all the mass is in this strip.

*Middle.* $\log M = (4.292 + 4.560)/2 = 4.426$, so $M$ is about 26,700 g/mol.

*What it gives to the mass average.* $w M = 0.246 \times 26{,}700 = 6560$ g/mol.

*What it gives to the sum of the inverses.* $w/M = 0.246/26{,}700 = 9.2 \times 10^{-6}$ mol/g.

So each strip is one line of a table with two results, and the averages are the two sums of the columns.
:::

@fig:avg-eight-strips has the table for eight strips. Go through it slowly. The largest entry of the $wM$ column stands in the *last* line, where only 6.3 percent of the mass is. It gives more than a third of the whole mass average. The largest entries of the $w/M$ column stand near the *top* of the table. There are the many short chains, and they make the number average small.

::: figure fig:avg-eight-strips {fig=m1-03-table-of-eight-strips width=1}
The measured curve in eight strips. The two columns on the right look at opposite sides of the crowd. Computed from the table of the certificate.
:::

The two sums give $M_\mathrm{n} = 15{,}900$ and $M_\mathrm{w} = 55{,}300$ g/mol. The certificate says 18,310 and 53,070. For eight strips this is not bad, and it is not good.

Would more strips help? Cut the curve yourself in @fig:avg-cut.

::: figure fig:avg-cut {fig=m1-03-cut-into-strips interactive=cut-into-strips width=1}
You choose how many strips of equal width the curve is cut into, and both averages are computed again. Between the lines of the certificate the curve is taken as straight. The marks at the side show the values of the certificate.
:::

With 4 strips the mass average is 56,500, with 8 it is 51,600, and with 20 it is 50,200. (The table had 8 strips too, but its last one was far wider than the others, and this lifted its mass average.) After that it hardly moves. The number average climbs from 14,800 to 16,700 and settles too. But look where they settle. It is *not* at the values of the certificate. Even with all 56 strips you get 16,800 and 50,000. Both are about 6 to 8 percent too low.

## Is this an error? {#sec:avg-middle-or-edge}

When a number does not agree, first look at what you have assumed. We put all chains of a strip into its middle. What if we put them at the upper edge, or at the lower one? @fig:avg-middle-edge has the answer.

::: figure fig:avg-middle-edge {fig=m1-03-middle-or-edge width=0.95}
The same 56 strips, summed three times. If each strip is represented by its lower edge, its middle or its upper edge, both averages move together. The line shows the certificate. Computed.
:::

The upper edge gives 17,900 and 53,000. Now comes the nice part. In the paper of 1972 stands a sentence that is easy to skip. The authors computed the averages also from their own printed table, and they found 17,900 and 52,900 [@ross1972]. This is the upper edge, as near as one can ask. So it seems that they took the simple way: each line of the table was one sort of chain, with the mass that stands in the line. (The paper does not say so. It is our guess from the numbers.)

The values of the certificate were made in another way. They are the mean of twelve runs on twelve small portions, and each run was summed by itself, before any table was made. This is why your sum does not hit them, and why it should not worry you. The table has steps, and a step is a little lie about the chains inside. With steps of this width the lie is worth about 6 percent.

Which value is the true one? We can say what is *not* a good answer: the one with the most digits. If your sum gives 16,801 g/mol, then write 17,000, and say how you cut.

::: check chk:avg-one-strip
@fig:avg-check-strip shows four lines of an invented certificate.

1. Which share of the mass lies between the second and the third line?
2. Which middle mass has this strip?
3. The strips above and below hold the same share. Which of the three gives most to $1/M_\mathrm{n}$?
:::

::: figure fig:avg-check-strip {fig=m1-03-check-one-strip width=0.9}
Four lines, three strips. The lines are invented, with easy numbers.
:::
