---
title: Problems
---

Unless the text says something else, the samples follow the law of this chapter, all units have the same mass, and the ends of the chains are not counted. The mean mass of a unit is 113.16 g/mol for nylon 6,6. The Avogadro constant is $6.022\times10^{23}$ for one mole. All work here is on paper.

## Short ones {#sec:flr-short-ones}

::: exercise exr:flr-shares-at-90 {level=1 kind=computation}
At $p = 0.9$ compute the share of the chains with 1, 5, 10, 20 and 40 units. Then compute their shares of the mass. At which of the five lengths are the two shares equal, and why? Which share of the chains is longer than 40 units?
:::

::: exercise exr:flr-find-p {level=1 kind=data}
**Read the line.** @fig:flr-problem-find-p shows the share of the chains of a sample on a logarithmic scale. After how many units is the share ten times smaller? Compute $p$ from it. Test your $p$ with the share at $x = 1$. What are the two averages?
:::

::: figure fig:flr-problem-find-p {fig=m1-05-problem-find-p width=1}
The share of the chains with $x$ units in one sample. The scale goes up by factors of ten. Computed.
:::

::: exercise exr:flr-monomer-left {level=1 kind=computation}
A nylon has a mean of 150 units. How many of 1000 molecules are still single units? How many milligrams of single units are in 1 kg? Why does a maker look at the second number?
:::

::: exercise exr:flr-which-is-which {level=1 kind=data views=true}
**Which curve is which?** @fig:flr-problem-which-is-which has four curves without names. Two belong to $p = 0.95$ and two to $p = 0.98$. For each $p$ one curve counts chains, and the other one weighs them. Name the four curves, with a reason for each. Then draw ten chains for each sample by eye, as bars, and mark the bar that holds the most mass.
:::

::: figure fig:flr-problem-which-is-which {fig=m1-05-problem-which-is-which width=1}
Four curves, a to d, for two samples. Computed.
:::

## Two ideas in each {#sec:flr-two-ideas}

::: exercise exr:flr-two-shares {level=2 kind=computation}
An analysis finds two numbers for a sample. Of the chains, one in 40 is a single unit. Of the mass, one part in 1600 is a single unit. Show that the two numbers belong together. Compute both averages and the dispersity. What would you think if the second number were one part in 400?
:::

::: exercise exr:flr-washed-crowd {level=2 kind=computation}
At $p = 0.9$ somebody washes out all chains with fewer than five units. Which share of the chains stays, and which share of the mass? Show that the new number average is 14 units, without a long sum. The new mass average is 20.4 units. What is Đ now? Does the sample still follow the law? Look at the shape of the rest.
:::

::: exercise exr:flr-mix-of-two {level=2 kind=data}
**Two crowds in one bag.** Equal masses of two samples are mixed. One has a mean of 50 units, and the other one has 200. Compute both averages and Đ of the mixture. @fig:flr-problem-mix-of-two-flory shows it on the axis of a gel column. A friend sees one hill and says: "One hill, so it is one crowd." What do you answer, and which number helps you?
:::

::: figure fig:flr-problem-mix-of-two-flory {fig=m1-05-problem-mix-of-two-flory width=1}
A mixture of two samples on the axis of a gel column. Computed.
:::

::: exercise exr:flr-protein-beside-nylon {level=2 kind=context}
A small protein has 124 amino acids in each chain. A nylon has a mean of 124 units. Both are chains with amide links. Compare the two samples: the averages, Đ and the share of the chains with exactly 124 units. A chemist wants crystals in which each chain lies like its neighbour. Which sample is better for this? What does the cell do that the flask does not?
:::

::: exercise exr:flr-sheet-of-a-friend {level=2 kind=estimation}
A friend cuts another page of 1000 digits after each 9. She finds 71 chains and a mean of 14 units. Was this chance, or did she make a slip? The number of nines on such a page scatters by about $\sqrt{1000\times0.1\times0.9}$ around 100. Which slip gives such a result easily?
:::

::: exercise exr:flr-two-halves {level=2 kind=derivation}
Two growing chains join at their ends. Each of them is a Flory crowd with a mean of $m$ units, and $m$ is large. What is the number average of the new chains? Mark a unit. How long is its own half, as a mean? How long is the other half? Show that Đ is 1.5.
:::

## Longer ones {#sec:flr-longer-ones}

::: exercise exr:flr-staircase {level=3 kind=derivation}
Derive the mass average without the walk. You need the sum $1 + 4p + 9p^2 + 16p^3$ and so on. Take a cube whose three sides are all cut into pieces of 1, $p$, $p^2$ and so on. How many boxes have the volume $p^{x-1}$? Show that $x^2 = 2\cdot\frac{x(x+1)}{2} - x$. Put the cube and the square together, and find @eq:flr-mass-average. Test your sum for $p = 0.9$ with the number 1900.
:::

::: exercise exr:flr-top-by-slope {level=3 kind=derivation}
Treat $x$ as a number that can have any value. Show that $x\,p^{x-1}$ has its top at $x = -1/\ln p$. Compute it for 0.90, 0.98 and 0.995, and compare with @ex:flr-top. Show that the top is near $X_\mathrm{n} - \frac12$ for long chains. Then show that on a logarithmic axis, where $x\,w_x$ is drawn, the top is at $-2/\ln p$.
:::

::: exercise exr:flr-above-a-thousand {level=3 kind=computation}
**Count the chains.** One gram of nylon 6,6 has $p = 0.99$. How many chains does it hold? How many of them are longer than 1000 units? Which share of the mass is in them? First guess, and then compute. For the last part you can use $w_{>x} = p^x\,[1 + x(1-p)]$. Show with $x = 1$ that this formula is right there.
:::

::: exercise exr:flr-two-bottles {level=3 kind=context}
Think of two samples of one polyester, with means of 80 and 120 units. Equal masses are together in one hot melt, and nothing leaves or comes in. At the start, what are the averages of the mixture? After a long time pieces have been exchanged many times. Which average has changed, and to what? A recycler says: "The mixture gets worse with time, because the mean falls." Correct the sentence.
:::

::: exercise exr:flr-half-above-hundred {level=3 kind=computation}
A buyer wants a sample in which half of the mass is in chains longer than 100 units. Find the conversion, by trial with $w_{>x} = p^x\,[1 + x(1-p)]$. What are the two averages? Why is the number average so far below 100?
:::

::: exercise exr:flr-how-many-digits {level=3 kind=estimation}
You want the mean length from digits to 5 percent, as a typical scatter. The lengths scatter by nearly as much as their mean. How many chains do you need, and how many digits? How long does it take you by hand, if you cut and count one chain in five seconds? How many digits do you need for 0.5 percent? How many chains does a milligram of nylon with $p = 0.99$ have, and how large is the scatter of its mean?
:::
