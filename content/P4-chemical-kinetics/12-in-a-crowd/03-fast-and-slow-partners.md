---
title: Fast and slow partners
---

Most partners are not perfect. They meet, they bump a hundred times, and then they part and nothing has happened. Now a reaction needs two things, one after the other. First comes the *way*: the partners must find each other. Then comes the *act*: while they are together, one of the bumps must succeed. Which of the two sets the rate?

## Two resistances in a row {#sec:cro-in-a-row}

You need one more constant. Let $k_\mathrm{act}$ be the rate constant that the pair would have if the way cost nothing. In other words, the partner B would always be as frequent beside A as it is everywhere else.

In truth it is less frequent there. The reaction takes B away, and the stream must bring new B. Say that the concentration at the touching distance is $c_d$, somewhere between 0 and $c$. When nothing changes any more, what arrives is also what reacts:
$$ k_\mathrm{D}(c - c_d) = k_\mathrm{act}\,c_d. $$ {#eq:cro-arrives-reacts}
On the left is the stream, as in @der:cro-smoluchowski, only that the slope now ends at $c_d$ and not at zero. On the right is the act. The whole constant $k$ is what you measure from the outside, and for it $k\,c = k_\mathrm{act}\,c_d$. Solve the first equation for $c_d$ and put it into the second.

::: law law:cro-way-and-act (The way and the act) {lean="none: follows from a balance, under the ideal of a steady stream"}
If two partners must first meet by diffusion and then react with the constant $k_\mathrm{act}$, the whole constant is
$$ \frac1k = \frac{1}{k_\mathrm{D}} + \frac{1}{k_\mathrm{act}}, \qquad\text{or}\qquad k = \frac{k_\mathrm{D}\,k_\mathrm{act}}{k_\mathrm{D} + k_\mathrm{act}}. $$ {#eq:cro-way-and-act}
:::

Read $1/k$ as a resistance. The way has one and the act has one, they stand in a row, and in a row resistances add (@fig:cro-way-and-act). It is the law of two narrow doors, one behind the other. The narrower door decides, and if one of them is a hundred times as wide as the other, you can forget it.

::: figure fig:cro-way-and-act {fig=p4-12-way-and-act width=1}
Two resistances in a row. Above, the act is slow, and nearly the whole resistance is there. Below, the act is fast, and nearly all of it is on the way. The length of a bar is the resistance $1/k$.
:::

::: example ex:cro-way-and-act (Four partners, two liquids)
In water the limit is $7.4 \times 10^{9}$ L/(mol s). What is the whole constant for $k_\mathrm{act}$ = $10^8$, $10^9$, $7.4 \times 10^9$ and $10^{11}$? And what is it in a liquid that is twice as thick?

*Solution.* In the thick liquid the limit is $3.7 \times 10^9$, and the act stays as it is. @eq:cro-way-and-act gives this table, in L/(mol s).

| $k_\mathrm{act}$ | $k$ in water | $k$, twice as thick | left |
| ----------- | ----------- | ----------- | ------ |
| $1.0 \times 10^{8}$ | $0.99 \times 10^{8}$ | $0.97 \times 10^{8}$ | 99 % |
| $1.0 \times 10^{9}$ | $8.8 \times 10^{8}$ | $7.9 \times 10^{8}$ | 89 % |
| $7.4 \times 10^{9}$ | $3.7 \times 10^{9}$ | $2.5 \times 10^{9}$ | 67 % |
| $1.0 \times 10^{11}$ | $6.9 \times 10^{9}$ | $3.6 \times 10^{9}$ | 52 % |

*Check.* The slow partner in the first line does not notice the thick liquid. The fast one in the last line loses nearly half. In the third line the two resistances are equal, and $k$ is half of the limit.
:::

In @fig:cro-which-one you see the whole constant against the act. On the left the line climbs: better partners, a higher rate. Then it bends, and on the right it is flat. *There no improvement of the partner helps any more.* An enzyme that has come so far has nothing left to win, except by getting its partner nearer.

::: figure fig:cro-which-one {fig=p4-12-which-one-sets-it width=0.95}
The whole constant $k$ against $k_\mathrm{act}$ in water at 25 °C. Dashed: the act by itself, and the limit. The two dashed lines cross where both resistances are equal. Computed from @eq:cro-way-and-act.
:::

## A test with a spoon of glycerol {#sec:cro-test}

You have measured one rate constant, $2 \times 10^{9}$ L/(mol s). Is it set by the way or by the act? The number does not tell you, because it lies below the limit, and you do not know why. But the example shows a test. *Make the liquid thicker and measure again.* If the rate falls as the viscosity grows, the way sets it. If it stays the same, the act sets it (@fig:cro-thicker). Manfred Eigen named this difference in his Nobel lecture: when the chemical step is slower than the parting of the pair, the rate does not depend on the viscosity [@eigen1967, page 170].

::: figure fig:cro-thicker {fig=p4-12-thicker-liquid width=0.95}
Two reactions in water that is made thicker, each as a share of its constant in water. The one that waits for the way falls with $1/\eta$. The one that waits for the act does not notice. Computed for $k_\mathrm{act}$ = $10^{11}$ and $10^{7}$ L/(mol s).
:::

There is a better way to draw it. Put @eq:cro-limit into @eq:cro-way-and-act:
$$ \frac1k = \frac{1}{k_\mathrm{act}} + \frac{3}{8RT}\,\eta. $$ {#eq:cro-test-line}
So $1/k$ against $\eta$ is a *straight line*. Where it starts, at $\eta = 0$, you read the act by itself. That is a liquid that nobody has, and still you know the constant in it. The slope is the way. At 25 °C it should be $1.5 \times 10^{-10}$ L⁻¹ mol s for each mPa s, if the partners are balls of one size without a charge. In @fig:cro-test you choose the act and make the liquid thicker.

::: figure fig:cro-test {fig=p4-12-viscosity-test width=1 interactive=viscosity-test}
The line of the test for three partners: a slow act, a middle one and a fast one. Points: invented measurements. The slope is the same in all three, but only on the right does it make up most of the height. In the reader you choose the act and the viscosity.
:::

::: pitfall pit:cro-only-thicker (Only thicker?)
Whoever adds glycerol or sugar to water makes it thicker, but not *only* thicker. The new molecules also hold ions and poles in another way than water does, and this can change the act (@sec:the-solvent-moves-the-hill). So a careful person makes the liquid thicker with two different substances. If both give the same line, it was the viscosity.
:::

## Fast does not mean without a hill {#sec:cro-no-barrier}

One more wrong step is near. A reaction is at the limit, so it has no barrier: is this right? Look at the last line of the table in @ex:cro-way-and-act. The act has a constant of $10^{11}$. By @eq:pas-height this belongs to a height of 10.2 kJ/mol. That is a hill of four times $RT$, and only one pair in 60 has the energy at a given moment. But the cage gives the pair a hundred bumps, and one of them is enough. *A hill can hide behind the way.* At the limit you learn nothing about the act, except that it is not slow.

::: check chk:fast-and-slow-partners
1. In @fig:cro-check-viscosity three reactions were run in liquids of growing viscosity. For which one does the way set the rate, for which one the act, and what is the matter with the third?
2. The way has a constant of $6 \times 10^9$ and the act of $3 \times 10^9$ L/(mol s). What is the whole constant?
3. A chemist finds a catalyst that makes the act a hundred times as fast. The whole rate grows by a factor of two. Where was the reaction on the curve of @fig:cro-which-one before?
4. What do you read where the line of @eq:cro-test-line meets the axis at $\eta = 0$?
:::

::: figure fig:cro-check-viscosity {fig=p4-12-check-viscosity width=1}
For check question 1. Three reactions and their rate constants in liquids of growing viscosity, each as a share of the first value. The numbers are invented.
:::
