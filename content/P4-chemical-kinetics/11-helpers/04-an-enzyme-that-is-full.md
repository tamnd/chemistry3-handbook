---
title: An enzyme that is full
---

Now the yeast. What foams in the cup is the work of *catalase*, an enzyme. That is a protein with a pocket, and in the pocket a molecule of peroxide falls apart (@sec:cat-pocket in P2). You know the shape of its law from there: steep at first, then flatter, then nearly level. Here you learn three more things. Where does the law come from, step by step? When is it *fair* to use it? And how do you get two good numbers out of points that scatter?

## Two steps and one pocket {#sec:hel-one-pocket}

@fig:hel-enzyme-steps has the whole model. E is the enzyme with an empty pocket, S is the molecule that comes in, and ES is the pair.

::: figure fig:hel-enzyme-steps {fig=p4-11-enzyme-steps width=1}
The model in two steps. S comes into the pocket with $k_1$, and it can leave again with $k_{-1}$, or turn into P with $k_2$. Then the pocket is empty. A frame stands round each elementary step.
:::

In words: the pocket is empty and waits, or it is full and works. It can do one thing at a time. If there is little S, the enzyme waits most of the time, and twice the S halves the wait. If there is much S, the pocket is full as soon as it is empty. Then more S brings nothing, because nobody can work on two at once.

You see that nothing gets tired here. The enzyme works at its best speed when it is full. What stops is the *gain* from more S.

## The law in six lines {#sec:hel-six-lines}

P2 had this law, and there we made a short way of it (@der:cat-saturation). In 1913 Leonor Michaelis and Maud Menten found it with one assumption, in 1925 G. E. Briggs and J. B. S. Haldane with a better one [@briggs1925]. The better one is the steady state that you know from the wheel of the last chapter.

::: derivation der:hel-briggs-haldane (The law of an enzyme) {lean="none: a steady state is an approximation, and its limits are tested with numbers in this section"}
*Line 1. The balance of the pair.* ES comes in one way and goes in two. After a short first moment both are equal:
$$ k_1[\mathrm{E}][\mathrm{S}] = (k_{-1} + k_2)[\mathrm{ES}]. $$

*Line 2. Give the three constants one name:*
$$ K_\mathrm{M} = \frac{k_{-1} + k_2}{k_1}, \qquad\text{so}\qquad [\mathrm{E}][\mathrm{S}] = K_\mathrm{M}[\mathrm{ES}]. $$ {#eq:hel-km}

*Line 3. Count the enzyme.* It is empty or full, and nothing else:
$$ [\mathrm{E}] = [\mathrm{E}]_0 - [\mathrm{ES}]. $$

*Line 4. Put line 3 into line 2, and solve for the pair:*
$$ [\mathrm{ES}] = [\mathrm{E}]_0\,\frac{[\mathrm{S}]}{K_\mathrm{M} + [\mathrm{S}]}. $$ {#eq:hel-pair}

*Line 5. The product comes from the pair:* $r = k_2[\mathrm{ES}]$.

*Line 6. Put line 4 in. At the start, with little enzyme, the free S is nearly all the S that you put in:*
$$ r_0 = \frac{r_\mathrm{max}[\mathrm{S}]_0}{K_\mathrm{M} + [\mathrm{S}]_0}, \qquad r_\mathrm{max} = k_2[\mathrm{E}]_0. $$ {#eq:hel-briggs-haldane}
:::

::: figure fig:hel-derive-in-six-lines {fig=p4-11-derive-in-six-lines width=1}
The derivation as a map. One balance, one count, one rate. Cover the right side and do it again.
:::

Line 6 has the word "nearly" in it, and line 1 has "after a short first moment". These two words are the price of the law. Write them down with it.

::: law law:hel-briggs-haldane (The law of an enzyme and when it is fair) {lean="none: an approximation with a stated limit"}
An enzyme with one kind of pocket and one S follows @eq:hel-briggs-haldane, if

1. there is little enzyme: $[\mathrm{E}]_0 \ll K_\mathrm{M} + [\mathrm{S}]_0$;
2. the first moment is over, which takes about $1/(k_1(K_\mathrm{M} + [\mathrm{S}]_0))$;
3. it is still the start, so S has hardly fallen and there is little P.

At $[\mathrm{S}]_0 = K_\mathrm{M}$ the enzyme is half full, and the rate is half of $r_\mathrm{max}$.
:::

(Often $k_2$ is a mixture of several steps. Then it has the name $k_\mathrm{cat}$, and it is the number of turns that one full enzyme makes in a second.)

@fig:hel-curve-with-two-numbers shows where the two numbers sit in the curve. The curve comes near its top slowly. At $[\mathrm{S}] = 9K_\mathrm{M}$ it has 90 percent, and for 99 percent you need $99K_\mathrm{M}$. So nobody reads $r_\mathrm{max}$ from the last point.

::: figure fig:hel-curve-with-two-numbers {fig=p4-11-curve-with-two-numbers width=1}
The rate against S, both divided by the constant that belongs to them. The top is $r_\mathrm{max}$, and at $K_\mathrm{M}$ you are half way up. The dashed line is the slope of the start, $r_\mathrm{max}/K_\mathrm{M}$.
:::

It is a turn again! Take the two ends of @eq:hel-briggs-haldane and write one over it:
$$ t_\mathrm{turn} = \frac{[\mathrm{E}]_0}{r_0} = \frac{K_\mathrm{M}}{k_\mathrm{cat}[\mathrm{S}]} + \frac{1}{k_\mathrm{cat}}. $$ {#eq:hel-enzyme-turn}
The first part is the wait for S. The second is the work. More S cuts the first part and leaves the second. And the order in S is the share of the wait, $K_\mathrm{M}/(K_\mathrm{M}+[\mathrm{S}])$. It goes from one to zero, as in @sec:hel-who-waits.

::: example ex:hel-peroxide (The question from the first page)
You have peroxide of 3 percent. That is 30 g in a litre, or $30/34.0$ = 0.88 mol/L. In each cup you add 10 mL of water with yeast to 40 mL, so it becomes 0.71 mol/L. Say that the yeast is half full at 0.40 mol/L. (This number is invented. For your yeast nobody knows it before you measure.) What does doubling do?

From $[\mathrm{S}]$ to $2[\mathrm{S}]$ the law gives the factor
$$ \frac{r(2[\mathrm{S}])}{r([\mathrm{S}])} = 2\,\frac{K_\mathrm{M} + [\mathrm{S}]}{K_\mathrm{M} + 2[\mathrm{S}]}. $$

| Label of the peroxide | In the cup, mol/L | Factor in the rate |
| --- | --- | --- |
| 0.38 to 0.75 percent | 0.088 to 0.18 | 1.7 |
| 0.75 to 1.5 percent | 0.18 to 0.35 | 1.5 |
| 1.5 to 3 percent | 0.35 to 0.71 | 1.4 |

So the answer is *less than twice*, and less and less. And it never goes under one: a full enzyme does not get slower in this law. In a real cup it can, and @sec:hel-a-top says why.
:::

## When is the law fair? {#sec:hel-fair}

@fig:hel-four-curves has the four concentrations of a run, computed from the three steps with no approximation. Look at the first milliseconds. The pair builds up, and then it stays level while S falls slowly. *The steady state is this level piece.* It is not an equilibrium, for S runs through it all the time.

::: figure fig:hel-four-curves {fig=p4-11-four-curves-of-an-enzyme width=1}
E, ES, S and P against the time. Left: the first 40 milliseconds. Right: two minutes. Computed from the three steps, with invented constants: $k_1 = 10^6$ L/(mol s), $k_{-1} = k_2$ = 50 per second, $[\mathrm{S}]_0 = K_\mathrm{M} = 10^{-4}$ mol/L and a thousand times less enzyme.
:::

The first moment lasts 5 ms, and half of S is gone after 24 s. Between the two lies a factor of about five thousand. That is why you can say "start" and mean a minute.

What goes wrong with *much* enzyme? Then a good part of S sits in the pockets, and the free S is less than you put in. You can count this exactly.

::: example ex:hel-fair (How much enzyme is little?)
Let $[\mathrm{S}]_0 = K_\mathrm{M}$. The pairs take S out of the water. The exact count of ES solves a quadratic equation, and for little enzyme the start is lower than the law says by the fraction
$$ \text{error} \approx \frac{[\mathrm{E}]_0K_\mathrm{M}}{(K_\mathrm{M} + [\mathrm{S}]_0)^2}. $$ {#eq:hel-error}

| $[\mathrm{E}]_0/[\mathrm{S}]_0$ | Error of the law |
| --- | --- |
| 0.001 | 0.025 percent |
| 0.01 | 0.25 percent |
| 0.1 | 2.5 percent |
| 1 | 24 percent |

In the first three rows nobody could measure the error. In the last row the law is wrong. And it is not only $[\mathrm{S}]_0$ that counts. With $[\mathrm{S}]_0 = 10K_\mathrm{M}$ and as much enzyme as $K_\mathrm{M}$ the error is only 0.9 percent. That is why the condition has a sum in it.
:::

A test tube has nanomoles of enzyme and micromoles of S, so there the law is nearly always fair. A living cell can be full of enzyme, and there you must look (@fig:hel-is-it-fair).

::: figure fig:hel-is-it-fair {fig=p4-11-is-it-fair width=0.8}
How far the start lies under the law, against the amount of enzyme, for three amounts of S. Both axes go in powers of ten. Under the dashed line the error is less than one percent.
:::

In @fig:hel-saturate-it you can turn S and both numbers, and see the pockets fill.

::: figure fig:hel-saturate-it {fig=p4-11-saturate-it width=1 interactive=saturate-it}
Twenty enzymes at three amounts of S, and the point on the curve for each. In the reader you choose S, $K_\mathrm{M}$ and the amount of enzyme.
:::

## Two numbers from points that scatter {#sec:hel-three-ways-to-read}

You have eight rates at eight amounts of S. How do you get $r_\mathrm{max}$ and $K_\mathrm{M}$? For a hundred years people have turned the curve into a straight line first, because a ruler can do straight lines. There are two favourites:
$$ \frac{1}{r} = \frac{1}{r_\mathrm{max}} + \frac{K_\mathrm{M}}{r_\mathrm{max}}\,\frac{1}{[\mathrm{S}]}, \qquad \frac{[\mathrm{S}]}{r} = \frac{K_\mathrm{M}}{r_\mathrm{max}} + \frac{1}{r_\mathrm{max}}\,[\mathrm{S}]. $$ {#eq:hel-two-lines}

Both are true, as algebra. With points that scatter they are not equal at all. The first one turns the smallest rate into the largest number. *And the smallest rate is the one that you know worst.* So the worst point sits far out at the end of the line and pulls it where it wants.

::: figure fig:hel-three-ways-to-read {fig=p4-11-three-ways-to-read width=1}
Three ways to read the same invented points. Each rate has the same uncertainty $u$ = 3, on a top of 100. Left: the curve itself. Middle: $[\mathrm{S}]/r$ against $[\mathrm{S}]$. Right: $1/r$ against $1/[\mathrm{S}]$. The bars are the same $u$, turned by the algebra.
:::

How bad is it? We let a computer throw 3,000 such sets, all from $r_\mathrm{max}$ = 100 and $K_\mathrm{M}$ = 20, each point with a chance error of 3. The table has the middle two thirds of the answers.

| Way to read | $r_\mathrm{max}$, put in 100 | $K_\mathrm{M}$, put in 20 |
| --- | --- | --- |
| Curve, least squares | 97 to 103 | 18 to 22 |
| $[\mathrm{S}]/r$ against $[\mathrm{S}]$ | 97 to 104 | 18 to 24 |
| $1/r$ against $1/[\mathrm{S}]$ | 72 to 152 | 10 to 40 |

And in 8 of 100 sets the third way gives a *negative* top speed. So the rule is simple. Fit the curve. If you have only paper and a ruler, draw $[\mathrm{S}]/r$ against $[\mathrm{S}]$, as @lab:cat-invertase did. Use the third picture to *show* something, never to measure it.

And choose your S well. You need points under $K_\mathrm{M}$, where the slope tells, and points far above it, where the top tells. Eight points on the flat part know nothing about $K_\mathrm{M}$.

## One curve, three stories {#sec:hel-three-stories}

Here is a warning that is a hundred years old. Three pairs of people found the same curve, and each pair told another story about it (@fig:hel-two-histories).

::: figure fig:hel-two-histories {fig=p4-11-two-histories width=1}
Three stories, one curve. 1913: S and the pocket are in balance, and $k_2$ is slow. 1914: S comes in and never leaves again. 1925: neither is assumed. Only the meaning of the constant in the law is different.
:::

Michaelis and Menten said in 1913 that E, S and ES are in balance. Then the constant is $k_{-1}/k_1$. In 1914 Van Slyke and Cullen said that S never leaves once it is in. Then the constant is $k_2/k_1$. Briggs and Haldane showed in 1925 that both give the same formula, and that the true constant is the sum of the two, $(k_{-1}+k_2)/k_1$. They wrote it on two pages, and one of their sentences deserves a frame: from the course of the reaction you cannot tell how large $k_2$ is beside $k_{-1}$.

So $K_\mathrm{M}$ is *not* a measure of how tightly S sits in the pocket, unless you know that $k_2$ is small. It is the S at which the enzyme is half full while it works. A curve that fits does not say which story is right. It says which stories are still possible.

::: check chk:an-enzyme-that-is-full
1. An enzyme has $r_\mathrm{max}$ = 12 and $K_\mathrm{M}$ = 3 in some units. What is the rate at S = 1, at S = 3 and at S = 27?
2. How long is a turn of an enzyme with $k_\mathrm{cat}$ = 100 per second, when S is equal to $K_\mathrm{M}$? Which part of it is waiting?
3. You use twice the enzyme. Which of the two numbers changes?
4. Read $r_\mathrm{max}$ and $K_\mathrm{M}$ for both enzymes in @fig:hel-check-two-numbers. Which one is faster at small S?
:::

::: figure fig:hel-check-two-numbers {fig=p4-11-check-two-numbers width=0.8}
For check question 4. Two invented enzymes, the same amount of each.
:::
