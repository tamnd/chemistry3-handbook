---
title: Work is an area
---

A chemist drops a tablet into water, and it makes 5 litres of gas. The gas needs room. But the room is not empty: the air is there already, and it presses on each square centimetre like a mass of one kilogram that stands on it. So the new gas must push the old air away. That costs energy, even if nobody sees a piston.

## Pushing back the air {#sec:acc-pushing-back}

To calculate the cost, put the gas into a cylinder with a piston (@fig:acc-piston). From outside presses the constant pressure $p_\mathrm{ext}$. The piston has the area $A$, so the force on it is $p_\mathrm{ext}A$. Now the gas pushes the piston out by the length $\Delta x$.

::: figure fig:acc-piston {fig=p3-02-piston-lifts-weight width=0.98}
A gas pushes a piston against the pressure from outside. The force times the way is the pressure times the change of the volume.
:::

Work is force times way, and the volume has grown by $\Delta V = A\,\Delta x$. The gas has pushed, so energy has left it, and the sign is negative:
$$ w = -p_\mathrm{ext}\,A\,\Delta x = -p_\mathrm{ext}\,\Delta V. $$ {#eq:acc-work}

For the 5 litres of gas in air of 1 bar this gives
$$ w = -\qty{100{,}000}{Pa} \times \qty{0.0050}{m^3} = \qty{-500}{J}. $$

There is a short cut that is worth keeping: 1 L times 1 bar is 100 J. In the other direction the same formula works too. When the air pushes a gas together, $\Delta V$ is negative and $w$ is positive.

Two questions come up again and again. *Why the pressure from outside and not that of the gas?* Because the work is what arrives outside. If the gas presses harder than needed, the piston gets faster, and it hits a stop or swings until friction has calmed it. This extra energy stays in the gas and the piston as warmth. It has never been outside. *And where is the piston when a tablet makes gas in a glass?* The air is the piston. Its surface is only harder to see.

## One step, two steps, many steps {#sec:acc-many-steps}

Take 1 mol of an ideal gas at 300 K and 3 bar. It has 8.31 L. Outside is 1 bar, and at the end the gas has 1 bar and 24.9 L. The whole cylinder stands in a big bath of 300 K, so the temperature is 300 K at the start and at the end. How much work can the gas give?

**One step.** We let the piston go against 1 bar. The gas gives $\qty{1}{bar} \times \qty{16.6}{L} = \qty{1.66}{kJ}$. In a drawing of the pressure outside against the volume this is a rectangle (@fig:acc-steps). It is low, because the gas had little to push against.

**Two steps.** We first put weights on the piston so that it feels 2 bar. The gas grows to 12.5 L. Then we take the weights off, and it grows against 1 bar to the end. Two rectangles are 2.08 kJ. The same gas went between the same two states and gave a quarter more.

**Many steps.** With each step more, the stairs come closer to the curve $p = nRT/V$ of the gas itself. They never cross it, because a gas cannot push a piston that presses harder than it does. So there is a border, and it is the area under the curve.

::: figure fig:acc-steps {fig=p3-02-one-step-two-steps-many width=1}
The work of one mole that grows from 3 bar to 1 bar at 300 K, with one step, with two steps and with a great many. The coloured area is the work that the gas gives.
:::

::: derivation der:acc-slow-work (The work on the slowest path of an ideal gas)
1. In a tiny step the pressure outside is only a tiny bit lower than that of the gas. So we set $p_\mathrm{ext} = p$, and the work of the step is $-p\,\mathrm{d}V$.
2. All steps together are the area under the curve:
$$ w = -\int_{V_1}^{V_2} p\,\mathrm{d}V. $$ {#eq:acc-area}
3. For an ideal gas $p = nRT/V$. The bath holds $T$, so $nRT$ stands before the integral, and the integral of $1/V$ is the logarithm:
$$ w = -nRT\,\ln\frac{V_2}{V_1}. $$ {#eq:acc-w-isothermal}
:::

::: lean der:acc-slow-work
**A computer checked this.** Lean checked @eq:acc-w-isothermal for an ideal gas at one temperature, also when the gas is pressed together. It also compared the slowest path with one single step against the pressure at the end. For each gas that grows, the single step gives less work. That the pressure outside follows the gas on the whole way went in as it is. In a real cylinder the piston needs a small difference to move.
:::

For our gas the logarithm of 3 is 1.0986, and the work is $-\qty{8.314}{} \times 300 \times 1.0986\;\mathrm{J} = \qty{-2.74}{kJ}$. This is the most that anybody can get out of this gas on the way between these two states in a bath of 300 K.

Now push the gas back. If you do it in one step, you must press with 3 bar all the way, and it costs 4.99 kJ. With more steps it gets cheaper, down to the same 2.74 kJ:

| Steps with equal ratios of pressure | 1 | 2 | 3 | 5 | 10 | 100 | border |
| ------------------------- | ---- | ---- | ---- | ---- | ---- | ---- | ---- |
| the gas gives on the way out, kJ | 1.66 | 2.11 | 2.29 | 2.46 | 2.60 | 2.73 | 2.74 |
| pushing it back costs, kJ | 4.99 | 3.65 | 3.31 | 3.06 | 2.90 | 2.76 | 2.74 |

(With equal ratios the two steps go over 1.73 bar, and not over 2 bar as before. This is a little better.) Look at the two rows from left to right. A hurried user gets little out and pays much for the way back. A patient one loses nearly nothing. Only on the slowest path do the two numbers meet, and there one can go back and forth and nothing in the world has changed. No real machine reaches this path, because it would take forever. But you will meet it on many pages, for it is the border of what is possible. Chapter 4 starts from here.

@fig:acc-area-under-push is this table as a moving figure. Look at the white gap between the stairs and the curve.

::: figure fig:acc-area-under-push {fig=p3-02-area-under-push width=0.98 interactive=area-under-push}
The way out against stairs of the outer pressure. Here there are four steps with equal ratios, and the gas gives 2.40 kJ.
:::

For an ideal gas in a bath the energy does not change (@sec:state-or-path), so all the work comes in as heat: $q = -w$. In one step the bath gives 1.66 kJ, and on the slowest path 2.74 kJ. The work depends on the path, and so does the heat, and their sum is zero both times.

## No push, no work {#sec:acc-no-push}

What is the smallest work? Let the outside be empty. Then $p_\mathrm{ext} = 0$, and @eq:acc-work gives $w = 0$ (@fig:acc-empty-room). The gas rushes into the empty half, and nobody has been pushed.

::: figure fig:acc-empty-room {fig=p3-02-empty-room-no-work width=0.96}
Two bulbs with a tap, one of them empty. After the tap is opened, the gas fills both. Nothing outside has moved.
:::

If the bulbs are wrapped so that no heat passes, then $q = 0$ as well, and the first law says $\Delta U = 0$. The energy of an ideal gas depends only on its temperature, so its temperature does not change. This surprises many people. They have heard that a gas gets cold when it expands. It does, but only if it pushes something. To grow costs nothing.

You can also see it with the molecules. A molecule that flies through an open tap keeps its speed. One that hits a piston which moves away comes back slower. In @sec:no-heat-gets-in we will count this.

For a real gas there is a small change. Its molecules pull on each other, and to move them apart takes some of their motion. Chapter 8 comes back to this.

## The same end by two roads {#sec:acc-slow-and-fast}

@fig:acc-slow-and-fast has two ways out of one state. On the slow way heat comes in from the bath, and the pressure falls because the volume grows. On the fast way there is no time for heat. The gas pays its work from its own stock, gets colder, and so its pressure falls faster. The curve is steeper, and the area below it is smaller.

::: figure fig:acc-slow-and-fast {fig=p3-02-slow-and-fast width=0.98}
One mole of nitrogen, treated as an ideal gas, grows from 8.31 L to 24.9 L. Upper curve: slowly in a bath of 300 K. Lower curve: without heat. The areas are 2.74 kJ and 2.22 kJ.
:::

The lower curve needs a formula that you do not have yet. @der:acc-adiabat has it.

Pressure and volume are not the only pair that gives work. Each kind of work is a push times a way, and each has its own two letters.

| What is pushed | The push | The way | Work on the system |
| -------------------- | ------------------------ | ---------------------- | ------------------ |
| a volume | pressure $p$ | change of the volume | $-p\,\mathrm{d}V$ |
| a spring or a wire | force $F$ | change of the length | $F\,\mathrm{d}l$ |
| the surface of a drop | tension of the surface $\gamma_\mathrm{s}$ | change of the area | $\gamma_\mathrm{s}\,\mathrm{d}A$ |
| a charge in a wire | voltage $E$ | charge that passes | $E\,\mathrm{d}Q$ |
| a weight | $mg$ | change of the height | $mg\,\mathrm{d}h$ |

Up to the end of this chapter only the first row counts. We write "only volume work" when we mean it.

::: check chk:work-is-an-area
1. @fig:acc-check-area shows three paths from A to B. On which one does the gas give the most work, and on which one the least?
2. A gas grows by 2.0 L against 1.0 bar. How many joules leave it as work?
3. On the Moon there is no air. A valve on a bottle of gas is opened there. How much work does the gas do on its surroundings?
4. Why does the line of the table "pushing it back costs" lie above the line "the gas gives" for each number of steps?
5. An ice cube melts under the air of the kitchen. The water takes less room than the ice. What is the sign of $w$ for the ice?
:::

::: figure fig:acc-check-area {fig=p3-02-check-which-area width=0.79}
For question 1. Three paths between the same two states.
:::

Work is an area below the pressure that is overcome. Next we let a gas get warm, and the area shows up on the bill.
