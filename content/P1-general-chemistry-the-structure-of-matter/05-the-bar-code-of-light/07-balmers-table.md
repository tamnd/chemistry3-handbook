---
title: Balmer's table
---

**A lab on paper.** You need the tables below and a calculator, or a spreadsheet. A program read the numbers from a web page with an English translation of the paper [@balmer1885]. No person has compared them with the German print yet.

## The question

Balmer built his rule on the four lines of one observer, Ångström. But his paper has a table with the lines of six more, and they do not agree with each other. Does the rule hold for all of them? And whose length is the right one?

::: lab lab:lin-balmer (Seven observers and one rule) {kind=data data=balmer-1885}

**Four observers of the visible lines.** The wavelengths are in nanometres. The last column is a line in sunlight that does not come from hydrogen but from calcium. Four observers give it in the same row as their lines of hydrogen.

| Observer | $n = 3$ | $n = 4$ | $n = 5$ | $n = 6$ | calcium |
| ------------------ | ------- | ------- | ------- | ------- | ------- |
| Van der Willigen | 656.56 | 486.394 | 434.280 | 410.38 | 397.13 |
| Ångström | 656.210 | 486.074 | 434.010 | 410.12 | 396.81 |
| Mascart | 656.07 | 485.98 | | | 396.72 |
| Ditscheiner | 655.95 | 485.974 | 433.860 | 410.00 | 396.68 |

A fifth one, Mendenhall, had 656.162 and 486.016 nm and no calcium line.

**Two observers of the violet and ultraviolet lines.** Huggins found his in the light of white stars.

| Observer | $n = 7$ | $n = 8$ | $n = 9$ | $n = 10$ | $n = 11$ |
| ------------------ | ------- | ------- | ------- | ------- | ------- |
| Huggins | | 388.75 | 383.4 | 379.5 | 376.75 |
| Vogel | 396.9 | 388.7 | 383.4 | 379.5 | 376.9 |

**Your work.**

1. **One length.** Divide each line of Ångström by its fraction $n^2/(n^2-4)$. You get the length $\lambda_\infty$ four times. How far apart are the four values, and what is their mean?
2. **A rival.** Another person has no idea of fractions, and draws a smooth curve through the four lines. The simplest curve that passes through all four gives the next line from $4\lambda_6 - 6\lambda_5 + 4\lambda_4 - \lambda_3$, where the small number is $n$. Compute it for Ångström. Compute the fifth line with your mean from step 1 too. Then look at Vogel.
3. **The other observers.** Do step 1 for the other three in the first table. Compare two distances: from line to line for one observer, and from observer to observer.
4. **A wrong ruler.** Suppose that the scale of one observer is wrong, so that all his numbers are too large by the same factor. What does this do to his four values of $\lambda_\infty$? What does it do to his calcium line?
5. **Take the ruler out.** Divide the mean $\lambda_\infty$ of each observer by his own calcium line. Then multiply by 396.847 nm, which is the calcium line of today [@sansonetti2005]. What happened to the differences?
6. **The stars.** Find $\lambda_\infty$ from each line of Huggins. Balmer remarked that these values are always a little too small. Name two possible reasons. Which of them can this table decide?

:::

## Compare

Do your own work first. We computed the numbers below with a short program.

- **One length.** 364.561, 364.556, 364.568 and 364.551 nm. The largest distance is 0.017 nm, and the mean is 364.559 nm. Balmer wrote 364.56.
- **The rival.** The curve gives 324.5 nm, and the rule gives 396.96 nm (@fig:lin-rival-curve). Vogel has 396.9. Both of them pass through the four known lines, within the errors. The curve has four free numbers, so four lines cannot fail it. The rule has one, and it could have failed three times before the fifth line came.

::: figure fig:lin-rival-curve {fig=p1-05-rival-curve width=0.85}
The four lines of Ångström, the rule (solid) and its rival (dashed). At the first four numbers you cannot tell them apart. The open circle is the line that Vogel measured.
:::
- **The other observers.** The four means are 364.782, 364.559, 364.484 and 364.446 nm. From the first to the last this is 0.34 nm. The values of one observer never lie more than 0.07 nm apart. So each of them agrees with the *rule* better than with his *colleagues*.
- **The ruler.** A factor in all numbers passes into $\lambda_\infty$ and into the calcium line alike, and the quotient of the two does not feel it. The fractions of Balmer are quotients too. That is why he could find them in numbers that were all slightly wrong.
- **Without the ruler.** Now the means are 364.52, 364.59, 364.60 and 364.60 nm (@fig:lin-each-ruler). The value of today is 364.60 nm. Three of the four agree to 0.01 nm, which is one part in 40,000. Van der Willigen is still off by 0.08 nm, so his calcium line does not have the error of his other lines.

::: figure fig:lin-each-ruler {fig=p1-05-each-ruler width=1}
Each dot is $\lambda_\infty$ from one line of hydrogen. On the left are the numbers as they were printed. On the right each observer is corrected with his own calcium line. The dashed line is the value of today, 364.60 nm.
:::

- **The stars.** Huggins gives 364.45, 364.47, 364.32 and 364.30 nm. Perhaps all his numbers came out too small, as those of Ditscheiner did. Or perhaps the rule fails a little for large $n$. The table has no calcium line of Huggins, so it cannot decide. The lines of today can: for $n = 7$, 8 and 9 they give 364.60 each time. The rule does not fail there. We did not look up $n = 10$ and 11, where Huggins is lowest. A table of today closes this gap, and you can do it.

Two kinds of error were in this table. One kind moves each line by itself, and more lines make it smaller. The other kind moves all lines of one observer together, and no number of lines helps against it. You need a line whose place you know. A chemist who sets a balance to a known mass, or a spectrometer to a known lamp, does step 5 every day.

## Change one thing

- Take the mean of *all* the values of $\lambda_\infty$ in the first table, without the calcium line. Balmer found 364.5 nm in this way, with all seven observers. Is a mean of seven rulers better than one good ruler?
- Leave out Ångström's first line, and find the length from the other three. Does it foretell the line that you left out?
- Try the rule with 1 or with 3 in the place of the 2, for Ångström's lines and any whole numbers $n$ that you like. How soon do you see that it does not fit?
