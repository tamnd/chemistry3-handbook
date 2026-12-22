---
title: The slowest step sets the pace
---

A reaction has several steps, and you measure one rate. Which step does it belong to? Go back to the glass. The clock has a slow step that makes iodine and a fast one that takes it away. The formula for the wait, @eq:fas-clock-law, has the constant $k_\mathrm{s}$ of the slow step. The constant $k_1$ of the fast step is not in it.

Suppose that you find something that makes the fast step ten times faster. Does the glass turn blue earlier, later, or at the same time? Decide before you read on.

## A gate on a wide road {#sec:fas-gate}

@fig:fas-narrow-gate shows a wide road with one narrow gate. How many people come out at the end in an hour? The gate decides. Make the road twice as wide, and nothing changes. Make the gate twice as wide, and twice as many come through.

::: figure fig:fas-narrow-gate {fig=p2-06-narrow-gate width=1}
The gate by itself sets how many get through in a minute. A drawing with a limit: molecules do not stand in a queue.
:::

::: definition def:fas-rate-determining-step (Rate-determining step) {lean="none: a name; the model of two steps and its derivation make it exact"}
If one step of a mechanism is so slow that its speed sets the rate of the whole reaction, it is the **rate-determining step**.
:::

Not every reaction has such a step. When two steps are about as slow as each other, both count. So we need to know how much slower is slow enough. Let us take the simplest case that has an answer.

::: model mod:fas-two-steps (Two steps, one after the other)
- A turns into B with the rate $k_1\,[\mathrm{A}]$, and B turns into C with the rate $k_2\,[\mathrm{B}]$. No step goes back.
- At the start there is only A, with the concentration $c_0$.
- The volume and the temperature are constant.
:::

::: derivation der:fas-slow-step (How far the product is behind)
Write $a$, $b$ and $c$ for the three concentrations. A is of order one, so $a = c_0\,e^{-k_1 t}$. What the first step makes, the second takes:
$$ \frac{\mathrm{d}b}{\mathrm{d}t} = k_1\,a - k_2\,b. $$
How large can $b$ get? It starts at zero. If it ever stood above $(k_1/k_2)\,c_0$, then $k_2\,b$ would be larger than $k_1\,c_0$, and so larger than $k_1\,a$. Then $b$ would be falling. So it can never climb past this value:
$$ 0 \le b \le \frac{k_1}{k_2}\,c_0. $$
No particle is lost, so $a + b + c = c_0$, and
$$ c = c_0\left(1 - e^{-k_1 t}\right) - b. $$ {#eq:fas-product-behind}
The first term is the curve that you get if the second step takes no time. The product is behind this curve by $b$, and that is at most the part $k_1/k_2$ of $c_0$.
:::

::: lean der:fas-slow-step
**A computer checked this.** Lean took the three lines of @mod:fas-two-steps and checked both results for every time after the start. B is never above the part $k_1/k_2$ of $c_0$. And the product is behind the curve of the first step by that much at most, and never ahead of it. A mechanism in which a step also goes back is another case, and Lean did not look at it here.
:::

If the second step is a hundred times faster, the product is never more than one percent of $c_0$ behind. You would hardly find this in a measurement, and you would see only $k_1$.

The clock has other rate laws, but the same thing happens there. In the program behind @fig:fas-curves-of-the-clock the fast step has a constant 10,000 times as large as the slow one. The glass switches at 121.65 s, and the formula without $k_1$ gives 121.23 s. That is a difference of 0.4 percent. So here is the answer to the question: with a fast step that is ten times faster, the glass turns blue earlier by less than half a second. You would not see it.

## The slow step is not always the first {#sec:fas-not-the-first}

In @mech:fas-n2o5 the first step has to break a bond. Is it the slow one? Compare two constants at 25 °C. An $\ce{N2O5}$ molecule breaks with the constant 0.044 per second, in nitrogen at 1 bar, computed from [@atkinson2004, page 1591]. But the gas goes away with only $3.38 \times 10^{-5}$ per second [@daniels1921]. The ratio is 1,300.

So for each molecule that is lost for good, 1,300 break. Nearly all of them are put together again. The first step runs all the time, back and forth, and the reaction waits for step 2. This step is slow for another reason than a high barrier: its partner $\ce{NO3}$ is rare.

Now look at the law once more, $r = k_2 K\,[\ce{N2O5}]$. It has the constant of step 2 and the constants of step 1, which comes before it. Step 3 comes after it and is not there. This holds in general when one step is much slower than the others. The rate depends on the slow step and on what comes before it. A step after it does not count, however fast it is.

## One molecule at a time {#sec:fas-one-molecule-at-a-time}

We have written smooth curves for things that jump. A molecule breaks, or it does not. Nobody can say when a given molecule will do it. How can a glass full of such molecules keep the time?

::: simulation sim:fas-one-by-one (The clock, event by event) {sim=one-by-one}
The program puts a few molecules of vitamin C and the iodide that belongs to them into a small box. There are no curves in it. At each moment the slow step has a chance to happen, given by its rate, and the program throws dice for it. It counts the molecules and notes when the vitamin C is gone.
:::

@fig:fas-clock-one-by-one shows one run with 20 molecules of vitamin C. They do not go one every six seconds. Sometimes three go quickly, and then nothing happens for a while. This box switches after 97.5 s, much earlier than the glass. Another run gives another time. Start a few in the moving figure and see how much they differ.

::: figure fig:fas-clock-one-by-one {fig=p2-06-clock-one-by-one width=1 interactive=clock-one-by-one}
The clock with 20 molecules of vitamin C, one run with random events. After 60 s seven are left. This box switches at 97.5 s, the glass at 122 s.
:::

Over 2,000 runs, the boxes with 20 molecules need 125 s on the average, and the standard deviation is 28 s. The mean is a little longer than the 122 s of the glass, because an ion cannot meet itself: the 42 iodide ions of the box have $42 \times 41$ partners to meet and not $42 \times 42$. Now make the box larger. With 1,280 molecules the standard deviation is 3.4 s, as in @fig:fas-spread-of-the-switch. Four times as many molecules make the spread half as large.

::: figure fig:fas-spread-of-the-switch {fig=p2-06-spread-of-the-switch width=0.8}
The larger the box, the sharper its clock. The points show the spread (one standard deviation) of 2,000 simulated runs: 53 s with 5 molecules of vitamin C, 3.4 s with 1,280.
:::

You can see why. The switch comes after $N$ slow steps, one after the other. Each one waits a random time, with the mean $t_\mathrm{s}/N$ and a standard deviation of the same size. Independent errors add as squares, as in @der:fas-slope-error. So the sum has the standard deviation $\sqrt{N}\,t_\mathrm{s}/N = t_\mathrm{s}/\sqrt{N}$.

::: example ex:fas-spread-of-a-glass (How sharp is a real glass?)
The third mixture of 2019 has \qty{3.263e-3}{mol/L} of vitamin C in \qty{0.145}{L}. The number of its molecules is
$$ N = \qty{3.263e-3}{mol/L} \times \qty{0.145}{L} \times \const[4]{N_A} = \qty{2.85e20}{}. $$
With the wait of \qty{121}{s}, chance spreads the switch by
$$ \frac{\qty{121}{s}}{\sqrt{\qty{2.85e20}{}}} = \qty{7.2e-9}{s}. $$
This is seven billionths of a second.
:::

Each molecule acts by chance, and there are so many that the chance averages out. This is why a smooth rate law works for a glass, and why it fails for a box with 20 molecules. A living cell is such a small box for some of its molecules.

## Back to the glass {#sec:fas-back-to-the-glass}

At the beginning you voted on what goes on during two silent minutes. Now you can say it in full. The peroxide makes iodine, slowly, from the first second. The vitamin C takes each iodine molecule away. The slow step sets the pace, so the wait is the vitamin C divided by its rate. And you can foretell a new glass:

1. Find the constant from a glass that you have timed, at the same temperature and with the same peroxide.
2. Put the new amounts into @eq:fas-clock-law.
3. Give a range and not only a time. The scatter of your glasses says how wide it is.
4. Stay inside the amounts that you have tried.

One question is still open, and you can work on it. In 2019 the order in iodide was two, and in 2025 it was one. One mechanism can give both [@alsaleh2025]. The $\ce{HOI}$ from the first meeting has two ways out. It can meet an iodide ion and become iodine, or it can meet another peroxide molecule and go back to iodide. Let $k_2$ belong to the meeting that makes $\ce{HOI}$, $k_3$ to the way forward and $k_4$ to the way back. Of all the $\ce{HOI}$, the part that goes forward is $k_3[\ce{I-}]/(k_3[\ce{I-}] + k_4[\ce{H2O2}])$, so
$$ r = k_2\,[\ce{I-}]\,[\ce{H2O2}] \times \frac{k_3\,[\ce{I-}]}{k_3\,[\ce{I-}] + k_4\,[\ce{H2O2}]}. $$
If the way back is rare, the fraction is 1, and the law has the order one in iodide and one in peroxide. If there is so much peroxide that nearly everything goes back, the lower line is $k_4[\ce{H2O2}]$. The peroxide cancels, and $r = (k_2k_3/k_4)\,[\ce{I-}]^2$ is left. That is the form of the law of 2019.

The form fits, and the numbers still do not: some mixtures of the two papers are alike, and the laws give them different times. So on which side does your glass stand? @fig:fas-two-clock-models shows a test that keeps the two laws apart: take half the peroxide. One law says that the wait stays. The other says that it doubles. Two cups and a stopwatch can rule out one of them for your glass.

::: figure fig:fas-two-clock-models {fig=p2-06-two-clock-models width=0.8}
Two models of the clock and one test. With half the peroxide, the model of 2019 keeps its 480 s [@kerr2019]; that of 2025 goes from 149 s to 300 s [@alsaleh2025]. Computed for glass 1 of the home lab at 22 °C, with an activation energy of 56 kJ/mol for the slow step. Neither paper measured it. We took it from a teaching text on peroxide with iodide [@dolhun2012].
:::

::: check chk:the-slowest-step
1. In @mod:fas-two-steps, let the first step be the fast one, with $k_1$ a hundred times as large as $k_2$. Which step sets the pace now, and which substance piles up?
2. Someone finds a way to make step 3 of @mech:fas-n2o5 twice as fast. What happens to the rate at which $\ce{O2}$ forms?
3. Two glasses with the same recipe differ by 10 percent in their time. Is it for the same reason as in the small box? What else can it be?
4. How many molecules must a box have so that chance spreads its switch by one percent?
:::
