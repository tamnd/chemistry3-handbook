---
title: First seen in cycle three
---

A primer says where a copy *begins*. But who says where it ends? Nothing in the glass is a full stop. The enzyme writes until the pattern is at its end, or until the next heat stops it. So let us follow each strand by hand. It is the best quarter of an hour that you can spend with this method.

## Every strand by hand {#sec:pcr-every-strand}

Begin with one double strand that is much longer than the text we want.

*Cycle 1.* The strands part. The right primer sits on the lower strand, and the enzyme writes to the end of the pattern, far beyond the text. The left primer does the same on the upper strand. The new strands have *one* set end, the one with the primer. The other end is anywhere. Call them long ones.

*Cycle 2.* All four strands part, and all four get a primer. The two old strands give two more long ones. But look at the long ones of cycle 1. When a long strand is the pattern, the enzyme writes towards the end where the first primer sits. *There the pattern stops.* So the new strand has a primer at its beginning and stops at the other primer's place. It has two set ends. This is a short one. There are two of them, and each still lies on a long pattern.

*Cycle 3.* Now short strands are patterns too. A short one gives a short one, and the two lie together: for the first time there is a *double strand with both ends set.* There are two of them.

::: figure fig:pcr-cycle-three {fig=b3-12-first-seen-in-cycle-three interactive=first-seen-in-cycle-three width=1}
All strands of three cycles from one double strand. Grey are the two old strands, pale the long ones with one set end, and dark the short ones with two set ends.
:::

So the riddle has a small answer. *Nobody tells the enzyme where to stop. The copy stops at the place where the pattern began, and the pattern began with a primer.* The full stop of one strand is the first letter of the other.

::: remark rem:pcr-not-the-whole-dna
Does PCR copy all the DNA in the glass? The old strand is long, and it is read again in each cycle. But it is read *twice* in each cycle, once for each strand, and no more. Only what lies between the two primers doubles.
:::

## Count them {#sec:pcr-count-them}

How many of each kind are there after $n$ cycles? The old strands are always two. Each cycle writes two new long ones from them, so there are $2n$ long ones. In all there are $2 \times 2^n$ strands. The rest is short.

::: law law:pcr-short-ones (The short ones win) {lean="none: a count by hand, done again by a program that follows each strand"}
Begin with one double strand, and let every strand be copied in every cycle. After $n$ cycles there are $2^n$ double strands, and
$$ 2^n - 2n $$ {#eq:pcr-short-ones}
of them have both ends set by the primers.
:::

::: example ex:pcr-count-the-short-ones (One to six cycles)
Put the numbers in.

| Cycles | Double strands | Both ends set | Long ones, single strands |
| ---: | ---: | ---: | ---: |
| 1 | 2 | 0 | 2 |
| 2 | 4 | 0 | 4 |
| 3 | 8 | 2 | 6 |
| 4 | 16 | 8 | 8 |
| 5 | 32 | 22 | 10 |
| 6 | 64 | 52 | 12 |

After ten cycles it is 1004 of 1024. After thirty cycles there are more than a thousand million double strands, and only 60 of them have a long strand in them.
:::

::: figure fig:pcr-long-and-short {fig=b3-12-long-and-short width=1}
Long and short single strands from one double strand. The long ones grow along a line and the short ones by doubling. Each step of the scale is ten times the one below.
:::

Sixty in a thousand million: that is why you see *one length* at the end, and not a smear of all lengths. Two kinds of growth ran side by side. One added the same number each time, and the other one doubled. Doubling always wins, even when it starts late.

::: figure fig:pcr-check-four {fig=b3-12-check-count-cycle-four width=1}
A pattern from the third cycle. Which new strand does each of these give?
:::

::: check chk:pcr-count-four
1. The upper pattern in @fig:pcr-check-four is a long strand. Is its copy long or short?
2. The lower pattern is a short strand. Is its copy long or short?
3. After the fourth cycle there are 32 single strands. How many are old, how many long, how many short?
4. Suppose that the two primers point *away* from each other. What do you get after four cycles?
:::

## The number that surprises {#sec:pcr-thirty}

Now forget the few long ones. If every strand is copied, the number doubles in each cycle. If one strand in ten misses its turn, it grows by 1.9. This looks like a small difference.

::: definition def:pcr-yield (Yield of a cycle) {lean="none: a definition, with nothing to prove"}
The *yield* $y$ of a cycle is the share of the double strands that is copied in it. With $y = 1$ the number doubles. With $y = 0$ nothing happens. Many papers write $E = 1 + y$ and call it the efficiency, or they call $y$ so. Always look which of the two is meant.
:::

::: derivation der:pcr-growth (How the copies grow)
Before a cycle there are $N$ double strands. A share $y$ of them is copied, so $yN$ are added. After it there are $N + yN = N(1 + y)$. Do this $n$ times, beginning with $N_0$:
$$ N_n = N_0\,(1 + y)^n . $$ {#eq:pcr-growth}
One thing went in without a word: that $y$ is the same in each cycle. This is true while nothing in the glass runs short.
:::

::: example ex:pcr-thirty-cycles (One molecule, thirty cycles)
Put $N_0 = 1$ and $n = 30$ into @eq:pcr-growth.

| Yield | Factor in a cycle | After 30 cycles |
| ---: | ---: | ---: |
| 1 | 2 | $1.07 \times 10^9$ |
| 0.9 | 1.9 | $2.3 \times 10^8$ |
| 0.8 | 1.8 | $4.6 \times 10^7$ |

A yield of 0.9 sounds like nine tenths of the best result. It gives *one fifth*. A yield of 0.8 gives one part in 24. A small loss in each step is a large loss after thirty steps.
:::

::: figure fig:pcr-growth {fig=b3-12-one-to-thousand-million width=1}
Growth from one molecule with three yields. On this scale each of them is a straight line, and the slope tells the yield.
:::

The first paper of 1985 had 220,000 times in its abstract, and that was a sensation [@saiki1985]. How many perfect doublings is it? Since $2^{18} = 262{,}144$, it is a little less than eighteen.
