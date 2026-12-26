---
title: What Fifty Steps Leave
---

**A lab on paper.** You need a pencil, a ruler, a calculator with a logarithm, and squared paper. The accounts in Table 2 come from two texts about the history of peptides, and we typed them from there [@mitchell2007; @purduepeptide2026]. No person has done this lab yet.

## The question

People who make chains like to tell the yield of one step. People who need the chains ask what is in the flask at the end. The two numbers belong together by @eq:ser-chain-yield. Can you read the first number from the second one? And do the numbers in real accounts fit together?

## Four lines and five points {#sec:ser-lab-steps}

::: lab lab:ser-fifty-steps (Read the yield of one step from the end of the story) {kind=data data=chain-yields}

*Table 1. The share of good chains, computed from $Y = y^n$. Two fields are empty.*

| Steps $n$ | $y = 0.90$ | $y = 0.95$ | $y = 0.99$ | $y = 0.995$ |
| ------ | ------ | ------ | ------ | ------ |
| 10 | 35 % | 60 % | 90 % | 95 % |
| 20 | 12 % | 36 % | 82 % | 90 % |
| 50 | 0.5 % | 7.7 % | 61 % | ______ |
| 100 | 0.003 % | 0.6 % | ______ | 61 % |

*Table 2. Five accounts. The links are one less than the units.*

| Account | Units | Links | Share at the end |
| ------------------------------------- | -------- | -------- | ---------------- |
| A: a peptide in a flask, cleaned after each step | 5 | 4 | 7 % |
| B: oxytocin in a flask, a later and better way | 9 | 8 | 38 % |
| C: bradykinin on beads, the first time | 9 | 8 | 32 % |
| D: bradykinin on beads, later | 9 | 8 | 68 % |
| E: ribonuclease on beads | 124 | 123 | 17 % |

**Your work.**

1. **Two empty fields.** Fill them in Table 1.
2. **Make it straight.** Draw the number of steps to the right, from 0 to 100, and $\log_{10} Y$ upwards, from 0 down to −2.5. Draw the four rows as points. Why does each yield give a straight line through zero?
3. **What the slope says.** Read the slope of the line for $y = 0.95$. Turn it back into $y$.
4. **A chain of a hundred steps.** You want half of the chains to be good. Draw the line that you need, and compute its $y$. Which $y$ would do for a tenth?
5. **Real accounts.** Compute the mean $y$ of one link for A to E. Order them.
6. **A sentence under the lamp.** One of the texts says that E had 369 chemical reactions, that the yield at the end was 17 %, and that each step gave more or less 99 %. Compute $0.99^{369}$. Which $y$ for one reaction fits to 17 %? Is the sentence wrong?
7. **A number that is not there.** In 1965 a group in China made insulin from its units. The account that we read tells of more than 200 steps and of crystals at the end. It gives no share for the whole way [@sun2015]. What would $0.95^{200}$ be? Why must you *not* use this formula here? (The two chains were made from pieces, and the pieces were joined later.)

**What you should see.** The logarithm makes a straight line of a loss that repeats, and a few small words such as "more or less" can hide a factor of seven.
:::

## If your points do not fit

If your lines bend, you have drawn $Y$ and not its logarithm. If the logarithm of 7 % comes out positive, you have used 7 and not 0.07. If E falls far below your sheet, look at the axis to the right: 123 is beyond 100, and you have to make the line longer or compute.

## The answers to the steps

Stop here if your own answers are not on paper yet.

*Step 1.* $0.995^{50} = 78$ % and $0.99^{100} = 37$ %.

*Step 2.* $\log_{10} Y = n \log_{10} y$. The logarithm of $y$ is a fixed number, so this is a line through zero with this slope. The four slopes are −0.0458, −0.0223, −0.00436 and −0.00218 for each step.

*Step 3.* For example, from 0 to 100 steps the line falls to −2.23. So $\log_{10} y = -0.0223$, and $y = 0.95$.

*Step 4.* For a half: $0.5^{1/100} = 0.9931$, so 99.3 %. For a tenth: $0.1^{1/100} = 0.977$, so 97.7 %.

*Step 5.* A: $0.07^{1/4} = 0.51$. B: $0.38^{1/8} = 0.89$. C: $0.32^{1/8} = 0.87$. D: $0.68^{1/8} = 0.95$. E: $0.17^{1/123} = 0.986$. The order is A, C, B, D, E. The longest chain has the best links, and it must have. With the links of D, a chain of 124 units would give 0.3 %.

*Step 6.* $0.99^{369} = 2.5$ %. That is seven times less than 17 %. The yield that fits is $0.17^{1/369} = 0.9952$, so 99.5 %. The sentence is not wrong, because "more or less 99 %" may well mean 99.5 %. But if you compute with it, you are wrong by a factor of seven. Ask for one more figure when a number stands under a power.

*Step 7.* $0.95^{200} = 0.0035$ %. The formula is for a chain that grows link after link. When pieces are made side by side and joined later, not every step works on the same chain. The steps in the *longest line* count, and the others do not. In the problems you compute how much this helps. The honest answer about the share is: we do not know it.

One warning belongs to E. How do you count a "good" chain of 124 units when a chain with one unit missing looks nearly the same? In those years nobody could be sure. A later account of the same work measured how well the product did its job, and it came to 78 % of the natural enzyme [@gutte1971]. A yield at the end is only as good as the test that says "good".
