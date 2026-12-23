---
title: A Line That Starts High
---

**A lab on paper.** You need graph paper, a ruler and an hour. No person has tested this page yet. We computed the numbers under "Compare" with a program. Two of the three sets are measured, one in 1935 [@hughes1935] and one in 1946 [@dostrovsky1946d]. The third set is simulated. A program made it from two constants of 1940 [@bateman1940] and a scatter of 3 %, so it tells you nothing new about the substance. It is there to train your eye.

## The question

Three flasks, three substances, three partners. For each of them somebody measured the rate constant with different amounts of the partner. Where does the line start, and how steep is it? Can you tell from these two things which streams run in the flask?

::: lab lab:sub-line-with-intercept (A line that starts high) {kind=data data=two-streams-simulated}

**Set A, measured.** 2-Iodooctane and iodide in propanone near 30 °C. The rate constant is that of the loss of the turn of the light, in $10^{-4}$ 1/s.

| Iodide, mol/L | 0.102 | 0.106 | 0.182 |
| ------------- | ------ | ------ | ------ |
| Constant | 2.79 | 2.90 | 4.67 |

**Set B, measured.** 1-Bromo-2,2-dimethylpropane and hydroxide in ethanol with 30 % water at 95 °C, in $10^{-7}$ 1/s.

| Hydroxide, mol/L | 0.015 | 0.075 | 0.200 |
| ------------- | ------ | ------ | ------ |
| Constant | 1.54 | 1.54 | 1.53 |

**Set C, simulated.** 2-Bromopropane and a base in ethanol with 20 % water at 55 °C, in $10^{-5}$ 1/s.

| Base, mol/L | 0 | 0.01 | 0.05 | 0.1 | 0.5 | 1.0 |
| ---------- | ------ | ------ | ------ | ------ | ------ | ------ |
| Constant | 0.246 | 0.297 | 0.475 | 0.696 | 2.53 | 4.99 |

**Your work.**

1. Draw each set on a graph of its own, with the constant upward. Let both axes start at zero.
2. Lay a ruler through the points of each set. Say for each line whether it starts at zero and whether it rises.
3. Which streams of @eq:sub-rate-sum do you see in each set?
4. In set C the first four points sit in one corner of the paper. Draw them again on a second graph that ends at 0.1 mol/L. What do you see now that you could not see before?
5. Read both constants of set C, each with its unit. Take the start from the second graph and the slope from the first one. Why this way round?
6. Compute the share of the stream with the base at 0.01, 0.05, 0.1, 0.5 and 1 mol/L. At which amount are the two streams equal?
7. Set A has only three points, and two of them lie close together. How well do you know where its line starts?

:::

## Compare

Do your own work first. @fig:sub-lab-three-lines has the graphs.

::: figure fig:sub-lab-three-lines {fig=o1-08-lab-three-lines width=1}
The three sets, and the corner of set C drawn again. The points of A and B are measured, and those of C are simulated.
:::

- **Set A.** It rises, and a line through zero fits all three points within 4 %. So nearly everything goes with the iodide.
- **Set B.** It is level. The rate does not need the hydroxide.
- **Set C.** It rises and starts high. Both streams are there.
- **The two graphs of C.** On the first graph the start looks like zero. On the second one the ruler meets the axis at 0.25. The points with much base fix the slope, for there a small fault of a point hardly turns the ruler. The points with little base fix the start.
- **The constants of C.** Each point is off by about 3 % of its own value, so the small values are known more closely. The program gave them more weight for this reason. Its best line starts at 0.247 and has the slope 4.62. So $k = 0.25 \times 10^{-5}$ 1/s and $k_2 = 4.6 \times 10^{-5}$ L/(mol s). The program had put in 0.237 and 4.75. A start between 0.23 and 0.26 and a slope between 4.5 and 4.9 are good.
- **The shares.** From the best line they are 16, 48, 65, 90 and 95 %. The numbers that the program had put in give 17, 50, 67, 91 and 95 %. The streams are equal at $0.247/4.62 = \qty{0.053}{mol/L}$, and the true place is 0.050.
- **The start of set A.** A ruler that may start anywhere meets the axis near 0.4, and not at zero. But three points, two of them close together, cannot fix it. And from @ex:sub-iodide-counts you know that this rate grows a little slower than the amount of iodide. This bends the line and lifts its false start. So the set says "mostly with the iodide" and does not say "only".

**What can you conclude?** The slope belongs to the stream that needs the partner, and the start belongs to the stream that does not. A rate at a single amount can never tell you both. And a line does not tell you who does the work in the other stream. In set C it can be the solvent from behind or a cation that waits, as @sec:sub-streams says.

## Change one thing

You may ask for one more flask of set A. Which amount of iodide do you choose, and why? (A small one, for example 0.01 mol/L. If the line starts at zero, the constant is near 0.26 there. If it starts at 0.4, the constant is above 0.6. These two are easy to tell apart. One more flask at 0.18 mol/L would teach you nothing about the start.)
