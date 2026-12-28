---
title: Half old, half new
---

One strand of DNA tells you the other one. You have used this many times by now. A stands opposite T, G stands opposite C, and if somebody hands you 5′-GATTAC-3′ you can write its partner without a second thought. So the plan for a copy seems plain. Open the helix, write a partner for each strand, done: two helices where there was one.

::: definition def:rpl-replication (Replication) {lean="none: a definition of a word, with nothing to prove"}
**DNA replication** is the making of two double helices of DNA with the same text from one. Each old strand is the mould, or *template*, for a new one.
:::

But stop here for a moment. In 1953 this was a guess, and a guess is cheap. How would you *find out* where the old strands go? You cannot see them. Old atoms and new atoms look the same.

## Three plans {#sec:rpl-three-plans}

Let us be fair and write down the other plans, too.

- *Whole.* The old helix makes a new one beside it and stays together. After one doubling there is one helix that is all old and one that is all new.
- *Half.* The strands part. Each of the two helices has one old strand and one new one.
- *Mixed.* The helix is cut into short pieces, and old and new pieces are put together again. Each strand is a patchwork.

::: figure fig:rpl-three-plans {fig=b3-04-three-plans width=1}
Three plans for a copy, after one and after two doublings. Dark is old, pale is new. Look at the row after one doubling: in which two plans do all helices have the same weight?
:::

All three give the right text in the end. The text cannot tell you which one is true. What you need is a label on the old atoms, one that can be weighed.

## The weight of a letter {#sec:rpl-weight}

Matthew Meselson and Franklin Stahl took nitrogen. Every letter has nitrogen, and nitrogen comes in two kinds that do not decay, ¹⁴N and ¹⁵N. The second one has one neutron more. A cell that lives on heavy nitrogen builds heavy DNA. The chemistry is the same, and the mass is not.

How much heavier is it? Less than one percent. Now somebody has to see one percent, and here is the clever part. Put a heavy salt of caesium into water and spin it fast for a long time. The salt crowds a little towards the bottom, so the liquid is a bit denser there than at the top. DNA in this liquid sinks where the liquid is lighter than itself and rises where it is heavier. It comes to rest at the one height where both are the same. So each kind of DNA makes a thin band at its own height. The two kinds of 1958 differed by 0.014 g/cm³ and stood well apart [@meselson1958].

::: example ex:rpl-heavy-by-how-much (Heavy by how much?)
Can we get this number from a formula? A pair of A and T has 7 nitrogen atoms, and a pair of G and C has 8. *E. coli* has 51 percent of G and C, so the mean is
$$ \qty{0.49}{} \times 7 + \qty{0.51}{} \times 8 = \qty{7.51}{} . $$
Each ¹⁵N is heavier by 0.997 g/mol, which makes 7.49 g/mol for a pair. In the caesium liquid every phosphate has a caesium ion beside it. A pair then has a mass of about 882 g/mol. The change is $7.49/882 = 0.85$ percent.

The extra neutrons take no space. So the density goes up by the same share. Light DNA has $\qty{1.71}{g/cm^3}$, and
$$ \qty{0.0085}{} \times \qty{1.71}{g/cm^3} = \qty{0.0145}{g/cm^3} . $$
The food of 1958 had 96.5 percent of the heavy kind and not 100. This brings the number down to 0.0140. *And the paper has measured 0.014.*
:::

## Two pictures {#sec:rpl-two-pictures}

Now the experiment. Cells grew on heavy nitrogen until all of their DNA was heavy. Then they got light nitrogen, ten times as much. From this moment every new strand was light. Samples were taken over four generations, and each one was spun for 20 hours.

At the start there was one band, at the heavy place. After *one* generation there was again one band. It was not at the heavy place and not at the light place. It stood between them, at 50 percent of the way, with an uncertainty of 2 percent.

Take the plans of @fig:rpl-three-plans and cross out what does not fit. The plan *whole* asks for two bands now, one heavy and one light. There is one. So this plan is out, and it took one picture.

But *half* and *mixed* both give one band in the middle. So wait one more generation. The plan *mixed* thins the old atoms out evenly: again one band, now at a quarter of the way. The plan *half* gives two bands, one still in the middle and one at the light place. The second picture had two bands, and they were just as strong. *Mixed* is out as well.

::: figure fig:rpl-bands {fig=b3-04-bands-of-1958 width=1}
The bands after 0 to 4 doublings, computed for the plan *half*. The middle band never goes away. It gets a smaller part of the whole each time, because the light DNA grows and it does not.
:::

::: definition def:rpl-semiconservative (Semiconservative replication) {lean="none: a definition of a word, with nothing to prove"}
**Semiconservative replication** is copying in which each new double helix has one whole strand of the old helix and one new strand. "Semi" is half, and "conservative" says that this half is kept.
:::

::: example ex:rpl-bands (Count the old strands)
Begin with one heavy helix. It has two heavy strands, and there will never be more than these two. After $n$ doublings there are $2^n$ helices. Two of them have a heavy strand, and so the share of the middle band is
$$ \frac{2}{2^n} . $$
For $n = 1, 2, 3, 4$ this is 100, 50, 25 and 12.5 percent. The rest is light.

*Check.* How many heavy strands are there after four doublings? 16 helices, 12.5 percent of them are two, and each has one. Two. The books close.
:::

This is an uncommonly clean piece of work. Look at how little it needed: one label, one property that can be measured, and three plans that were written down *before* anybody looked. Without the list of plans the bands are only pretty lines.

## When the cells are not in step {#sec:rpl-not-in-step}

A real culture is no company of soldiers. When you take a sample after half a generation, some cells have already copied their DNA and others have not. Then you see two bands, the heavy one and the middle one. The heavy one fades while the middle one grows.

One can compute this. After $g$ generations the amount of DNA has grown to $2^g$ times. For $g$ below 1 the share of the heavy band is $2^{1-g} - 1$. From $g = 1$ on, the share of the middle band is $2^{1-g}$. (The problem @exr:rpl-one-in-ten goes further with this.)

::: figure fig:rpl-slide {fig=b3-04-slide-the-doublings interactive=slide-the-doublings width=1}
The shares of the three kinds of DNA against the number of generations. On the screen you move the time, and the bands in the tube change with it. The heavy kind has gone after one generation. The middle kind never goes.
:::

In @lab:rpl-bands-of-1958 you compare these curves with seven shares that we read from the paper.

::: check chk:rpl-start-in-light
::: figure fig:rpl-check-light {fig=b3-04-check-start-in-light width=1}
The experiment the other way round. The cells grew on light nitrogen and are moved to heavy nitrogen.
:::

1. Which of the pictures a to d in @fig:rpl-check-light shows the DNA after one generation?
2. Which one shows it after two?
3. One of the pictures would speak for the plan *whole*. Which one?
:::
