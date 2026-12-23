---
title: Solutions
---

## Check yourself

::: answer chk:thr-more-ways
The order is B, D, A, C. B has all five things in one state: 1 way. D has 4 and 1: 5 ways. A has 3 and 2: 10 ways. C has 2, 2 and 1: $5!/(2!\,2!\,1!) = 30$ ways.
:::

::: answer chk:thr-how-wide
For 400 squares the share has the width $1/(2\sqrt{400}) = 2.5\,\%$. This is the curve B, which falls to 0.61 of its height at 47.5 % and 52.5 %. The widest curve A has 5 %, for 100 squares. The narrowest, C, has 1.25 %, for 1600. Four times as many squares make the curve half as wide.
:::

::: answer chk:thr-add-or-multiply
The pair has $\mathrm{e}^{20}\times\mathrm{e}^{30} = \mathrm{e}^{50}$ ways, so its entropy is $50\,k$. The third box multiplies the ways by 1 and adds $\ln 1 = 0$ to the entropy. Nothing changes. A sample with one single way has no entropy, and that is the third law in the language of counting (@law:why-third-law).
:::

::: answer chk:thr-three-parts
Each atom gets three places for one, so two atoms have $3^2 = 9$ times as many ways. One mole gains $R\ln3 = 9.13$ J/(K mol). With only the first wall gone it gains $R\ln2 = 5.76$ J/(K mol). When the second wall goes later, the room grows by half as much again, and $R\ln\tfrac32 = 3.37$ is added. The sum is 9.13 again. The entropy does not remember in how many steps you did it.
:::

::: answer chk:thr-which-has-entropy
Each photograph shows one way, and both ways have the same chance, $2^{-100}$. A single way has no entropy. If the rule is "50 dots up", both photographs obey the same rule with the same number of ways, $1.0\times10^{29}$. If she means the rule "no pattern", she must first say what a pattern is. Then she can count, and she will find many more ways without a pattern than with one. The entropy belongs to that rule and not to the photograph.
:::

## First steps

::: solution exr:thr-nine-or-ten
*(a)* 3 and 6, 4 and 5, 5 and 4, 6 and 3. That is 4 ways of 36, so the chance is 0.111.

*(b)* If the third die shows 1, the other two must show 8, and that pile has 5 squares. With 2 they must show 7 (6 ways), with 3 a 6 (5 ways), with 4 a 5 (4 ways), with 5 a 4 (3 ways), with 6 a 3 (2 ways). The sum is 25 ways of 216, so the chance is 0.116.

*(c)* With three dice, but only just: 0.116 against 0.111. The dice are marked in both cases.
:::

::: solution exr:thr-birthdays
On average 15, with the spread $\tfrac12\sqrt{30} = 2.7$. This takes each half of the year as equally likely, which is nearly true. The number 19 is 1.5 widths away. It comes, or a larger one, in 10 % of all such classes, so it is no surprise. The number 25 is 3.7 widths away and comes once in about 6000 classes. Then ask for a reason. Perhaps the class was put together by age.
:::

::: solution exr:thr-four-hundred
*(a)* The number has the standard deviation $\tfrac12\sqrt{400} = 10$, and the share has $10/400 = 2.5\,\%$.

*(b)* Between 190 and 210.

*(c)* 1600. Half the width needs four times as many squares.
:::

::: solution exr:thr-two-boards
*(a)* Picture A: 6 atoms in the left half. Picture B: 4 atoms.

*(b)* Put 6 atoms on 8 places on the left, and 2 atoms on 8 places on the right: $28\times28 = 784$ ways. For 4 and 4 it is $70\times70 = 4900$ ways. (Here two atoms never share a place, and we count only which places are taken.)

*(c)* Each picture is one single way, and both have the same chance. In this sense she is wrong. The *reading* "4 on the left" is 6.25 times as probable as the reading "6 on the left", because 6.25 times as many pictures belong to it. In this sense she is right.
:::

## Two ideas at once

::: solution exr:thr-four-shares
*(a)* $-(\tfrac12\ln\tfrac12 + \tfrac14\ln\tfrac14 + 2\times\tfrac18\ln\tfrac18) = 1.213$. In units of $\ln2$ it is $\tfrac12\times1 + \tfrac14\times2 + \tfrac14\times3 = 1.75$. You need on average 1.75 questions with the answer yes or no to find the state of one thing. Ask first "is it state 1?", then "is it state 2?", then "is it state 3?".

*(b)* $W = 8!/(4!\,2!\,1!\,1!) = 840$ and $\ln W = 6.73$. The formula gives $8\times1.213 = 9.70$, which is 44 % too high.

*(c)* $800\times1.213 = 970.4$. Now it is only 1.0 % too high.
:::

::: solution exr:thr-two-throws
*(a)* $\sigma^2 = \tfrac14N_1 + \tfrac14N_2$, so $\sigma = \tfrac12\sqrt{N_1 + N_2}$.

*(b)* It is the same, and it must be. No square knows whose hand it came from.

*(c)* Again $\tfrac12\sqrt{N_1 + N_2}$. A spread has no sign, so also in a difference the squares *add*. This is why the difference of two large counts is so uncertain: the mean gets small, and the spread stays.
:::

::: solution exr:thr-mixing
*(a)* At equal temperature and pressure the volumes are as the amounts. Helium had the part $x_1$ of the vessel and gets all of it, so its room grows by the factor $1/x_1$. For argon it is $1/x_2$.

*(b)* By @eq:thr-expansion the gain is $n_1R\ln(1/x_1) + n_2R\ln(1/x_2)$. With $n_1 = x_1$ and $n_2 = x_2$ in moles this is $-R(x_1\ln x_1 + x_2\ln x_2)$ for one mole of mixture.

*(c)* $-8.314\times(0.8\ln0.8 + 0.2\ln0.2) = 4.16$ J/(K mol).

*(d)* Take $N$ places and ask which of them hold helium. This is a distribution with the shares $x_1$ and $x_2$, and @eq:thr-shares counts its ways.

*(e)* The calculation gives the same gain also for helium on both sides. But nothing happens when you take away a wall between two equal gases, and you expect zero. The atoms were counted as marked. Chapter 4 takes the marks off.
:::

::: solution exr:thr-election
*(a)* $\tfrac12\sqrt{1000} = 15.8$ people, or 1.6 %.

*(b)* $20/15.8 = 1.3$ widths. A gap that pure chance makes in one of nine polls is not a clear majority. "We cannot tell" would be the honest headline.

*(c)* Two widths are $1/\sqrt N = 0.02$, so $N = 2500$.

*(d)* No. The people in front of the building office are perhaps not like the town. A larger number makes the result narrower around the wrong value.
:::

::: solution exr:thr-quarter-minute
*(a)* The sum is 150, so the mean is 7.5. The variance is 7.55.

*(b)* The ratio is 1.01. With 20 intervals it may stray by $\sqrt{2/20} = 0.32$. Pure chance fits very well, but 20 intervals could not show a small deviation.

*(c)* The spread is the root of the mean, so the relative spread is $1/\sqrt{\text{mean}}$. It falls from 52 % to 37 %, by the factor $\sqrt2$.
:::

::: solution exr:thr-ink
*(a)* C is the first, and B is the last. The specks start together and spread.

*(b)* Three hills with the same area. The hill of C is high and narrow, that of A is lower and wider, and that of B is flat.

*(c)* The number of steps to the right has the spread $\tfrac12\sqrt M$ (@eq:thr-width). The place is twice this number minus a fixed one, so its spread is $\sqrt M$. That is 5, 10 and 20 steps. Four times the time gives only twice the width.

*(d)* No. Each speck goes left as often as right. More specks leave the middle than come back, because more specks are there.
:::

::: solution exr:thr-ten-atoms
*(a)* $(\tfrac12)^{10} = 1/1024$, about one look in a thousand.

*(b)* $10^{-6}\ \mathrm{m}/(400\ \mathrm{m/s}) = 2.5$ ns.

*(c)* About $1024\times2.5$ ns, or 2.6 µs. In one second it happens some hundred thousand times. With 100 atoms you wait $2^{100}\times2.5$ ns, which is $10^{14}$ years. (The estimate takes atoms that do not feel each other.)
:::

## An evening each

::: hint exr:thr-neighbours
In (a) a square turns from "no dot" to "dot": use @eq:thr-one-move. In (b) write $W(510)/W(500)$ as ten such steps, and take the logarithm of each. In (c) the band to three widths on each side is not quite enough for 99.9 %; take 3.3 widths.
:::

::: answer exr:thr-neighbours
*(a)* At 500 dots there are 500 squares without a dot. One of them moves to the 500 with a dot, and @eq:thr-one-move gives $500/(500+1)$.

*(b)* The step from $500+j$ to $501+j$ has the factor $(500-j)/(501+j)$. Its logarithm is about $-(2j+1)/500$. Add this for $j = 0$ to 9: the sum of $2j+1$ is $10^2 = 100$, so the logarithm is $-100/500 = -0.2$. Compare with @eq:thr-price: $2N\delta^2 = 2\times1000\times0.01^2 = 0.2$.

*(c)* One width is 15.8, and 3.3 widths are 52. So you need about 52 splits on each side and the middle, 105 together.

*(d)* About a tenth of all splits. For $10^{22}$ molecules one width is $5\times10^{10}$, and 3.3 widths to each side are $3.3\times10^{11}$ splits. This is a part of $3\times10^{-11}$ of all splits.
:::

::: hint exr:thr-tenth-percent
A rare event with the mean number $m$ has the spread $\sqrt m$. To turn a power of $\mathrm{e}$ into a power of ten, divide the exponent by 2.303.
:::

::: answer exr:thr-tenth-percent
*(a)* $\sqrt{2.4\times10^{19}} = 4.9\times10^9$ molecules.

*(b)* 0.1 % are $2.4\times10^{16}$ molecules, which is $4.9\times10^6$ widths.

*(c)* $z^2/2 = 1.2\times10^{13}$, so the chance is about $10^{-5\times10^{12}}$. The exponent by itself has thirteen digits.

*(d)* A third of all looks lie outside one width. So one width must be 0.1 %, and $1/\sqrt N = 0.001$ gives $N = 10^6$. The cube then has $10^6/(2.4\times10^{19}) = 4.2\times10^{-14}$ cm³ and an edge of 0.35 µm.
:::

::: hint exr:thr-red-beads
Seven white beads in a row have six gaps between them and one free end on each side. In (c) look at the last bead: it is white or red. What must the bead before it be?
:::

::: answer exr:thr-red-beads
*(a)* Seven white beads leave 8 places, and each place takes at most one red bead. So there are $\binom83 = 56$ rows. Without the rule there would be $\binom{10}{3} = 120$.

*(b)* $N - r$ white beads leave $N - r + 1$ places, and $r$ of them get a red bead.

*(c)* If the last bead is white, the others are any allowed row of $N-1$. If it is red, the one before it is white, and the rest is any allowed row of $N-2$. From $F_1 = 2$ and $F_2 = 3$ you get 5, 8, 13, 21, 34, 55, 89 and $F_{10} = 144$.

*(d)* $\ln1024/10 - \ln144/10 = 0.693 - 0.497 = 0.196$. The rule costs 0.196 $k$ for each bead. For a very long row it is 0.212 $k$. A rule between neighbours is the simplest kind of interaction, and Chapters 11 and 13 have more of them.
:::

::: hint exr:thr-bag
The spread of one throw is $\tfrac12\sqrt{30}$, and the mean of 20 throws strays by this number divided by $\sqrt{20}$. For (c) multiply the chances of 30 squares.
:::

::: answer exr:thr-bag
*(a)* The mean is 18.0. The mean of 20 fair throws strays by $2.74/\sqrt{20} = 0.61$, so the gap of 3.0 is 4.9 of its spreads. The bag is not fair.

*(b)* $p = 360/600 = 0.60$, with the error $\sqrt{0.6\times0.4/600} = 0.02$.

*(c)* No. A way with $k$ dots has the chance $0.6^k\,0.4^{30-k}$. Ways with more dots are more likely. All ways with the *same* $k$ still have equal chances.

*(d)* Its chance is $0.6^{30} = 2\times10^{-7}$, and only one way shows 30 dots. There are $1.5\times10^8$ ways with 15 dots and $8.6\times10^7$ ways with 18 dots. Each of them is less likely, but there are so many. The most likely single way is not the most likely distribution. In Chapter 2 this happens to molecules: the lowest level is the most likely one, and still most of the sample is somewhere else.
:::
