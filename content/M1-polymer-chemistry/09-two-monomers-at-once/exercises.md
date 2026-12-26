---
title: Problems
---

Our *model pair* has the ratios 4 and 1/4. Monomer 1 is always the first one named. A mixture of 0.30 has 30 units of monomer 1 in 100.

## First steps

::: exercise exr:cop-first-chains {level=1 kind=computation views=true}
Styrene and methyl methacrylate at 80 °C have two ratios of 0.44.

1. What do the first chains look like from a mixture with 0.20 styrene?
2. And from 0.50? Look first and compute then.
3. Say *without* a new calculation what comes from 0.80.
4. Draw twelve beads for a first chain from 0.20. What do you have to decide by lot, and what not?
:::

::: exercise exr:cop-a-ratio-of-zero {level=1 kind=context}
1. A ratio $r_1$ is zero. What does this say about an end A?
2. Both ratios are zero. What chain do you get from equal amounts? And from nine parts A and one part B?
3. What happens in the second case when all B is used up?
4. Can a ratio be smaller than zero? Can a paper print $0.20 \pm 0.21$?
:::

::: exercise exr:cop-read-three-curves {level=1 kind=data}
Use @fig:cop-three-pairs, and no equation.

1. Which mixture of methyl methacrylate and the itaconate gives chains with a share of 0.60?
2. Which pair gives nearly the same chain from nearly every mixture?
3. For which pair would you call the mixture a good guess of the chain?
4. One curve cuts the diagonal inside the square. Read off the place.
:::

::: exercise exr:cop-two-runs {level=1 kind=computation}
Methyl methacrylate and dibutyl itaconate have the ratios 3.53 and 0.38. The mixture has 0.60 of the first.

1. How long is the mean run of each kind?
2. Get the composition of the chain from these two numbers and nothing else.
3. Check it with @eq:cop-mayo-lewis.
4. The mixture drifts to 0.30. Which of the two runs becomes longer?
:::

## With pencil and ruler

::: exercise exr:cop-count-a-strip {level=2 kind=data views=true}
::: figure fig:cop-problem-strip {fig=m1-09-problem-strip-of-chains width=1}
Three chains from one flask, thirty units each. The mixture had as many A as B. Drawn by lot from two ratios that we do not tell you.
:::

A paper can also find ratios from the *order* and not from the composition. Do it with @fig:cop-problem-strip.

1. Go along each chain and count the neighbours: A after A, B after A, A after B, B after B. Each chain has 29 pairs of neighbours.
2. What is the best guess of $r_1$? Of $r_2$?
3. What share of A do the chains have? Does it fit your two ratios?
4. Which of your two ratios is less sure, and why?
:::

::: exercise exr:cop-who-has-a-crossing {level=2 kind=derivation}
1. Show from @eq:cop-quotient that the chain is like the mixture only at $f_1/f_2 = (1 - r_2)/(1 - r_1)$.
2. For which pairs of ratios does this give no place inside the square?
3. Where is the crossing for the ratios 0.5 and 0.8?
4. Take two ratios with the product 1, not both 1. Have they a crossing?
5. A plant starts a little beside the crossing of a pair with two ratios below 1. Does the drift lead to the crossing or away from it?
:::

::: exercise exr:cop-keep-it-constant {level=2 kind=computation}
You want chains of methyl methacrylate and dibutyl itaconate (3.53 and 0.38) with as many units of the one as of the other. This is a problem for paper only.

1. Show that a chain of half and half needs the quotient $f_1/f_2 = \sqrt{r_2/r_1}$ in the mixture.
2. How much methyl methacrylate has the mixture?
3. You want it to stay so. In what proportion must the two flow in?
4. Somebody lets them flow in with the proportion of the *mixture*. Which way does the mixture go?
:::

::: exercise exr:cop-two-humps {level=2 kind=context}
::: figure fig:cop-problem-humps {fig=m1-09-problem-two-peaks width=1}
All chains of our model pair after 99 of 100 units have reacted, sorted by their share of A. At the start there was as much A as B.
:::

1. The mean of all chains is close to 0.50. How many units are in the class around it?
2. There are two hills in @fig:cop-problem-humps. When was each one made?
3. A laboratory measures only the mean, and says: "Half A and half B, as ordered." What would you ask it to measure in addition?
4. Compare with @fig:cop-mean-hides. What has come between 90 % and 99 %?
:::

::: exercise exr:cop-a-chain-in-turn {level=2 kind=computation}
Styrene ($\ce{C8H8}$, $\qty{104.15}{g/mol}$) and maleic anhydride ($\ce{C4H2O3}$, $\qty{98.06}{g/mol}$) build a chain in turn.

1. How many units of each kind are in 100 g of it? (Leave the ends out.)
2. What part of the mass is styrene?
3. One hundred chains of the same plastic together have $2.0 \times 10^{5}$ units. How many units has the mean chain?
4. Why is the answer to 1 the same for long and for short chains?
:::

## An evening's work

::: exercise exr:cop-derive-it {level=3 kind=derivation}
Derive the equation of the first chains yourself, with the book closed. You have four steps with the constants $k_{11}$, $k_{12}$, $k_{21}$ and $k_{22}$. The first figure names the end and the second one the monomer.

1. Write how fast each monomer goes into the chains.
2. The numbers of the two kinds of ends hold steady. Write this as an equation.
3. Divide, and get @eq:cop-quotient.
4. Where did you use that the chain is long? Where that only the last unit counts?
5. The temperature goes up, and all four constants become three times as large. What happens to the first chains?
:::

::: exercise exr:cop-error-at-the-end {level=3 kind=computation}
Take a pair like our model pair, with $r_2 = 1/r_1$. But now $r_1$ is only known as $4.0 \pm 0.5$. Start with equal amounts.

1. Put $r_1$ in place of 4 in @eq:cop-fourth-power. Why is this right for such a pair?
2. Three quarters of B have reacted. How much A is left for 3.5, for 4.0 and for 4.5?
3. What is the share of A in the chains of this moment? Give it for the three values.
4. The error of $r_1$ is 12 %. How large is the error of the last chains? Where does the rest come from?
:::

::: exercise exr:cop-one-false-point {level=3 kind=data}
::: figure fig:cop-problem-unknown {fig=m1-09-problem-unknown-pair width=1}
Six points of a pair that we made up. One of them was set wrong on purpose.
:::

The points of @fig:cop-problem-unknown are 0.10 and 0.21, 0.25 and 0.43, 0.40 and 0.47, 0.55 and 0.72, 0.70 and 0.83, 0.85 and 0.92 (mixture first).

1. Can you see the false one with the naked eye?
2. *One* point cannot give two ratios. But it gives a straight line of pairs that fit it. Show that this line is
$$ r_2 = \frac{f^2 (1 - F)}{F (1 - f)^2}\, r_1 + \frac{f (1 - 2F)}{F (1 - f)} , $$
with $f$ and $F$ of this point.
3. Compute the line for each point and draw all six into one drawing, $r_1$ to the right from 0 to 4, $r_2$ upwards from 0 to 2.
4. Where do they meet? Which one does not?
5. What does the drawing say about the leash of @sec:cop-lab-found?
:::

::: exercise exr:cop-a-nitroxide {level=3 kind=context}
The chains of the paper of 2020 were made with a helper that puts each living end to sleep and wakes it up again, hundreds of times (Chapter 10). Such a chain lives for hours.

1. The authors used @eq:cop-mayo-lewis all the same. Why may they?
2. What *is* different now: the first chains, the drift, or the way in which the drift is spread over the chains?
3. Draw one chain of our model pair, made in this way from equal amounts to the end.
4. Go back to @fig:cop-mean-hides. How would it look for such chains?
:::

::: exercise exr:cop-how-much-of-the-second {level=3 kind=estimation}
Long runs of one kind can crystallize and make a clear plastic cloudy. You want to avoid them in our model pair.

1. How much B must the mixture have, so that the mean run of A is not longer than 10 units?
2. A mean of 10 still has long ones in it. How much B do you need if only one run in a hundred may have more than 10 units?
3. Compare the two answers. Which question would a maker have asked?
:::

::: exercise exr:cop-without-memory {level=3 kind=derivation}
1. Show: if $r_1 r_2 = 1$, the chance that the next unit is A is the same for both ends.
2. Show the other way round: if this chance is the same for both ends at *one* mixture, then $r_1 r_2 = 1$.
3. What is the share of runs of A with one unit in such a chain, if the share of A in the chain is 0.80? And with $n$ units?
4. A friend sees a chain with seven A in a row and says: "This cannot be by chance." The chain has 1000 units and a share of 0.80. What do you answer?
:::
