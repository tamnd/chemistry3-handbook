---
title: Is one percent enough?
---

A good chemist reads the paper of 1944 and says: "Your DNA is 99 percent pure. I believe it. And the gene is in the last percent." Is this person only stubborn? Alfred Mirsky worked in the same institute, and he said it aloud: the effect may come from a tiny rest of protein [@cobb2016]. Let us count before we smile.

## Count the rest {#sec:tfp-count-the-rest}

::: example ex:tfp-one-percent (The last percent)
A glass holds $\qty{1}{\micro g}$ of DNA. One percent of it is protein, with 30,000 g/mol. How many molecules of protein are this?

The protein has a mass of $\qty{1e-8}{g}$. So
$$ N = \frac{\qty{1e-8}{g}}{\qty{30000}{g/mol}} \times \qty{6.022e23}{mol^{-1}} = \qty{2.0}{} \times 10^{11} . $$

*Two hundred billion.* And how many molecules of DNA are in the glass? Say that a thread has 5000 pairs of 617 g/mol each. Then one microgram has
$$ N = \frac{\qty{1e-6}{g}}{5000 \times \qty{617}{g/mol}} \times \qty{6.022e23}{mol^{-1}} = \qty{2.0}{} \times 10^{11} . $$
It is the same number. One percent by *mass* is here one to one by *number*, for a protein is light beside such a thread.
:::

This is the point of the critic. Suppose that a million cells swim in the glass. Then there are 200,000 molecules of the unknown protein for each cell. An enzyme does its work a thousand times in a second, and one molecule can be enough to start something. A gene needs only one copy in a cell. So the doubt was fair. *Percent of mass is the wrong ruler when one molecule can do the work.*

::: figure fig:tfp-rest {fig=b3-01-the-rest-of-one-percent width=1}
On the left a hundred dots for the mass, and one of them is protein. On the right the same glass by number of molecules: for each thread of DNA there is one molecule of protein.
:::

How far must you go until the critic is silent? Look at @fig:tfp-how-pure. Each step to the right takes away nine tenths or more of the rest, and still billions are left. No purity on this graph brings the number down to one.

::: figure fig:tfp-how-pure {fig=b3-01-how-pure-is-pure width=1}
Molecules of a protein of 30,000 g/mol in one microgram of DNA. Each line on the left scale is ten times the one below. Computed for this page.
:::

## Weigh two elements {#sec:tfp-two-elements}

How does one find a rest of protein at all? An old way is to measure two elements. Protein has about 16 percent of nitrogen and no phosphorus. DNA has both.

::: example ex:tfp-nitrogen-and-phosphorus (Nitrogen for each phosphorus)
Take DNA with 40 percent G and C. A pair of A and T has $5 + 2 = 7$ nitrogen atoms, and a pair of G and C has $5 + 3 = 8$. A pair has two phosphorus atoms. So for each phosphorus atom there are
$$ \frac{\qty{0.6}{} \times 7 + \qty{0.4}{} \times 8}{2} = \qty{3.70}{} $$
nitrogen atoms. In grams this is $3.70 \times 14.01/30.97 = 1.67$ to 1.

*With protein in it.* Such DNA is 16.8 percent nitrogen and 10.0 percent phosphorus. Mix 95 parts of it with 5 parts of protein. The nitrogen is $0.95 \times 16.8 + 0.05 \times 16 = 16.8$ parts and the phosphorus $0.95 \times 10.03 = 9.53$ parts. The ratio is 1.76.
:::

::: figure fig:tfp-ratio {fig=b3-01-nitrogen-to-phosphorus width=1}
Grams of nitrogen for each gram of phosphorus in mixtures of DNA and protein. Computed for DNA with 40 percent G and C.
:::

Five percent of protein moves the ratio from 1.67 to 1.76. A careful laboratory sees this. And one percent? It moves the ratio to 1.69, about one part in a hundred. That is as much as you get when the DNA has 48 percent G and C and not 40. So this test finds a dirty sample, but it cannot say that the last percent is clean. Every test has such a floor. *A test that finds nothing tells you how good the test is.* That is what the careful words "within the limits of the methods" mean.

## A better question {#sec:tfp-better-question}

There is another way out, and you know it from Volume B1. Do not ask how pure the sample is. Ask what happens to the *activity* while it gets purer (@sec:wgh-how-active). If the work is done by the rest, each step that takes the rest away also takes work away. The purest sample is then the weakest. If the work is done by the DNA, then one gram gets better with each step, up to an end where it stays constant.

Rollin Hotchkiss went after the rest itself. He broke the active DNA into its units and searched for amino acids. He did find nitrogen of amino acids, enough for 0.5 percent of protein. Then he found where it came from. All of it was glycine, and the glycine came from adenine, which falls apart a little when the DNA is broken into its units. By 1949 he could say that protein was at most 0.02 percent [@witkin2005]. In our microgram this is still $4 \times 10^{9}$ molecules. But the liquid worked as before, with fifty times less of the suspect than one percent.

Did this end the debate? For many it did, but not for all. In 1961 an article in a leading journal still called it possible that genes are protein [@cobb2016]. What changed the minds was not one perfect test. It was a second kind of experiment, with another living thing and another kind of mistake.

::: check chk:tfp-the-ratio
::: figure fig:tfp-check-ratio {fig=b3-01-check-the-ratio width=1}
The line of @fig:tfp-ratio once more, with three samples on it.
:::

1. Read from @fig:tfp-check-ratio how much protein sample B has.
2. Sample A has the ratio of pure DNA. Can it hold half a percent of protein?
3. Sample C is pure RNA with 40 percent G and C. Why does this test take it for DNA?
:::
