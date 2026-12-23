---
title: Two ends of one law
---

One formula, and two groups who found something simpler. How can that be? Let us take the formula to its two ends.

## Little goes back, or nearly all {#sec:clo-ends}

*The first end.* Let there be little peroxide beside the iodide, or let $k_4$ be small. Then $x$ is far below 1, the share is nearly 1, and the law is
$$ r = k_2\,[\ce{I-}]\,[\ce{H2O2}]. $$

*The second end.* Let there be so much peroxide that nearly every $\ce{HOI}$ meets a peroxide molecule first. Then $x$ is far above 1, and $1/(1 + x)$ is nearly $1/x$. Peroxide makes more $\ce{HOI}$, and it sends more of it back, by the same factor. It cancels:
$$ r = \frac{k_2k_3}{k_4}\,[\ce{I-}]^2. $$

::: law law:clo-both-ends (The two ends of the clock) {lean="none: two limits of the whole law"}
If $x \ll 1$, the clock has the order one in iodide and one in peroxide. If $x \gg 1$, it has the order two in iodide and zero in peroxide. Between them the orders are
$$ p = \frac{1}{1 + x} \ \text{ in peroxide}, \qquad n = 1 + \frac{x}{1 + x} \ \text{ in iodide}, \qquad n + p = 2. $$ {#eq:clo-orders}
:::

The second end is the *form* of the law of 2019, and the first end is that of 2025. One list of steps has both in it.

::: figure fig:clo-one-mechanism {fig=p4-15-one-mechanism-two-ends width=1}
The rate against the peroxide, for a fixed amount of iodide, on two logarithmic axes. On the left the curve climbs with the slope 1, on the right it is flat. The dashed lines are the two simple laws. They cross at $x$ = 1, and there the true rate is half of what they say.
:::

Where do the orders come from? The order of a partner is the slope on logarithmic axes. Double the peroxide, and the meetings double. But the share that goes forward shrinks. At $x$ = 1 the two effects leave a half, and the order is one half. No molecule was cut in two. *An order that is no whole number tells of a fork that is not decided.*

::: figure fig:clo-order-slides {fig=p4-15-order-that-slides width=1}
The two orders against $x$. The order in peroxide slides from 1 to 0, and the one in iodide from 1 to 2. Their sum is 2 all the way.
:::

And see how slowly it goes. To get from $p$ = 0.9 to $p$ = 0.1 you must raise $x$ from 1/9 to 9. That is a factor of 81 in the peroxide. Whoever changes the peroxide by a factor of 3 and looks at a line that is a little bent will call it straight.

::: figure fig:clo-slide {fig=p4-15-slide-to-the-other-end width=1 interactive=slide-to-the-other-end}
Change the peroxide and the iodide, and see where the glass goes. The amounts are in units in which $k_3 = k_4$, and the constants are invented.
:::

::: example ex:clo-where-they-meet (Where the two ends meet)
At which mixture do both simple laws give the same rate? What does the whole law say there?

*Set them equal.* $k_2[\ce{I-}][\ce{H2O2}] = (k_2k_3/k_4)[\ce{I-}]^2$. The constant $k_2$ and one $[\ce{I-}]$ drop out, and
$$ \frac{[\ce{H2O2}]}{[\ce{I-}]} = \frac{k_3}{k_4}. $$

*The whole law.* With this ratio $x$ = 1, and the share is 1/2. So the true rate is *half* of the rate that both simple laws agree on. That is no contradiction. Each of them forgot a loss, and both forgot the same amount.

*The lesson.* Two simple laws that agree at one point can both be wrong there.
:::

## What the two laws foretell {#sec:clo-foretell}

Now take the numbers of the papers. We use the first glass of @lab:fas-clock. It starts with 4.544 mmol/L of vitamin C and 1.576 mmol/L of iodine molecules. It has 6.36 mmol/L of iodine atoms in all, and 176 mmol/L of peroxide. The room has 22 °C.

::: example ex:clo-half (Half the peroxide)
*The constants.* The law of 2019 has 0.57 L/(mol s) and the order two in iodide [@kerr2019]. The law of 2025 has 0.0663 L/(mol s) and the orders one and one [@alsaleh2025]. Both belong to mixtures with water of 40 °C. With the slope of 56 kJ/mol that P2 took from a teaching text [@dolhun2012], both are smaller by the factor 0.269 at 22 °C: 0.154 and 0.0179.

*The first story, 2019.* The rate is $0.1535 \times (6.36 \times 10^{-3})^2 = 6.21 \times 10^{-6}$ mol/(L s). The wait is $2.97 \times 10^{-3}/6.21 \times 10^{-6}$ = 478 s. With half the peroxide it is 478 s again.

*The second story, 2025.* The rate is $0.01786 \times 6.36 \times 10^{-3} \times 0.176 = 2.00 \times 10^{-5}$, and the wait is 148 s. A little peroxide goes during the wait, and with this counted it is 149 s. With half the peroxide it is 301 s.

*What the difference is worth.* In the first glass the stories differ by a factor of three. But this hangs on the constants, and the constants hang on a temperature that no paper gives for the glass itself. The *ratio* of the two glasses does not. It is 1 in one story and 2 in the other, at any temperature.
:::

::: example ex:clo-five-and-ten (Five and ten times less)
If half the peroxide shows a factor of 2, less peroxide shows more. For five times less, the first story still has 478 s. The second has 774 s in place of 149, a ratio of 5.2. It is a little more than 5, because the few percent of the peroxide that are used up count more in a glass with less of it. For ten times less it is 1622 s, 27 minutes, and the ratio is 10.9.

And your prediction? 1 and 5 are the answers of the two laws. Anything between them would be news.
:::

## Read the ratio backwards {#sec:clo-backwards}

What does a ratio between 1 and 5 mean? Let the glass with much peroxide have the value $x$. The one with five times less has $x/5$. Take the whole law for both and divide:
$$ R = \frac{t_\mathrm{less}}{t_\mathrm{more}} = 5 \times \frac{1 + x/5}{1 + x} = \frac{5 + x}{1 + x}, \qquad \text{so} \qquad x = \frac{5 - R}{R - 1}. $$ {#eq:clo-ratio}

This is a small machine. You put in two times from a stopwatch, and out comes what a molecule does that nobody in your kitchen can see. For $R$ = 3 it gives $x$ = 1: half of the $\ce{HOI}$ turns back. For $R$ = 4.2 it gives 0.25, and one in five turns back.

::: figure fig:clo-kitchen-map {fig=p4-15-kitchen-on-the-map width=1}
The ratio of two waiting times, for five times less peroxide, against $x$ of the glass with more. Near the ends the curve is flat, and there a ratio gives only a limit for $x$. In the middle it gives a number.
:::

But only if the steps are those of @mech:clo-fork. The machine knows no other story.

## Where did each group stand? {#sec:clo-where-they-stood}

So here is a peaceful explanation. One group had much peroxide and stood at the second end. The other had less and stood at the first. Nobody is wrong, and nobody has to give in. The paper of 2025 began with this idea [@alsaleh2025]. Is it true?

Do not take it because it is peaceful. Draw the map.

::: figure fig:clo-where-each-stood {fig=p4-15-where-each-group-stood width=1}
The mixtures of both papers, with the peroxide against all iodine atoms. Dots: the nine recipes of 2019, from the open table. Bars: three ranges of 2025. Rings: the two rows of cups that you will mix. Each line has one ratio of peroxide to iodine atoms, and on such a line $x$ is the same. The mixtures of the two groups lie in the same place.
:::

On a line of the map the ratio $[\ce{H2O2}]/[\ce{I-}]$ is fixed, and so is $x$. The recipes of 2019 have ratios from 7 to 26. The mixtures of 2025 with much peroxide have ratios from about 9 to 30, and in one series from 4 to 27. These are *the same ratios*. No border can lie between the two groups, because there is no "between". (The third bar of 2025 has little peroxide, with ratios near 1. The same law fits it too.)

Put it in numbers. If 2019 stands at the second end, then $x$ is at least 9, say, for a ratio of 7, and $k_3/k_4$ is below 1. If 2025 stands at the first end, then $x$ is at most 1/9 for a ratio of 30, and $k_3/k_4$ is above 270. One constant cannot be both.

So the peaceful explanation is dead, and it died from a map with two axes. The mechanism can give both laws, and it does not give them *to these two groups*. The group of 2025 saw this too. Their peroxide counted in full in all their runs, and they write that it would drop out only with far more of it than anybody took. Then what *is* different between the two papers? We go there next.

::: check chk:two-ends-of-one-law
1. @fig:clo-check-end shows three points on the curve of the rate. At which end does each lie? What does half the peroxide do to the wait at each?
2. In a glass the wait grows by the factor 3 when you take five times less peroxide. What are $x$ and the order in iodide?
3. Somebody finds the order 2 in iodide and the order 1 in peroxide, in one and the same range. Can @mech:clo-fork be right?
:::

::: figure fig:clo-check-end {fig=p4-15-check-which-end width=1}
For question 1. The rate against the peroxide on logarithmic axes, with three mixtures P, Q and R. The numbers are invented.
:::
