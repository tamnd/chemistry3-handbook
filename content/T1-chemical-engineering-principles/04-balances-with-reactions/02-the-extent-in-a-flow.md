---
title: One number for each reaction
---

The box with the ammonia has six numbers: three flows in, three flows out. You have a meter for one of the flows that come out. Is this enough?

## One handle moves all streams {#sec:rxb-one-number}

Hydrogen cannot be used up as it likes. For each molecule of nitrogen that reacts, three molecules of hydrogen go with it, and two molecules of ammonia appear. If you know one of these three changes, you know the other two. It is like the handle of a machine with three wheels. You cannot turn one wheel and leave the others at rest.

In Volume P2 this one number has the name *extent of reaction*, and it is measured in moles (@def:eqp-extent). There the reaction ran in a vessel, once. Here it runs all day in a stream. So we count how often it happens *in each second*. The sign is $\dot\xi$, with the dot of the flows, and its unit is mol/s.

::: theorem thm:rxb-extent (The extent in a flow) {lean="none: the balance of one substance with the counting numbers of the equation put in"}
In a steady box each substance J leaves with
$$ \dot n_\mathrm{J,out} = \dot n_\mathrm{J,in} + \nu_\mathrm{J}\, \dot\xi , $$ {#eq:rxb-extent}
where $\nu_\mathrm{J}$ is its number in the balanced equation, negative for what is used up. If several reactions run, each has its own extent, and you add them:
$$ \dot n_\mathrm{J,out} = \dot n_\mathrm{J,in} + \sum_r \nu_{\mathrm{J}r}\, \dot\xi_r . $$ {#eq:rxb-extents}
:::

Where does it come from? It is the balance @eq:rxb-made for one substance. *Made* minus *used up* is what the reaction changes. The reaction happens $\dot\xi$ times in a second, and each time it changes the substance J by $\nu_\mathrm{J}$. That is all.

For our box, with $\dot n$ in mol/s:

| Substance | $\nu_\mathrm{J}$ | In | Out |
| ------------ | ---: | ---: | ----------------: |
| $\ce{N2}$ | $-1$ | 100 | $100 - \dot\xi$ |
| $\ce{H2}$ | $-3$ | 240 | $240 - 3\dot\xi$ |
| $\ce{NH3}$ | $+2$ | 0 | $2\dot\xi$ |
| together | $-2$ | 340 | $340 - 2\dot\xi$ |

A substance that does not react has the number zero. Its line says "out = in", as it should.

## Straight lines {#sec:rxb-straight-lines}

::: figure fig:rxb-extent-lines {fig=t1-04-extent-lines width=1 interactive=rxb-extent-as-a-handle}
What leaves the box against the extent. Each substance has a straight line, and the slope of the line is its number in the equation. In the moving version you turn the handle and watch the boxes fill and empty.
:::

In @fig:rxb-extent-lines the extent grows from left to right. The nitrogen falls slowly, the hydrogen falls three times as fast, and the ammonia rises. Where does the picture end? At the point where the first line meets zero. A stream cannot be less than nothing. The hydrogen gets there first, at
$$ \dot\xi_\mathrm{max} = \frac{\qty{240}{mol\per s}}{3} = \qty{80}{mol\per s} . $$
So the hydrogen is the limiting reactant, although there is much more of it than of nitrogen. You can see it in the picture without a sum: look which falling line lands first.

Real plants often stop long before. How far a reaction can go is a question for Volume P2, and how fast it goes is a question for a volume on reactors. The balance does not care. It takes the extent that the plant has, and says what follows from it.

## From one meter to the whole table {#sec:rxb-one-meter}

::: example ex:rxb-one-meter (One meter)
*The question.* 100 mol of nitrogen and 240 mol of hydrogen go into the box in each second. A meter in the pipe behind it shows 40 mol/s of ammonia. What else is in the pipe?

*Count.* Two flows that leave are unknown, and the extent is unknown. That makes three. There are three balances, one for each substance. Nothing is free.

*Solve.* Begin with the substance that has the meter: $40 = 2\dot\xi$, so $\dot\xi = 20$ mol/s. Now the others:
$$ \begin{aligned} \dot n_{\ce{N2}} &= 100 - 20 = \qty{80}{mol\per s} \\ \dot n_{\ce{H2}} &= 240 - 3 \times 20 = \qty{180}{mol\per s} . \end{aligned} $$

*Check* with the atoms, which we have not used. Nitrogen: $2 \times 80 + 40 = 200$, as in the feed. Hydrogen: $2 \times 180 + 3 \times 40 = 480$, as in the feed.
:::

::: figure fig:rxb-one-measured-stream {fig=t1-04-one-measured-stream width=1}
One number is measured, and the whole table follows. The numbers in the pale boxes were computed.
:::

This is why one meter can be enough for a pipe with three gases (@fig:rxb-one-measured-stream). You need one measured number for each reaction, and @sec:rxb-how-many-new will make a rule of it.

A warning belongs to the sign. The extent has a meaning only together with its *equation*. Somebody writes $\ce{\frac{1}{2}N2 + \frac{3}{2}H2 -> NH3}$ for the same reaction, and this is allowed. Then the same plant has an extent of 40 mol/s and not of 20. The streams are the same, and only the count of the recipes has changed. So write the equation beside each extent, always.

The extent can be negative, too. This means that the reaction runs backwards: ammonia goes in, and nitrogen and hydrogen come out. The formula needs no change.

::: figure fig:rxb-check-extent {fig=t1-04-check-extent width=1}
Check question. Hydrogen burns in a stream of oxygen: 2 molecules of hydrogen with 1 of oxygen give 2 of water. Which line is the hydrogen?
:::

::: check chk:rxb-extent
1. Answer the question of @fig:rxb-check-extent. Which substance runs out first?
2. In a box runs $\ce{2CO + O2 -> 2CO2}$. 10 mol/s of $\ce{CO}$ and 10 mol/s of $\ce{O2}$ go in, and 6 mol/s of $\ce{CO2}$ come out. What is the extent? What else comes out?
3. How large can the extent in question 2 be at most?
4. A friend finds the extent 3 mol/s for this box, and you find 6 mol/s. You have both calculated without a mistake. How can this be?
:::
