---
title: The steady state
---

Open the tap over a sink without a plug. The water rises a little and then stands still, because as much runs out as comes in. Now close the tap slowly, over an hour. Does the water in the sink know that the flow is changing? It does, but it is always a moment late. It shows what the tap did half a minute ago.

A hidden substance does the same. It follows its source, and it is a little late. If "a little late" is short beside the time in which the source changes, you can forget the lateness. This is the whole idea of this section, and what remains is to say it with numbers.

## Two flows and a small rest {#sec:nev-two-flows}

In the chain the change of B is a difference of two flows:
$$ \frac{\mathrm{d}[\mathrm{B}]}{\mathrm{d}t} = k_1[\mathrm{A}] - k_2[\mathrm{B}]. $$ {#eq:nev-balance}

@fig:nev-two-flows shows the three terms for $k_2/k_1 = 10$. At first there is no B, nothing goes out, and the rest is as large as the flow in. Then the flow out grows. After a short time the two flows run side by side down to zero, and what is between them is small.

::: figure fig:nev-two-flows {fig=p4-06-two-flows-nearly-equal width=1}
The flow into B, the flow out of B and the rest between them, for $k_1$ = 1 and $k_2$ = 10 per hour. After about half an hour the rest is a tenth of each flow. Computed.
:::

Small beside what? This is where many learners go wrong. The rest is *not* zero, for B does fall in the long run. It is small beside the two flows. So you may leave it out in a sum in which the two flows stand, and nowhere else.

::: definition def:nev-steady-state (Steady-state approximation) {lean="none: a definition, with nothing to prove"}
In the **steady-state approximation** the change of the concentration of a hidden substance is set to zero in its own balance. Its gain is then equal to its loss, and this gives its concentration at each moment from the concentrations of the others.
:::

::: figure fig:nev-steady-is-not-still {fig=p4-06-steady-is-not-still width=1}
Three pictures that all have a level that stands still. Left, nothing flows. In the middle, water flows through. Right, as much goes over as comes back, and nothing passes through. Only the middle one is a steady state in our sense, and the right one is an equilibrium.
:::

The word "steady" is not a good one, because it sounds like rest. @fig:nev-steady-is-not-still sets it beside two others. In a steady state there is a flow *through* the hidden substance. In an equilibrium each step goes forward as often as back, and nothing passes at all.

## Five lines from the steps to a law {#sec:nev-five-lines}

Now a mechanism in which the first step also goes back. It is the smallest one that has everything, and we shall use it to the end of the chapter:
$$ \ce{A <=> B}, \qquad \mathrm{B} \longrightarrow \mathrm{C}, $$
with $k_1$ for the way to B, $k_{-1}$ for the way back and $k_2$ for the way on.

::: derivation der:nev-whole (The law of a hidden substance with a way back) {lean="none: a balance of two flows and four steps of algebra"}
*One.* Write the rate of each step: $k_1[\mathrm{A}]$, $k_{-1}[\mathrm{B}]$ and $k_2[\mathrm{B}]$.

*Two.* Write the balance of the hidden one, gains with plus and losses with minus: $\frac{\mathrm{d}[\mathrm{B}]}{\mathrm{d}t} = k_1[\mathrm{A}] - k_{-1}[\mathrm{B}] - k_2[\mathrm{B}]$.

*Three.* Set gain equal to loss: $k_1[\mathrm{A}] = (k_{-1} + k_2)\,[\mathrm{B}]$.

*Four.* Solve for the hidden one:
$$ [\mathrm{B}] = \frac{k_1}{k_{-1} + k_2}\,[\mathrm{A}]. $$ {#eq:nev-hidden}

*Five.* Put it into the rate at which the product forms, $r = k_2[\mathrm{B}]$:
$$ r = \frac{k_1k_2}{k_{-1} + k_2}\,[\mathrm{A}]. $$ {#eq:nev-whole}
The hidden substance is gone from the law, and its constants are still in it.
:::

::: figure fig:nev-five-lines {fig=p4-06-five-lines-of-algebra width=1}
The five moves of @der:nev-whole. Line two is the balance of the hidden substance, and in line five its concentration is gone.
:::

Read the result once more before you go on. The reaction is of order one in A, and its constant is $k_1$ times the fraction $k_2/(k_{-1} + k_2)$. This fraction has a plain meaning. A molecule of B has two doors, one back and one forward. The fraction says how many of those that are B go through the door forward. So the law says: *the openings, times the share that does not turn back*.

These five moves work for long lists of steps as well. For each hidden substance you write one balance, and you never write one for A, because A is what you follow. The common error is to forget a loss in line two. Go through the list of steps with a finger on the letter B, and write one term for each step in which it stands.

## How wrong is it? {#sec:nev-how-wrong}

For the chain without a way back we know the exact B. Divide the short formula by the exact one. In units of the first step, with $x = k_1t$ and $r = k_2/k_1$, @eq:req-steady and @eq:req-chain give
$$ \frac{\text{short}}{\text{exact}} = \frac{1 - 1/r}{1 - \mathrm{e}^{-(r-1)x}}. $$ {#eq:nev-error}

There are two parts in this, and they belong to two different troubles.

- *The beginning.* The lower line starts at zero, so at first the short formula promises far too much B. For a large ratio the exponential is below one percent after $5/k_2$, and this trouble is over. @fig:nev-short-beginning shows it in slow motion.
- *The rest of the time.* Then only $1 - 1/r$ is left. The short formula gives too *little* B, by the part $1/r$, and this does not get better with waiting.

::: figure fig:nev-short-beginning {fig=p4-06-the-short-beginning width=0.8}
The first tenth of an hour for $k_2/k_1$ = 100. The short formula has B from the first moment on. The true curve needs a few times $1/k_2$ to get there. Computed.
:::

Why too little? Because B is late, and A falls. The B of this moment was made from the A of a moment ago, and there was more of it then. This is the slow sensor of Chapter 1. Write @eq:nev-balance as
$$ \frac{\mathrm{d}[\mathrm{B}]}{\mathrm{d}t} = \frac{\frac{k_1}{k_2}[\mathrm{A}] - [\mathrm{B}]}{1/k_2}, $$
and compare it with @eq:rat-late-sensor. The hidden substance is an instrument with the response time $\tau = 1/k_2$, and what it reads is $\frac{k_1}{k_2}[\mathrm{A}]$. In Chapter 1 a slow reaction seen by a fast sensor was only late, and the slope of its logarithm was right. The same holds here: B is a little wrong, and the constant of its decay is $k_1$, as it should be.

| Ratio $k_2/k_1$ | Error of the short formula at $t = 1/k_1$ | Late error, $-1/r$ |
| --- | --- | --- |
| 2 | −21 % | −50 % |
| 5 | −19 % | −20 % |
| 10 | −10 % | −10 % |
| 50 | −2.0 % | −2.0 % |
| 100 | −1.0 % | −1.0 % |

::: figure fig:nev-how-wrong {fig=p4-06-how-wrong-is-it width=1}
The error of the short formula for B against the time, for four ratios. Each curve comes from far above, passes zero at the moment when B is at its top, and settles at $-1/r$. Computed.
:::

Each curve in @fig:nev-how-wrong passes through zero, and it does so at the top of B. There the change of B *is* zero, so the short formula is exact for a moment.

::: law law:nev-steady-state-fair (When a steady state is fair)
Let a hidden substance form with $k_1$ from A and leave with $k_{-1} + k_2$ in all. The steady state is a good approximation when both of these hold:

- the losses are much faster than the source, so that $q = \dfrac{k_1}{k_{-1} + k_2}$ is much smaller than 1;
- the time is longer than a few times $1/(k_{-1} + k_2)$.

The relative error of [B], and of a rate constant that you get with it, is then at most about $q$.
:::

The number $q$ is easy to remember, because by @eq:nev-hidden it is the hidden substance as a part of A. *If there is little B, you may forget its change.* A stock that is small beside its source cannot hold back much. For the chain, $q$ is $1/r$, and the table shows that the error is that large. With a way back the constant of @eq:nev-whole is better than $q$ says. Its error is about $q$ times $k_{-1}/(k_{-1} + k_2)$, and @exr:nev-equal-constants tests this with numbers.

::: figure fig:nev-fair-or-not {fig=p4-06-fair-or-not width=1 interactive=fair-or-not}
Choose the way back and the way on. The full line is the true B, and the broken line is the steady state. Watch when they lie on each other.
:::

This law has a limit that you should keep in mind. It speaks of a substance that forms at a rate that falls slowly. It does not hold for a hidden substance that makes more of itself, and Chapter 10 has such cases. Then a small amount can grow without end, and nothing is steady.

::: check chk:the-steady-state
1. In a chain $k_1$ is 0.02 and $k_2$ is 0.5 per second. How long is the beginning, and how large is the error of the short formula after it?
2. A learner writes $\frac{\mathrm{d}[\mathrm{B}]}{\mathrm{d}t} = 0$ and concludes that no C forms, "since nothing changes". Which of the pictures of @fig:nev-steady-is-not-still does this learner have in mind?
3. A mechanism has the steps $\ce{A -> B + D}$, $\ce{B + D -> A}$ and $\mathrm{B} \longrightarrow \mathrm{C}$. Write the balance of B, with $k_1$, $k_{-1}$ and $k_2$.
4. @fig:nev-check-fair shows three runs. In which of them may you use a steady state for B, and from when on?
:::

::: figure fig:nev-check-fair {fig=p4-06-check-fair width=1}
For the check question 4. A and B in three runs, as parts of the A at the start. Computed with invented constants.
:::

The law with $k_{-1} + k_2$ below the line has two ends. One of them is so common in chemistry that it has a name of its own, and its short formula is used far more often than it is allowed.
