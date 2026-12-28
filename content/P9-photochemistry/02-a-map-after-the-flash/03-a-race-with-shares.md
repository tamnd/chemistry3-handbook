---
title: A Race with Shares
---

A small speed number needs a meaning before it is of use. Take $k_\mathrm{f} = 2 \times 10^{8}\ \mathrm{s^{-1}}$, the speed at which some molecule gives its light. What does it say about one molecule?

It says how large the chance is. In a time that is short enough, the chance to glow is the speed times the time. In a tenth of a nanosecond it is

$$ (2 \times 10^{8}\ \mathrm{s^{-1}})(1 \times 10^{-10}\ \mathrm{s}) = \qty{0.02}{} . $$

Two molecules of a hundred glow in the next tenth of a nanosecond. The others wait, and in the tenth after that the chance is again two of a hundred. A molecule does not get tired, and it does not remember how long it has waited. You know this rule. It is the rule of the first-order reaction (@eq:fas-first-order).

## A room with three doors {#sec:jab-three-doors}

Now give the molecule all its ways out of the lowest rung of S₁. Think of a room full of people who walk around with their eyes closed. The room has three doors. A wide door is found often, a narrow one seldom. Nobody *chooses* a door. Each person leaves through the door that he or she finds first.

The widths of the doors are the rate constants:

- $k_\mathrm{f}$ for the glow,
- $k_\mathrm{ic}$ for the loss without light,
- $k_\mathrm{isc}$ for the change of spin.

::: figure fig:jab-streams {fig=p9-02-streams-with-widths width=1 interactive=streams-with-widths}
The rate constants as the widths of three streams that leave S₁. The widths add up to the width of the stream that comes in. On the web page you change each stream and read the shares and the lifetime.
:::

Two questions remain. Which share leaves through which door? And how long does it take until the room is empty?

::: derivation der:jab-shares (Shares and time from the rate constants) {lean="none: the solution of a first-order law and two divisions"}
**What we want.** $N$ molecules sit on the lowest rung of S₁. Each can leave in several ways with the rate constants $k_1, k_2, k_3, \dots$ Which share takes way $i$, and how does $N$ fall?

**Step 1. Chances add.** In a short time $\mathrm{d}t$ the chance to take way 1 is $k_1\,\mathrm{d}t$, the chance to take way 2 is $k_2\,\mathrm{d}t$, and so on. A molecule can take only one of them. So the chance to leave at all is the sum, and
$$ \frac{\mathrm{d}N}{\mathrm{d}t} = -(k_1 + k_2 + k_3 + \dots)\,N . $$ {#eq:jab-all-ways}

**Step 2. One decay.** This is a first-order law with *one* constant, the sum. Its solution is
$$ N = N_0\,\mathrm{e}^{-t/\tau}, \qquad \frac{1}{\tau} = \sum_j k_j . $$ {#eq:jab-decay}

**Step 3. Divide.** In each short time way $i$ takes $k_iN\,\mathrm{d}t$ molecules, and all ways together take $\left(\sum_j k_j\right) N\,\mathrm{d}t$. Divide the first by the second. $N$ and $\mathrm{d}t$ drop out, and the share is the same at every moment:
$$ \Phi_i = \frac{k_i}{\sum_j k_j} . $$ {#eq:jab-shares}

**Check.** Add all the shares. The top becomes the same sum as the bottom, and you get 1. No molecule is lost.
:::

The share $\Phi_\mathrm{f}$ is the *quantum yield* of the glow (@def:glw-quantum-yield). The answer to "of a hundred photons, how many became light?" is a rate constant divided by the sum of all rate constants. Nobody can compute it from $k_\mathrm{f}$ without the others.

This is the first of the two numbers that matter for an excited molecule. The second one stands in step 2.

::: definition def:jab-lifetime (Lifetime of an excited state) {lean="none: a definition, with nothing to prove"}
The **lifetime of an excited state** is $\tau = 1/\sum_j k_j$, with the rate constants of all ways out. It is the time in which the number of excited molecules falls to $1/\mathrm{e}$, that is to 0.368. It is also the mean time that one molecule waits.
:::

The lifetime is not the [[half-life]]. After one half-life 0.5 are left, after one lifetime 0.368. The half-life is shorter: $t_{1/2} = 0.693\,\tau$.

::: example ex:jab-three-ways (Three ways out)
*The question.* A dye that we invent has $k_\mathrm{f} = 2 \times 10^{8}$, $k_\mathrm{isc} = 1 \times 10^{7}$ and $k_\mathrm{ic} = 3 \times 10^{8}\ \mathrm{s^{-1}}$. What becomes of a hundred excited molecules, and how long does it take?

*Guess first.* The glow and the loss are alike in size, and the change of spin is much smaller. So nearly half should glow, and a few per cent at most become triplets.

*Work.* The sum is $(2 + 0.1 + 3) \times 10^{8} = 5.1 \times 10^{8}\ \mathrm{s^{-1}}$. The shares are

$$ \Phi_\mathrm{f} = \frac{2}{\qty{5.1}{}} = \qty{0.39}{}, \qquad \Phi_\mathrm{isc} = \frac{\qty{0.1}{}}{\qty{5.1}{}} = \qty{0.02}{}, \qquad \Phi_\mathrm{ic} = \frac{3}{\qty{5.1}{}} = \qty{0.59}{} . $$

The lifetime is $1/(5.1 \times 10^{8}\ \mathrm{s^{-1}}) = 1.96 \times 10^{-9}$ s, about 2 ns.

*Look back.* Of a hundred molecules 39 give light, 2 become triplets and 59 warm the glass. The sum is 100.
:::

## All doors, one clock {#sec:jab-one-clock}

Look at step 2 once more, for it has a consequence that surprises most people. The three products do *not* appear with three different speeds. There is only one $\tau$. The light, the heat and the triplets all grow with the same clock. They differ only in where they end.

::: figure fig:jab-decay {fig=p9-02-decay-with-three-ways width=1}
The dye of @ex:jab-three-ways after a flash, a model. The excited molecules fall with 1.96 ns. The three products grow with the same 1.96 ns and stop at 0.39, 0.59 and 0.02.
:::

This is of great use. A chemist who wants to know how long S₁ lives has to watch only one door. Light is the easiest door to watch.

Now change one door and look at the others.

::: figure fig:jab-shares-bars {fig=p9-02-shares-add-up width=1}
Four sets of rate constants and their shares. In each bar the sum is 1. First the dye of the example, then a glow twice as quick, then a loss ten times as quick, and at the end a much quicker change of spin. The lifetime stands at the end of each bar. A model.
:::

In the third bar only the loss has changed. The molecule glows with the same $k_\mathrm{f}$ as before, and still the glow has fallen from 0.39 to 0.06. The glow has not become slower. *It has lost the race.* When a teacher writes "the solution quenches the glow", this is nearly always what has happened.

## Two holes in a bucket {#sec:jab-two-holes}

Now get out your forecast from the beginning. Two ways out, each of 10 ns by itself. How long does the molecule live with both?

Each way has $k = 1/(10\ \mathrm{ns}) = 0.1\ \mathrm{ns^{-1}}$. The sum is $0.2\ \mathrm{ns^{-1}}$, and $\tau$ is 5 ns.

::: misconception mis:jab-two-ways-double (Two ways out give the molecule twice as much time)
*Why people think so.* One adds what one sees, and here one sees two times of 10 ns.

*What is wrong* (@sec:jab-two-holes). Times do not add. Speeds add. A second hole in a bucket never makes the water stay longer.

*A test.* Close the second way by making it slower and slower: 10 ns, 100 ns, 1000 ns. The lifetime must come near to the 10 ns of the first way. The rule $1/\tau = 1/10 + 1/1000$ gives 9.90 ns. A sum of the times would give 1010 ns.
:::

::: figure fig:jab-bucket {fig=p9-02-two-holes-in-a-bucket width=1}
Three buckets with the same water. One hole on the left, one hole of the same size in the middle, and both holes on the right. The bucket on the right is empty first. A drawing.
:::

There is a rule in this that you can use without a calculator. *The lifetime is always shorter than the time of the quickest way.* If one way needs 1 ns, no molecule in the glass lives longer than 1 ns in the mean, whatever the others do.

::: check chk:jab-two-ways-out
@fig:jab-check-two-ways shows a state with two ways out. One stream is three times as wide as the other. The wide one is the glow.

1. What are the two shares?
2. The narrow way has a time of 12 ns by itself. What is the lifetime of the state?
3. Somebody makes the wide stream twice as wide. Does the *number of molecules each second* that take the narrow way change in the first moment? Does its share change?
:::

::: figure fig:jab-check-two-ways {fig=p9-02-check-two-ways-out width=0.9}
For @chk:jab-two-ways-out. The widths are drawn to scale, 3 to 1.
:::
