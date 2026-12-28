---
title: How sure is twenty letters?
---

In Chapter 12 we asked how long a primer must be to find one place in our genome. The same question comes back here with a sharper edge. A primer at a wrong place does nearly nothing. A *cut* at a wrong place is a cut.

## An exact match by chance {#sec:cpr-exact-by-chance}

Let us first be strict. All twenty letters must fit, and the two fixed letters must stand beside them.

::: example ex:cpr-chance-of-a-match (Twenty letters and two)
**At how many places of our genome does a given text of twenty letters stand by chance, with GG beside it?** *Sort the places in two steps, first by the two letters and then by the twenty.*

*The places.* One set of our chromosomes has $3.055\times10^{9}$ pairs. The text can stand on either strand, so there are $6.11\times10^{9}$ places.

*The first step.* One place in 16 has GG at the right distance. That leaves $3.8\times10^{8}$.

*The second step.* Each letter fits by chance once in four times, and twenty letters together once in $4^{20}=1.1\times10^{12}$ times. So we expect
$$ \frac{\qty{3.8}{}\times10^{8}}{\qty{1.1}{}\times10^{12}} = \qty{3.5}{}\times10^{-4} $$
places.

*What does it mean?* You would have to search 2900 such genomes to find one place by chance. *Against an exact match by chance, twenty letters are enough.*
:::

::: figure fig:cpr-one-in-sixteen {fig=b3-14-one-in-sixteen width=1}
Places that are left over in our genome, computed for a text of chance. The two fixed letters take away fifteen of sixteen. Each ten letters of the guide divide the rest by a million.
:::

Does that settle the matter? It settles one half of it. A genome is not a text of chance. Some pieces stand in it a hundred thousand times, and genes have relatives that look like them. For such a text the sum above is useless, and one must search the real genome.

The other half is worse. The sum is about a strict protein. *Is Cas9 strict?*

## One letter wrong {#sec:cpr-one-letter-wrong}

It is not. In 2013 a group tested more than 700 guides on human cells. Cas9 let wrong letters pass, and how many it let pass depended on their number, on their place and on their neighbours [@hsu2013]. So the honest question is another one: *at how many places does the text stand nearly?*

Try to guess first. Twenty letters, and one of them may be wrong. Are there twice as many places as before, twenty times, or more?

::: derivation der:cpr-near-matches (Places with at most $m$ wrong letters) {lean="none: a sum of chances for a text whose letters are drawn at random"}
Take a guide of $k$ letters. *How many texts differ from it in exactly one letter?* You can choose the place in $k$ ways, and at this place three other letters can stand. That makes $3k$ texts.

*In exactly two letters?* There are $k(k-1)/2$ pairs of places, and at each of the two places three other letters. That makes $9k(k-1)/2$ texts.

Go on in this way. With exactly $i$ wrong letters there are $\binom{k}{i}\,3^{i}$ texts. Here $\binom{k}{i}$ is the number of ways to choose $i$ places among $k$.

Each of these texts has the same chance as the right one, $1/4^{k}$. So we add up the texts and multiply by the places. In a DNA with $N$ pairs there are $2N$ places on two strands, and one in 16 of them has GG beside it:

$$ E = \frac{2N}{16}\cdot\frac{1}{4^{k}}\sum_{i=0}^{m}\binom{k}{i}\,3^{i} $$ {#eq:cpr-near-matches}

Three things are assumed. All four letters are equally frequent, neighbours know nothing of each other, and the protein lets all texts with at most $m$ wrong letters pass and no other one. None of the three holds exactly, and the third is the weakest. The next section is about it.
:::

::: example ex:cpr-near-matches (How fast does the number grow?)
**How many places do we expect in our genome for a guide of twenty letters, with at most none, one, two or three wrong letters?** *Put $k = 20$ into @eq:cpr-near-matches.*

| Wrong letters, at most | Texts that pass | Expected places |
| ---: | ---: | ---: |
| 0 | 1 | 0.00035 |
| 1 | 1 + 60 = 61 | 0.021 |
| 2 | 61 + 1710 = 1771 | 0.62 |
| 3 | 1771 + 30,780 = 32,551 | 11 |

*Check one step.* For two wrong letters there are $20\times19/2 = 190$ pairs of places, and $190\times9 = 1710$. Good.

*What does it mean?* The first wrong letter does not double the number of places. It multiplies it by 61. With two we are close to one place, and with three we expect eleven. *The danger does not come from chance. It comes from forgiveness.*
:::

::: figure fig:cpr-near-matches {fig=b3-14-near-matches interactive=near-matches width=1}
Expected places by chance in our genome for guides of different lengths, computed with @eq:cpr-near-matches. Each line stands for one count of wrong letters that are let through. The dashed line is one place.
:::

Play with @fig:cpr-near-matches. Take the phage lambda with its 48,502 pairs. Even a careless protein is safe there, for the text is so short. A bacterium guards a small house. *We ask the same guard to watch a house that is more than six hundred times bigger.*

And how about a longer guide? Each more letter gives a factor of four on paper. But the protein holds only about twenty pairs, and a longer text also has more places for a wrong letter that is forgiven.

## Near or far {#sec:cpr-near-or-far}

You set wrong letters in @fig:cpr-helix-opens. Near the GG they weighed more than at the far end. That was a drawing. *Is it also true?*

The group of Sternberg tested it with short pieces of DNA that competed for the protein [@sternberg2014]. Two results stand against each other.

- The first *two* letters beside GG are wrong, and the other eighteen fit. The protein did not hold this DNA at all.
- The wrong letters stand at the far end. The protein held this DNA well, as soon as about twelve letters beside the GG fitted.

Eighteen good letters are worth nothing, and twelve are enough. This looks like madness if you think of the guide as a word that is compared as a whole. It is plain if you think of a *zip*. The zip begins at one end. A bad tooth at the beginning keeps it shut, and the good teeth behind it are never asked.

::: figure fig:cpr-near-or-far {fig=b3-14-wrong-letter-near-or-far width=1}
The same number of good letters, and two different ends. Above, the wrong letters stand beside GG and the helix stays shut. Below, they stand at the far end, and the protein holds the DNA. The words tell measured results [@sternberg2014]; the letters are invented.
:::

Do not make a rule for all cases out of this. To *hold* a DNA is not yet to *cut* it. In the test of 2013, too, a wrong letter weighed more near GG, but the letters themselves and their neighbours also counted [@hsu2013]. There are tables and programs for it, and people have built proteins that forgive less. None of them says "never". So whoever cuts must look afterwards where else it was cut. *A sum on paper is a warning, and a measurement is an answer.*

::: law law:cpr-order-of-asking (What is asked first weighs most) {evidence=xp:cpr-two-wrong-letters lean="none: a finding about one kind of protein"}
A text that is compared step by step from one end is judged mostly by its first letters. A wrong letter at the beginning ends the comparison, and one at the end comes too late to do so.
:::

::: experiment xp:cpr-two-wrong-letters (Eighteen good letters that nobody read)
**Question.** Does it matter where a wrong letter stands?

**Set-up.** Cas9 with its guide gets a DNA that fits, and beside it another DNA in excess, with wrong letters at one of the two ends. If the second DNA holds the protein, the first one is cut more slowly.

**Result.** With wrong letters at the far end, the second DNA held the protein well. With two wrong letters right beside GG it was as if it were not there [@sternberg2014].

**What it shows.** The comparison begins at GG. **What it does not show.** How often a held DNA is also cut.
:::

::: check chk:cpr-is-it-exact
::: figure fig:cpr-check-exact {fig=b3-14-check-is-it-exact width=1}
Expected places in our genome for a guide of twenty letters, against the number of wrong letters that are let through. Computed; each step of the scale at the left is a factor of 100.
:::

1. Read @fig:cpr-check-exact. From which number of wrong letters on do you expect more than one place?
2. The step from 0 to 1 is a factor of 61. Is the step from 3 to 4 bigger or smaller? What is the reason?
3. Somebody says: "My guide has no second exact match in the genome, so there is only one cut." What do you answer?
:::
