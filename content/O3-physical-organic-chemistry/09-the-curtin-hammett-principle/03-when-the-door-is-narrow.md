---
title: When the door is narrow
---

Wall the door up. The 90 guests in room A can leave only through the gate, and the 10 in room B only down the slide. The slide is empty after a few minutes, and the gate goes on all night. At the end 90 people stand outside the gate and 10 outside the slide. The speeds of the exits have decided *when* people leave, and not where. Now the heads do count.

So there are two limits. With a wide door the passes decide, and with a closed door the shares decide.

::: figure fig:cuh-two-limits {fig=o3-09-two-limits width=1}
The two limits and the case between them, with the question that each one answers.
:::

## Between the limits {#sec:cuh-between}

What happens in between? Take a model with numbers. The shapes stand 10 to 1, so $K = 0.10$. The exit of A has the constant 0.10 per second, and the exit of B has 10 per second. If the door is wide, the ratio of the products is $0.10 \times 10/0.10 = 10$, in favour of B. If the door is closed, it is 0.10, in favour of A. The two limits lie a factor of one hundred apart.

Let $k_\mathrm{d}$ be the constant of the door from the rare shape to the common one. The way from A to B is then $K k_\mathrm{d}$, a tenth of it, because the balance must hold. We start with the shapes in balance and let everything run to its end.

::: derivation der:cuh-any-door (The ratio at the end, for any door) {lean="none: two linear balances solved on the page"}
*One.* Follow one shape through the whole run. Let $a$ be the concentration of A added up over all time, $a = \int_0^\infty [\mathrm{A}]\,\mathrm{d}t$, and $b$ the same for B. The products at the end are $k_\mathrm{A}a$ and $k_\mathrm{B}b$.

*Two.* At the end no B is left. What was there at the start, $[\mathrm{B}]_0$, and what came in through the door, $Kk_\mathrm{d}\,a$, has gone out through the door or the exit:
$$ [\mathrm{B}]_0 + Kk_\mathrm{d}\,a = (k_\mathrm{d} + k_\mathrm{B})\,b. $$

*Three.* The same for A, with $[\mathrm{A}]_0$ at the start: $[\mathrm{A}]_0 + k_\mathrm{d}\,b = (Kk_\mathrm{d} + k_\mathrm{A})\,a$.

*Four.* The run starts in balance, so $[\mathrm{B}]_0 = K[\mathrm{A}]_0$. Solve the two equations for $b/a$ and multiply by $k_\mathrm{B}/k_\mathrm{A}$:
$$ \frac{[\mathrm{P_B}]}{[\mathrm{P_A}]} = K\,\frac{k_\mathrm{B}}{k_\mathrm{A}} \times \frac{k_\mathrm{d}(1 + K) + k_\mathrm{A}}{k_\mathrm{d}(1 + K) + k_\mathrm{B}}. $$ {#eq:cuh-any-door}

*Five.* Look at the ends. If $k_\mathrm{d}$ is much larger than both exits, the fraction is 1, and @eq:cuh-principle is back. If $k_\mathrm{d} = 0$, the fraction is $k_\mathrm{A}/k_\mathrm{B}$, and the ratio is $K$: the shares.
:::

::: example ex:cuh-narrow-door (Four doors)
*Model. $K = 0.10$, $k_\mathrm{A} = 0.10$ and $k_\mathrm{B} = 10$ per second. What is the ratio at the end for doors of 1, 10, 100 and 1000 per second?*

*Solution.* For $k_\mathrm{d} = 1$ the fraction is $(1.1 + 0.1)/(1.1 + 10) = 0.108$, and the ratio is 1.1. The others in the same way:

| Door $k_\mathrm{d}$, 1/s | closed | 1 | 10 | 100 | 1000 | wide |
| --- | --- | --- | --- | --- | --- | --- |
| P~B~ to P~A~ | 0.10 | 1.1 | 5.3 | 9.2 | 9.9 | 10 |

*Look back.* The door has to be compared with the *faster* exit, 10 per second. A door that is ten times as fast already gives 9.2 of the full 10. The general article has the same rule of thumb: ten times is enough [@wikipediacurtinhammett2026].
:::

::: figure fig:cuh-door-wide-to-closed {fig=o3-09-door-from-wide-to-closed width=1 interactive=door-by-door}
Model. The ratio at the end against the speed of the door. On the left the shares decide, on the right the passes. In the moving figure you choose the door and follow both shapes and both products in time.
:::

Here is the answer to your guess from the start of the chapter. When the door gets narrower, the exit of the *full* room gains. The slide has used up the few guests in its room, and new ones come too slowly.

## The ratio that drifts {#sec:cuh-drift}

How do you notice a narrow door, if you see only products? Follow the ratio during the run.

::: figure fig:cuh-middle-case-in-time {fig=o3-09-middle-case-in-time width=1}
Model, with the numbers of @ex:cuh-narrow-door. The ratio of all product made so far, against time. All doors start at 10, and only the wide one stays there.
:::

@fig:cuh-middle-case-in-time has a surprise in it. All curves begin at the same point, at 10 to 1. In the first moment the shapes are still in balance, whatever the door does, because they were in balance before. Share times speed holds, and B wins. Then B runs low. With a wide door it is filled up at once, and nothing changes. With the door of 1 per second the ratio falls to 6.5 after a tenth of a second, to 1.8 after one second and to 1.1 at the end.

So a ratio that *drifts* says that the balance of the shapes is disturbed, or that something else changes in the flask. A ratio that stays agrees with a wide door. It does not show it, because two ways from one single shape have a constant ratio, too.

::: pitfall pit:cuh-one-late-sample (One sample at the end)
A ratio that was read once, at the end, cannot tell you which of the limits you are in. Take samples at 5 %, 50 % and 100 %.
:::

## How to time the door {#sec:cuh-time-the-door}

Three measurements put a number to the door or compare it with the exits.

::: figure fig:cuh-how-to-time-the-door {fig=o3-09-how-to-time-the-door width=1}
Three ways to ask how fast the door is: melt two peaks into one, change the amount of the partner, and start with one pure shape in the cold.
:::

**Melt two peaks.** In an NMR spectrometer two shapes give two peaks while they change slowly, and one peak when they change fast. At the temperature where the two equal peaks melt into one, the constant is $\pi\,\Delta\nu/\sqrt{2}$ (@law:exh-melting-rate). For peaks that are 100 Hz apart this is 222 per second. A reaction with a half-life of an hour has $1.9 \times 10^{-4}$ per second. The door is a million times as fast, and you may use the principle without any worry.

**Change the partner.** Often the exit needs a partner, and the door does not. With twice as much partner both exits run twice as fast, and the door stays as it is. If the ratio of the products does not move, the door is wide. If it moves towards the shares, the door is narrow. This is the cheapest test, because it needs no machine that times anything.

**Start with one shape.** Sometimes one shape can be had in a pure form, for example as a crystal that is dissolved in the cold. If the products are the same as from the mixture, the shapes forgot their start before they reacted. If they are not the same, the exits were faster than the door.

::: check chk:when-the-door-is-narrow
1. @fig:cuh-check-wide-or-narrow has three runs. In which of them is the door wide? In which is it narrow? In which can you not say it?
2. In a run the ratio is 4 to 1 with little partner and 4 to 1 with ten times as much. What follows?
3. The two exits have 0.002 and 0.05 per second, and the door has 3 per second. By how many percent does the ratio miss the wide limit? Take $K = 0.10$.
4. Finish the sentence: "The shares of the shapes decide the products, if ______".
:::

::: figure fig:cuh-check-wide-or-narrow {fig=o3-09-check-wide-or-narrow width=1}
Model. The ratio P~B~ to P~A~ in three runs, each at several times.
:::
