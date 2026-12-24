---
title: Forward and back
---

Watch a film of one event. A molecule $\ce{H2}$ and a molecule $\ce{I2}$ come together, and two HI fly apart. Now run the film backwards. Two HI come together, and $\ce{H2}$ and $\ce{I2}$ fly apart. Nothing in the second film looks wrong. Each picture in it is possible, and no law of motion is broken, because the laws of motion do not care which way the film runs.

::: figure fig:ste-film {fig=p4-04-same-film-backwards width=1}
Four pictures from the film of one step. Read from the left it is $\ce{H2 + I2 -> 2HI}$, read from the right it is the way back. The middle of the film is the same for both. Drawn, not computed.
:::

In this section we take hydrogen and iodine as one step. @sec:what-a-law-cannot-say asks if that is true. The ratio of the two constants comes out the same if the way goes through iodine atoms, because then each step of that list is balanced.

So each step has a way back that goes over the same places in the opposite order. In a fresh mixture you do not see it, because there are no products yet. Later both ways are busy.

::: figure fig:ste-two-streams {fig=p4-04-two-streams width=1}
Hydrogen and iodine at 700 K, each with 20.0 mmol/L at the start. Left, the amounts. Right, the rates of the two directions. The streams meet at a rate that is not zero, and from then on the amounts stand still. Computed with the constants of 1899 [@bodenstein1899].
:::

## Each step balances by itself {#sec:ste-each-alone}

At equilibrium nothing changes. For one step this means that forward and back are equally fast. For a list of many steps there seem to be two ways to stand still. Either each step is balanced by its own way back. Or the steps feed each other in a circle: A gives to B, B gives to C, C gives to A, and every amount stays.

The film decides. At equilibrium nothing in the vessel tells you in which direction time goes. Film the whole mixture, and run the film backwards: the two films must look the same. If the molecules ran round from A to B to C, the film would show it, and the reversed one would show the opposite. So they do not.

::: definition def:ste-detailed-balance (Detailed balance) {lean="none: a principle of physics, which follows from laws of motion that hold in both directions of time"}
At equilibrium each elementary step runs forward exactly as often as backward. This is called **detailed balance**. Each step is balanced by its own way back, and no step is balanced by a detour.
:::

::: figure fig:ste-ring {fig=p4-04-ring-that-cannot-turn width=1}
Three substances in a ring, twice. Left, each pair is balanced by itself. Right, the molecules run round, and the amounts would stay constant too. This does not happen at equilibrium.
:::

That is the answer to our prediction: no. A ring that turned by itself in a closed vessel at one temperature could drive a wheel for ever, and it would take no fuel. If something from outside pays, a ring may turn. Light that falls on the vessel can do it, and food does it in your cells. Then the mixture is not at equilibrium, and the rule says nothing.

## One constant from the other {#sec:ste-one-from-the-other}

::: derivation der:ste-k-from-two-rates (The ratio of the two constants) {lean="none: two lines of algebra"}
Take the step $\ce{A + B <=> 2C}$ with the constants $k_1$ and $k_{-1}$. At equilibrium both directions run equally fast:
$$ k_1\,[\mathrm{A}][\mathrm{B}] = k_{-1}\,[\mathrm{C}]^2 \qquad\text{so}\qquad \frac{k_1}{k_{-1}} = \frac{[\mathrm{C}]^2}{[\mathrm{A}][\mathrm{B}]} = K. $$ {#eq:ste-k-from-two-rates}
Here $K$ is the equilibrium constant of this step, written with concentrations. The concentrations are gone from the left side, so the result holds in any mixture at this temperature, also in one that is far from equilibrium.
:::

::: figure fig:ste-k-is-a-ratio {fig=p4-04-k-is-a-ratio width=1}
Two arrows and one number. Of the three constants of a step you need to measure two. The numbers are those of hydrogen and iodine at 700 K, in the units of the paper of 1899.
:::

P2 warned you that two rates do not prove the law of $K$ for a whole reaction (@sec:far-note-rates). The warning stays right for a sum. Here it is a step, and for a step the two laws are known. For a reaction with many steps you use @eq:ste-k-from-two-rates once for each step.

It is one thing to derive this, and another to look if it is so. For that you need a reaction that is slow enough both ways, and somebody with patience. Max Bodenstein sealed hydrogen and iodine in glass bulbs, and in other bulbs hydrogen iodide. He kept them in vapour baths at a steady temperature, for minutes or for weeks, and then he measured what was in them [@bodenstein1899].

::: figure fig:ste-bulbs {fig=p4-04-bodenstein-bulbs width=1}
The idea of 1899. Two rows of closed bulbs hang in a warm bath. One row begins with hydrogen and iodine, the other with hydrogen iodide. One bulb after the other is taken out, cooled and measured. Drawn from the description, not from a picture.
:::

::: example ex:ste-iodide-forward-back (Two ways to one constant)
At 700 K Bodenstein found 0.172 for the forward constant and 0.00310 for the way back. His unit of concentration is that of a gas at 0 °C and 1 atm, and his unit of time is the minute. At rest, 21.57 percent of the HI were split. Do the three numbers fit?

Begin with 1 of HI. At rest there is $1 - 0.2157 = 0.7843$ of HI, and half of 0.2157 of each element, 0.1079. So
$$ K = \frac{[\ce{HI}]^2}{[\ce{H2}][\ce{I2}]} = \frac{(\qty{0.7843}{})^2}{(\qty{0.1079}{})^2} = \qty{52.9}{}. $$
The way back and $K$ then give a forward constant of $0.00310 \times 52.9 = 0.164$. He had found 0.172. The two agree within 5 percent.

What is this in our units? The unit of concentration is 1/22.414 mol/L, so $k = 0.172 \times 22.414/60 = 0.0643$ L/(mol s). One more step is needed. Bodenstein counts how fast HI grows, and one turn of the equation gives two HI. For $\ce{H2 + I2 -> 2HI}$ as written, $k_1$ is half of it, 0.0321 L/(mol s).
:::

He did this at nine temperatures. @fig:ste-1899 has them all.

::: figure fig:ste-1899 {fig=p4-04-forward-back-1899 width=1}
The constants of 1899, on a scale of powers of ten, against 1/T. Filled dots: the forward constant, measured. Squares: the way back, measured. Crosses: the way back times $K$. If the balance of the step holds, the crosses lie on the dots [@bodenstein1899].
:::

They do, over a factor of 30,000 in the constant. Look more closely, and at the cold end the crosses lie a little too low. Is that chemistry or is it the furnace? @sec:the-iodide-of-1899 gives you the numbers.

## A ring takes one constant away {#sec:ste-ring-law}

Go round the ring A, B, C once. The equilibrium constants of the three steps are $[\mathrm{B}]/[\mathrm{A}]$, $[\mathrm{C}]/[\mathrm{B}]$ and $[\mathrm{A}]/[\mathrm{C}]$. Multiply them, and everything cancels. The product is 1. Each of them is a ratio of two rate constants, and this gives the law.

::: law law:ste-ring (The constants of a ring) {evidence=lab:ste-the-iodide-of-1899 lean="none: it follows in one line from detailed balance"}
When the steps of a mechanism form a closed ring, the product of the rate constants one way round equals the product the other way round. For three substances:
$$ k_\mathrm{AB}\, k_\mathrm{BC}\, k_\mathrm{CA} = k_\mathrm{BA}\, k_\mathrm{CB}\, k_\mathrm{AC}. $$ {#eq:ste-ring}
:::

::: example ex:ste-ring (The sixth constant)
Five constants of a ring are measured, in 1/s: $k_\mathrm{AB}$ = 0.80, $k_\mathrm{BA}$ = 0.20, $k_\mathrm{BC}$ = 0.30, $k_\mathrm{CB}$ = 0.60 and $k_\mathrm{CA}$ = 0.10. The numbers are invented. What is $k_\mathrm{AC}$, and what does the mixture look like at rest?

One way round the product is $0.80 \times 0.30 \times 0.10 = 0.024$. The other way it is $0.20 \times 0.60 \times k_\mathrm{AC} = 0.12\,k_\mathrm{AC}$. So $k_\mathrm{AC} = 0.20$ per second.

The equilibrium constants are $0.80/0.20 = 4$ from A to B, $0.30/0.60 = 0.5$ from B to C, and $0.10/0.20 = 0.5$ from C to A. Their product is 1, as it must be. At rest A, B and C stand as $1 : 4 : 2$. Check one step: from B to C go $0.30 \times 4 = 1.2$, and back come $0.60 \times 2 = 1.2$.
:::

::: figure fig:ste-ring-with-dials {fig=p4-04-ring-with-dials width=1 interactive=ring-with-dials}
Set five constants. The sixth is no longer yours to choose: the figure computes the value that the ring demands, and the amounts at rest. The arrows are as wide as the streams.
:::

Whoever fits six constants to a ring and forgets this has built a machine that runs for ever, on paper.

## The start and the end {#sec:ste-start-and-end}

One use of all this comes back in almost every chapter. At the start of a reaction $\ce{A <=> B}$ there is no B, and the slope shows only the forward constant. Near the end the distance from rest shrinks like $e^{-(k_1 + k_{-1})t}$, so the approach shows the *sum* of the two. Start from pure B, and the first slope is another one, but the approach is the same.

::: figure fig:ste-start-and-end {fig=p4-04-fast-start-slow-end width=1}
The reaction $\ce{A <=> B}$ with $k_1$ = 0.12 and $k_{-1}$ = 0.03 per minute, from pure A and from pure B. Left, the share of B. Right, the distance from the end on a scale of powers of ten: both lines have the slope of 0.15 per minute. Computed, with invented constants.
:::

::: check chk:forward-and-back
1. At equilibrium the forward rate of a step is 3 mmol/(L s). What is the backward rate, and what is the net rate?
2. A step $\ce{A <=> B}$ has $K = 50$ and $k_{-1}$ = 0.040 per second. What is $k_1$? You add a catalyst, and $k_1$ becomes ten times as large. What happens to $k_{-1}$?
3. Find the missing constant in @fig:ste-check-ring.
4. In a lamp-lit vessel the molecules do run round a ring, A to B to C to A. Which condition of detailed balance is broken?
:::

::: figure fig:ste-check-ring {fig=p4-04-check-ring width=0.8}
For the check question 3. A ring with five known constants, in 1/s. The numbers are invented.
:::

So a step has a law, a list has equations, and forward and back hang together. Now turn round. You have the law, from a measurement. How much of the list can you read from it?
