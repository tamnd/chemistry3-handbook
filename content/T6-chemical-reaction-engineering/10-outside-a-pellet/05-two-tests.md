---
title: Two tests
---

You have a bed with grains and a number at its outlet. You see neither film nor pores. How do you find out who is in charge?

## First the flow {#sec:coa-flow-test}

The film listens to the speed of the stream, and nothing else in the grain does. So change the speed. But be careful. When you send twice the flow through a bed, everything stays there for half the time, and the conversion falls for that reason already. You would have changed two things.

There is a trick. Double the flow *and* double the bed. The space time $\tau$ is the same (@def:tnk-space-time), but the speed past the grains is twice as high (@fig:coa-flow-test).

::: figure fig:coa-flow-test {fig=t6-10-flow-test width=1}
Two beds of the same width with the same grains. The second is twice as long and gets twice the flow. In both a molecule has the same time, but in the second one the film is thinner.
:::

::: proposition prop:coa-tests (What the flow test says) {lean="none: a statement about a measurement"}
Two tubes have the same feed, the same grains, the same temperature and the same space time. The streams have different speeds.

- If the conversions differ, the film has a part in the resistance.
- If they agree, the film has no part that this test can see.
:::

Why is this so? Pores and surface know nothing of the stream outside. For them both beds are the same, because every molecule has the same time with the same amount of grains. So only the film can make a difference. The second line is weaker than the first, and Section 10.6 shows a case where it misleads you.

<!-- chb:allow H003 one series: one tube with four flows -->
| flow | 1 | 2 | 4 | 8 |
| :-- | --: | --: | --: | --: |
| conversion, film and surface | 0.78 | 0.83 | 0.86 | 0.89 |
| conversion, surface only | 0.95 | 0.95 | 0.95 | 0.95 |

The table is computed for a tube in which film and surface hold back equally much at the first flow, and the film gets better with the root of the speed. Look how small the steps are. From 0.78 to 0.83 is a difference that a careless analysis does not see. A conversion close to 1 hides everything. So make the test at a low conversion, where the rates still show.

## Then the size {#sec:coa-size-test}

The flow test cannot see the pores. For them there is another test: crush the grains, take the same *mass*, and measure again (@fig:coa-size-test). A smaller grain has a shorter way inside, and more surface outside.

::: figure fig:coa-size-test {fig=t6-10-size-test width=1}
The rate of each gram for beads of five sizes, from @eq:coa-three. Below a certain size it no longer grows. There the whole grain works.
:::

If the rate for each gram does not change when you crush, then neither film nor pore had a part. If it grows, one of them had. And if the flow test was silent before, it was the pore.

So the order matters. *First the flow, then the size, then the temperature* (@fig:coa-plan-of-tests). Only when both tests are silent is it time to draw a line of Arrhenius. Whoever begins with the temperature gets a fine straight line and does not know whose it is.

::: figure fig:coa-plan-of-tests {fig=t6-10-plan-of-tests width=1}
The plan on one card. Each test asks one question, and the answer decides about the next one.
:::

::: pitfall
Do both tests at the *highest* temperature that you want to use. The reaction gains more from warmth than film and pores do. So a grain that passes the tests at 450 K can fail them at 550 K (@fig:coa-map-of-charge).
:::

## Two stories from laboratories {#sec:coa-two-stories}

*A stirrer at 3600 turns a minute.* In a study of 1966 a powder of nickel turned an alcohol into acetone in a stirred liquid. The rate grew with the speed of the stirrer, up to about 3600 turns in a minute. So a film was at work. But which molecule could not get through it? Not the alcohol, for there was plenty of it. It was the *product*. Acetone sat on the nickel and slowed the reaction down, and only a strong stream carried it away fast enough [@davis2003]. So a film stands in the way in both directions.

*Less catalyst.* A second idea needs neither a stirrer nor a mill. Make grains in which only half as much of the surface is active, and leave everything else as it is. If the rate falls to one half, every active place did its full work before. If it falls by less, the places had been waiting for molecules [@davis2003].

There is even a test without any new experiment. You know your rate. From @eq:coa-film the drop over the film is the measured flux divided by $k_\mathrm{m}$. Compute it with @eq:coa-sherwood. If it is far below 5 percent of $c$, you can leave the stirrer in the cupboard.

::: check chk:two-tests
1. Bed 1 has 10 g of grains and a flow of 1 L/min, and its conversion is 0.30. Which bed and which flow do you choose for the flow test?
2. The flow test shows no difference. Crushed grains give twice the rate for each gram. Who was in charge?
3. Somebody halves the flow through the *same* bed and finds a higher conversion. He says: "So the film is not in charge." What is wrong?
:::
