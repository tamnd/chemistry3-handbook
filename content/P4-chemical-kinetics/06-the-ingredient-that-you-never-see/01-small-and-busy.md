---
title: Small and busy
---

Back to the shelf. A thousand loaves come in ten hours, so one comes every 36 seconds. There is one loaf on the shelf on the average. How long does a loaf lie there?

You need no stopwatch for this. If each loaf stayed for an hour, a hundred of them would lie there at any moment. If each stayed for 36 seconds, there would be one. So it is 36 seconds.

::: figure fig:nev-small-and-busy {fig=p4-06-small-and-busy width=1}
A stock of one and a flow of a hundred in an hour. The shelf is small because the customers are fast. It says nothing about how much comes. Invented.
:::

Now you can answer the question of the opening. The empty shelf tells you about the *customers*: a loaf does not wait for long. About the baker it tells you nothing. With half as many loaves the shelf would be empty more often, but with a thousand it is empty often too. To learn about the baker you must count what goes over the shelf, and not what lies on it.

## A stock is a flow times a stay {#sec:nev-stock}

::: derivation der:nev-stock (The size of a stock) {lean="none: a count of the time that all visitors spend, over a long day"}
Many things come to a place, stay there for a while and go. Watch for a long time $T$. In this time $N$ things come, and the mean stay of one of them is $\bar t$. Count the minutes that all of them spend there, in two ways.

*Thing by thing:* $N$ things, each with $\bar t$ on the average. This is $N\bar t$.

*Moment by moment:* at each moment some number is there, and its mean is $\bar n$. Over the whole time this is $\bar n\,T$.

It is the same sum, so $\bar n\,T = N\bar t$. (The few that are there at the first or the last moment do not count in a long day.) Divide by $T$, and call $N/T$ the flow:
$$ \text{stock} = \text{flow} \times \text{mean stay}. $$ {#eq:nev-stock}
:::

Nothing in this derivation knows about loaves. @fig:nev-stock-is-flow-times-stay has the same flow three times, with three different stays.

::: figure fig:nev-stock-is-flow-times-stay {fig=p4-06-stock-is-flow-times-stay width=1}
Two come in each minute, in all three pictures. They stay for half a minute, for two minutes, for five. So 1, 4 and 10 are there on the average.
:::

Now put molecules in the place of the loaves. A turns into B, and B turns into C. The flow into B is $k_1[\mathrm{A}]$. How long does a B stay? Each B has the chance $k_2$ in each unit of time to leave, so its mean stay is $1/k_2$ (@eq:req-mean-time in F1). If the flow does not change much during one stay, then @eq:nev-stock says
$$ [\mathrm{B}] \approx k_1[\mathrm{A}] \times \frac{1}{k_2}. $$ {#eq:nev-first-stock}

That is the formula of F1 for a substance that nearly hides (@eq:req-steady), and now you can read it without any algebra. There is little B because it leaves fast, and for no other reason. The words "during one stay" are the condition, and the next section turns them into a number.

::: example ex:nev-no3-stay (How long does NO3 live?)
Dinitrogen pentoxide falls apart in steps, and $\ce{NO3}$ is one of the hidden substances on the way (@mech:fas-n2o5 in P2). It meets an $\ce{NO2}$ and closes to $\ce{N2O5}$ again. At 25 °C, in nitrogen at 1 bar, this has the constant $\qty{7.5e8}{L/(mol s)}$, computed from the evaluated constants of [@atkinson2004, page 1589]. Let there be 1.0 mmol/L of $\ce{NO2}$ and as much $\ce{N2O5}$. *How long does an $\ce{NO3}$ stay, and how much of it is there?*

*Stay.* The chance to be caught is $7.5 \times 10^{8} \times 1.0 \times 10^{-3} = 7.5 \times 10^{5}$ per second, so the mean stay is $\qty{1.3e-6}{s}$, a little more than a millionth of a second.

*Flow.* An $\ce{N2O5}$ opens with 0.044 per second (@sec:fas-not-the-first), and this gives $\qty{4.4e-5}{mol/(L s)}$.

*Stock.* $4.4 \times 10^{-5} \times 1.3 \times 10^{-6} = \qty{5.9e-11}{mol/L}$. That is one $\ce{NO3}$ for each 17 million $\ce{N2O5}$.
:::

One in 17 million, and all the brown gas in the bulb has come past it. This is the bakery with molecules.

## The highest point of B {#sec:nev-most-of-b}

In the chain $\ce{A -> B -> C}$ we need no "approximately", because F1 has solved it (@eq:req-chain). B climbs, reaches a top and falls again. In @fig:nev-hidden-curve its curve is drawn a second time, ten times as high, because the true one is hard to see beside A and C.

::: figure fig:nev-hidden-curve {fig=p4-06-hidden-curve width=1}
A, B and C for $k_1$ = 1 and $k_2$ = 10 per hour. The broken line is B, drawn ten times as high. Computed.
:::

How high is the top? Write $r = k_2/k_1$ for the ratio of the two constants. The top comes at $k_1 t_\mathrm{max} = \ln r/(r-1)$ (@eq:req-tmax-ratio). At this moment what comes equals what goes, so $[\mathrm{B}] = [\mathrm{A}]/r$ *exactly*, and A is still $[\mathrm{A}]_0\,\mathrm{e}^{-k_1 t_\mathrm{max}}$. Now $\mathrm{e}^{-\ln r/(r-1)}$ is the same as $r^{-1/(r-1)}$. One more $1/r$ in front, and the powers add up:
$$ \frac{[\mathrm{B}]_\mathrm{max}}{[\mathrm{A}]_0} = r^{-r/(r-1)}. $$ {#eq:nev-most-of-b}

::: example ex:nev-how-small (How much B is there at most?)
Take the ratios 2, 5, 10, 50 and 100. For $r = 10$ the exponent is $-10/9 = -1.111$, and $10^{-1.111} = 0.077$.

| Ratio $k_2/k_1$ | Time of the top, in units of $1/k_1$ | Most of B, in percent of the start |
| --- | --- | --- |
| 2 | 0.69 | 25 |
| 5 | 0.40 | 13.4 |
| 10 | 0.26 | 7.7 |
| 50 | 0.080 | 1.85 |
| 100 | 0.047 | 0.95 |

So the answer to the question of the opening pages is 8 percent. If you said 10, you had the right idea: B is a tenth of A. But at the top A is not 100 percent any more. It is 77.
:::

For large ratios the most of B is close to $1/r$ of the start, and the top comes early. @fig:nev-largest-b shows how both curves go down together.

::: figure fig:nev-largest-b {fig=p4-06-largest-b width=0.8}
The most of B against the ratio of the constants, on logarithmic axes. The broken line is $1/r$, and for large ratios the two agree. Computed.
:::

::: figure fig:nev-make-it-reactive {fig=p4-06-make-it-reactive width=1 interactive=make-it-reactive}
Make the second step faster. B sinks, its top moves to the left, and C hardly changes.
:::

Look at C in @fig:nev-make-it-reactive while you move the constant. From $r = 10$ to $r = 100$ the hidden B gets ten times rarer, and the curve of C moves by a few percent only. So the product keeps no record of how small B was. This is why it is hard to learn about B from the outside, and we will meet this trouble until the last section.

::: check chk:small-and-busy
1. A shop has 120 customers in an hour, and each stays for 5 minutes on the average (@fig:nev-check-stock). How many are in the shop?
2. Two hidden substances have the same small concentration. One stays for a second, the other for a millisecond. What is different?
3. One chain has $k_1 = 3$ and $k_2 = 30$ per minute. Another has $k_1 = 0.2$ and $k_2 = 2$ per year. In which one is the most of B larger?
4. Someone finds a trace of B, a thousandth of A, and says: "B is a side matter. Only a thousandth of the reaction goes through it." What is wrong?
:::

::: figure fig:nev-check-stock {fig=p4-06-check-stock width=0.8}
For the check question 1. The door with its counter, and the time that is printed on a ticket. Invented.
:::

A stock is small when the stay is short. This was said for a flow that hardly changes. But A runs out, so the flow into B falls all the time. How much does that spoil?
