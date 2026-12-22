---
title: What a mechanism is
---

The equation $\ce{2N2O5 -> 4NO2 + O2}$ has two molecules on the left. If two of them had to meet, twice the gas would give four times the rate. The measured rate is only twice as large, as if each molecule acted by itself. Is the equation wrong, or the measurement?

Neither. The equation counts what goes in and what comes out. It does not say how the change happens, in the same way as a bill does not say in which order you ate. To see the order of events, we must look at single meetings.

## One event at a time {#sec:fas-one-event}

::: definition def:fas-elementary-step (Elementary step) {lean="none: a definition, with nothing to prove"}
An **elementary step** is a change that happens in one event: one molecule breaks or changes its shape, or two molecules meet and react in this meeting. Its equation names the particles that take part in the event.
:::

For an elementary step you can write the rate law from the equation. If one molecule A breaks by itself, twice as many molecules give twice as many breaks, so the rate is $k\,[\mathrm{A}]$. If A must meet B, the rate counts the meetings, as in @sec:why-warm-is-faster, and it is $k\,[\mathrm{A}]\,[\mathrm{B}]$. If two molecules A must meet, it is $k\,[\mathrm{A}]^2$. For an elementary step the coefficients are the orders. For any other equation they need not be. (When one molecule breaks by itself, $k$ also depends a little on the pressure of the gas. Volume P4 shows why.)

So here is an idea that we can test. Suppose that @rxn:fas-n2o5 is one elementary step, in which two $\ce{N2O5}$ meet. Then its order is two. @fig:fas-ruled-out puts this curve on the measured points, next to the curve of a molecule that breaks by itself. Both are fixed by the first halving. Then the points decide, and the meeting of two is out.

::: figure fig:fas-ruled-out {fig=p2-06-ruled-out width=1}
Two ideas with one step, both fixed by the first halving of run 26 [@daniels1921]. The points agree with one molecule that breaks by itself, and they rule out two that must meet.
:::

But one molecule cannot do the whole reaction by itself either. To make one $\ce{O2}$ you need two $\ce{N2O5}$, because the products have four $\ce{NO2}$ for each $\ce{O2}$. So the reaction must have more than one step.

## Steps that add up {#sec:fas-steps-that-add-up}

A **reaction mechanism** is a set of elementary steps that leads from the reactants to the products. The steps, each taken as often as needed, must add up to the equation. Chemists have this one for $\ce{N2O5}$.

::: mechanism mech:fas-n2o5 (How N2O5 falls apart) {reaction=rxn:fas-n2o5 intermediates="NO, NO3"}
Step 1. The molecule breaks at one bond between N and O, and the two parts can come together again. In $\ce{N2O5}$ gas this happens all the time.
$$ \ce{N2O5 <=> NO2 + NO3} $$
Step 2. Now and then the two parts meet in another way, and $\ce{NO3}$ loses an $\ce{O2}$.
$$ \ce{NO2 + NO3 -> NO2 + NO + O2} $$
Step 3. The $\ce{NO}$ takes an oxygen atom from another $\ce{NO3}$.
$$ \ce{NO + NO3 -> 2NO2} $$
Each step has a hill of its own, so the single hill of @fig:fas-profile-n2o5 stands for the whole chain. The two directions of step 1 and step 3 were measured each by itself [@atkinson2004, pages 1580, 1589 and 1591]. Harold Johnston, who worked on this gas for years, tells how his group showed that the rate of 1921 is the net effect of four such events, with step 1 counted forth and back [@johnston2001, pages 20 and 21].
:::

@fig:fas-n2o5-first-step shows the first step with its electrons. The bond has two of them, and each part keeps one. A particle with a single electron like this is a [radical]{.idx}, and most radicals react with what they meet.

::: figure fig:fas-n2o5-first-step {fig=p2-06-n2o5-first-step width=1}
The first step. The bond between N and O breaks, and each part keeps one electron. One resonance form of each particle is drawn.
:::

Do the steps add up? Steps 2 and 3 need one $\ce{NO3}$ each, so step 1 must run twice. In @fig:fas-steps-and-sum everything that stands on both sides is struck out. What is left is the equation.

::: figure fig:fas-steps-and-sum {fig=p2-06-steps-and-sum width=1}
The steps of @mech:fas-n2o5, with the first one taken twice. Both $\ce{NO3}$, the $\ce{NO}$ and one $\ce{NO2}$ stand on both sides and are struck out. The sum is @rxn:fas-n2o5.
:::

::: definition def:fas-intermediate (Intermediate) {lean="none: a definition, with nothing to prove"}
A **reaction intermediate** is a substance that one step makes and a later step uses up. It does not stand in the sum.
:::

Here $\ce{NO3}$ and $\ce{NO}$ are intermediates. You have met one that you can see: in the clock the slow step makes $\ce{I2}$, and the vitamin C uses it up. After the switch no vitamin C is left, and the intermediate stays and turns the glass blue.

By the way, the "slow step" of the clock is not an elementary step. Its equation, @rxn:fas-slow-step, has five particles on the left, and five particles do not meet in one event. It is a sum of steps as well, and this is why its orders had to be measured.

## Does the mechanism give order one? {#sec:fas-mechanism-gives-order}

The steps add up, but this is not enough. They must also give the measured rate law.

::: derivation der:fas-n2o5-order (The order of a reaction with three steps) {lean="none: the same argument as in der:fas-fast-equilibrium, for one molecule that breaks in two"}
Assume that step 1 is much faster than the others, forth and back. Then as many molecules break as are put together again. With the constants $k_\mathrm{f}$ and $k_\mathrm{r}$ of the two directions,
$$ k_\mathrm{f}\,[\ce{N2O5}] = k_\mathrm{r}\,[\ce{NO2}]\,[\ce{NO3}], \qquad\text{so}\qquad [\ce{NO2}]\,[\ce{NO3}] = K\,[\ce{N2O5}] \quad\text{with } K = \frac{k_\mathrm{f}}{k_\mathrm{r}}. $$
Oxygen forms only in step 2, one molecule in each event. In @rxn:fas-n2o5 the number of $\ce{O2}$ is 1, so the rate of the reaction is the rate of step 2:
$$ r = k_2\,[\ce{NO2}]\,[\ce{NO3}] = k_2\,K\,[\ce{N2O5}]. $$ {#eq:fas-n2o5-order}
The order is one. The constant $k_2 K$ has the unit $\mathrm{L/(mol\,s)}$ times $\mathrm{mol/L}$, which is 1/s.
:::

So the order one does not say that the reaction is one molecule that breaks. In the step that makes the oxygen, two particles meet. Their number is set by the $\ce{N2O5}$ that is left, and so the sum looks like a molecule that acts by itself.

A good mechanism also says something new. What happens if you add $\ce{NO}$ at the start? Guess first: is the $\ce{N2O5}$ gone faster, more slowly, or in the same time?

By step 3 the $\ce{NO}$ takes away each $\ce{NO3}$ before it finds an $\ce{NO2}$. Then nothing puts the broken molecules together again, and each break counts. The $\ce{N2O5}$ must go as fast as step 1 breaks it. At 25 °C, in nitrogen at 1 bar, that means a half-life of 16 seconds, computed from the evaluated constants of step 1 [@atkinson2004, page 1591]. Without $\ce{NO}$ it is 5.7 hours. Johnston's group added $\ce{NO}$, and the rate that they measured was that of the first step [@johnston2001, pages 20 and 21].

## Two mechanisms, one law {#sec:fas-two-mechanisms}

A mechanism that gives the wrong law is out. Is a mechanism that gives the right law true? Take the brown gas again, and make it in another way:
$$ \ce{2NO + O2 -> 2NO2} $$
The measured law is $r = k\,[\ce{NO}]^2\,[\ce{O2}]$ [@atkinson2004, page 1573]. The orders are the coefficients. So is it one step, with three molecules that meet at once?

It could be. But here is another mechanism. Two $\ce{NO}$ form a pair and part again, fast. Now and then an $\ce{O2}$ hits a pair before it parts:
$$ \ce{2NO <=> N2O2}, \qquad \ce{N2O2 + O2 -> 2NO2}. $$

::: derivation der:fas-fast-equilibrium (A pair that forms and parts)
Write $a = [\ce{NO}]$, $b = [\ce{O2}]$ and $i = [\ce{N2O2}]$. The pairs form at the rate $k_\mathrm{f}\,a^2$. They part at the rate $k_\mathrm{r}\,i$, and oxygen uses them at the rate $k_2\,i\,b$. There are few pairs at any moment, so nearly as many go as come:
$$ k_\mathrm{f}\,a^2 = k_\mathrm{r}\,i + k_2\,i\,b. $$
If a pair parts much more often than it meets an $\ce{O2}$, then $k_2 b$ is small next to $k_\mathrm{r}$. We leave the last term out and get $i = K a^2$ with $K = k_\mathrm{f}/k_\mathrm{r}$. The rate is that of the second step:
$$ r = k_2\,i\,b = k_2\,K\,a^2\,b. $$ {#eq:fas-fast-equilibrium}
With the last term, $r$ is smaller by the factor $1 + k_2 b/k_\mathrm{r}$. So if $k_2 b$ is at most one percent of $k_\mathrm{r}$, the law is right within one percent.
:::

::: lean der:fas-fast-equilibrium
**A computer checked this.** Lean checked how good the short law is. If $k_2 b$ is at most the part $\varepsilon$ of $k_\mathrm{r}$, then the rate lies between $k_2 K a^2 b/(1 + \varepsilon)$ and $k_2 K a^2 b$. Lean took the balance of the pairs as exact, where the text says "nearly". It did not check how near that is, and it does not know whether the pairs exist.
:::

The same law, and no step with three molecules. @fig:fas-two-mechanisms-one-law has the two side by side. As long as the pairs part so fast, no measurement of concentrations and times can tell them apart, however good it is.

::: figure fig:fas-two-mechanisms-one-law {fig=p2-06-two-mechanisms-one-law width=1}
Two mechanisms, one law. The law fits both, so it cannot choose. A search for $\ce{N2O2}$ can help.
:::

The temperature gives a hint. This reaction gets slower when it is warmer, by 6 percent from 25 to 35 °C [@atkinson2004, page 1573]. One hill that all three must climb together would make it faster. Pairs can explain it: in a warm gas they part sooner, so an $\ce{O2}$ finds fewer of them. But a hint is not a decision. In 1985 a paper on this reaction still had the words "a still unsolved problem" in its title [@olbregts1985].

So the rate law can rule out a mechanism, and it can never prove one. To go further you have to find the intermediate itself. Johnston put it so: "To obtain an unambiguous mechanism, one must abandon conventional indirect methods and measure directly the concentrations of free radical intermediates." [@johnston2001, page 25]

## Orders and coefficients {#sec:fas-orders-and-coefficients}

@fig:fas-order-is-not-coefficient sets the two side by side for five reactions. In two of them the numbers differ, and there you know at once that the reaction has more than one step. In the other three they agree. This allows one step, but it does not show that there is only one.

::: figure fig:fas-order-is-not-coefficient {fig=p2-06-order-is-not-coefficient width=1}
Coefficients and measured orders of the reactants, from [@daniels1921], [@perrine1953] and, for the last three, [@atkinson2004].
:::

::: check chk:what-a-mechanism-is
1. Which particles of @mech:fas-n2o5 never appear in the sum? Which one stands on both sides of step 2, and why is it there?
2. In the clock, is iodide an intermediate? Follow it through the two reactions: which comes first, its use or its making?
3. A reaction $\ce{A + B -> C}$ has the law $r = k\,[\mathrm{A}]$. Can it be one elementary step?
4. Two friends have two mechanisms, and both give the measured law. How can they find out who is wrong?
:::

The mechanism has three steps, and each has its own speed. Yet we measured one rate. Whose?
