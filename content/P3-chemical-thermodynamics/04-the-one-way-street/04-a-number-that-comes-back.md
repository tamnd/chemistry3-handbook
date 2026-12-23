---
title: A Number That Comes Back
---

## A sum that closes {#sec:one-round-trip}

The best round takes 2882 J from the hot bath and gives 1729 J to the cold one. The heats do not cancel, because a part became work. But look at @eq:one-heat-ratio once more. Move the heats to one side and the temperatures to the other, and it says

$$ \frac{q_\mathrm{h}}{T_\mathrm{h}} + \frac{q_\mathrm{c}}{T_\mathrm{c}} = 0. $$ {#eq:one-sum-zero}

In numbers, $2882/500 = 5.76$ and $1729/300 = 5.76$. Heat divided by the temperature at which it crosses comes in with stroke 1 and goes out with stroke 3, and nothing is left behind. @fig:one-sum-of-q-over-t has the table.

You know this behaviour. The volume does it, the pressure does it, the energy does it: after a round trip all of them are back, because they belong to the state and not to the way. If $q/T$ adds up to zero on *every* reversible round, there is a quantity of state behind it.

::: figure fig:one-sum-of-q-over-t {fig=p3-04-sum-of-q-over-t width=1}
The four strokes in three columns. The heats do not add up to zero, and the works do not either. Heat over temperature does.
:::

::: derivation der:one-entropy-is-a-state-function (There is a function S) {lean="none: it rests on the second law; the last step is the test of an exact differential"}
**Any round is many small Carnot rounds.** Draw a reversible round of some substance in the plane of $p$ and $V$, and lay a net of isotherms and adiabats over it, as in @fig:one-round-trip-in-squares. Each mesh of the net is a small Carnot round, and @eq:one-sum-zero holds for it, whatever the substance is (@sec:one-no-better).

**The inside cancels.** Add the sums of all meshes. Each line inside is used twice, once by the mesh on its left and once by the mesh on its right, in opposite directions. The heats on it cancel. Only the edge is left. It is a path in small stairs. An area in this plane is work, and with a finer net the areas between the stairs and the round go to zero. With them go the differences in work, and so in heat, because the energy is the same wherever the two lines meet. So the smooth round has the same sum as the stairs, and for each reversible round
$$ \oint \frac{\mathrm{d}q_\mathrm{rev}}{T} = 0. $$ {#eq:one-loop}
The circle on the integral means "once round", and the index says that the path is reversible.

**Two ways, one number.** Go from state 1 to state 2 on one reversible path and back on another one. The whole trip gives zero, so both paths give the same number between 1 and 2. This number is the change of a function of state:
$$ \Delta S = \int_1^2 \frac{\mathrm{d}q_\mathrm{rev}}{T}, \qquad \mathrm{d}S = \frac{\mathrm{d}q_\mathrm{rev}}{T}. $$ {#eq:one-entropy}
:::

This $S$ is the entropy that you know. In volume P2 a count of ways gave $\Delta S = q/T$ for a little heat, and here two sentences about machines give the same formula. Clausius found it on the way of the machines and gave it its name in 1865 [@clausius1867, p. 357]. The count came later, and @sec:one-double-the-room lets the two ways meet.

::: figure fig:one-round-trip-in-squares {fig=p3-04-round-trip-in-squares width=1}
A round trip on a net of isotherms and adiabats. The smooth line is the round, and the line in steps is the edge of the meshes, the stairs. Each mesh is a small Carnot round. On each line inside, two neighbours run against each other and cancel. The edge is left.
:::

There is a second way to see it, and it takes three lines. For an ideal gas a small reversible step takes in $\mathrm{d}q = C_V\,\mathrm{d}T + p\,\mathrm{d}V$. Volume F1 has a test for such small steps (@eq:var-exact-test), and $\mathrm{d}q$ fails it. Now divide by $T$ and put in $p = nRT/V$:

$$ \frac{\mathrm{d}q_\mathrm{rev}}{T} = \frac{C_V}{T}\,\mathrm{d}T + \frac{nR}{V}\,\mathrm{d}V. $$ {#eq:one-gas-step}

The first factor has no $V$ in it and the second has no $T$, so both slopes of the test are zero, and it passes. The division by $T$ has turned a thing of the path into a thing of the state. With a constant $C_V$ you can add up the steps at once:

$$ \Delta S = C_V\ln\frac{T_2}{T_1} + nR\ln\frac{V_2}{V_1}. $$ {#eq:one-gas-entropy}

At constant pressure all heat is $C_p\,\mathrm{d}T$, for a gas, for water and for steel. Then

$$ \Delta S = C_p\ln\frac{T_2}{T_1}. $$ {#eq:one-warm-entropy}

## Does steam know it? {#sec:one-steam}

An ideal gas is a kind witness, because our derivation began with it. Take a substance that is not ideal, and take two paths. One mole of steam starts at 140 °C and 1 bar and ends at 200 °C and 2 bar. It can get warm first and be pressed then, or be pressed first and get warm then. @fig:one-steam-two-paths has both, and @fig:one-steam-in-numbers has the sums of the example. The numbers come from the steam table of NIST [@nistfluid2026].

::: figure fig:one-steam-two-paths {fig=p3-04-steam-two-paths width=1}
Two paths for one mole of steam from 140 °C and 1 bar to 200 °C and 2 bar. The heat of each leg stands beside it, and below it the entropy of the leg.
:::

::: example ex:one-steam-two-paths (Two paths, two heats, one entropy)
We use only energies and volumes from the table, and compute the heats and $q/T$ from them.

**Warm first.** At 1 bar the enthalpy goes from 49.663 to 51.802 kJ/mol, so the steam takes in 2139 J. In three steps of 20 K, each divided by its middle temperature:
$$ \frac{715}{\qty{423.15}{}}+\frac{712}{\qty{443.15}{}}+\frac{712}{\qty{463.15}{}} = \qty{1.690}{}+\qty{1.607}{}+\qty{1.537}{} = \qty{4.834}{J/K}. $$
Then the pressure goes up at 200 °C. The area under the curve of $p$ against $V$ is the work, and eleven volumes of the table give $w = \qty{2730}{J}$. The energy falls by 64 J. So $q = -64 - 2730 = \qty{-2794}{J}$, and with 473.15 K this is $-5.905$ J/K. The sum is $4.834 - 5.905 = \qty{-1.07}{J/K}$.

**Press first.** At 140 °C the work is 2384 J and the energy falls by 118 J, so $q = \qty{-2502}{J}$. Divided by 413.15 K this is $-6.056$ J/K. Then the steam warms at 2 bar and takes in 2205 J, in steps $744/423.15 + 734/443.15 + 727/463.15 = \qty{4.984}{J/K}$. The sum is $4.984 - 6.056 = \qty{-1.07}{J/K}$.

**Compare.** The heats are $2139 - 2794 = \qty{-655}{J}$ on one path and $2205 - 2502 = \qty{-297}{J}$ on the other. They differ by more than a factor of 2. The entropies are the same.
:::

What does this test show? The table is made from one equation that was fitted to the measurements of many laboratories. The people who made the equation knew the second law, so the table obeys it, as it must. The test on nature lies deeper: one equation that obeys the law fits volumes and heats that were measured in different ways and in different places. In the data lab you make this test with your own steps.

::: figure fig:one-steam-in-numbers {fig=p3-04-steam-in-numbers width=1}
The example as an account. The last line is what the steam table itself prints for the entropy, 135.26 minus 136.33 J/(mol K).
:::

## Heat as an area {#sec:one-ts-area}

Turn @eq:one-entropy round, and it reads $\mathrm{d}q_\mathrm{rev} = T\,\mathrm{d}S$. So in a plane with $T$ up and $S$ to the right, the heat of a reversible path is the area under it, as work is the area in the plane of $p$ and $V$. @fig:one-ts-area-is-heat has the best round again. The area under stroke 1 is the heat from the hot bath, the area under stroke 3 is the heat to the cold bath, and the rectangle between them is the work. You read the share from two heights: $(T_\mathrm{h}-T_\mathrm{c})/T_\mathrm{h}$. This is the whole of @eq:one-carnot, without a logarithm.

::: figure fig:one-ts-area-is-heat {fig=p3-04-ts-area-is-heat width=1}
Heat is an area under a path in the plane of $T$ and $S$. The hot bath gives the whole column, 2882 J. The lower part, 1729 J, goes to the cold bath, and the upper part is work.
:::

## A fast event has an entropy too {#sec:one-fast-events}

@eq:one-entropy asks for a reversible path, and no real event runs on one. Is the formula useless for real events? No, because $S$ belongs to the state. The two ends of a fast event are calm states, and it does not matter how the system came from one to the other. So take the two ends, forget the event, and compute along a slow path that you choose. @fig:one-where-to-measure shows this for a gas that streams into an empty flask. Its heat is zero, but its $\Delta S$ is not, because $q$ of the *fast* path may not stand in the formula.

::: figure fig:one-where-to-measure {fig=p3-04-where-to-measure width=1}
How to find the change of entropy for a fast event. The fast way gives no number. The slow way between the same two ends gives it.
:::

What does $q/T$ give on a real path? Take a real station, Sizewell B from @fig:one-real-power-stations. For 1000 J from the hot side at 581 K, 640 J go to the cold side at 288 K:

$$ \frac{\qty{1000}{J}}{\qty{581}{K}} - \frac{\qty{640}{J}}{\qty{288}{K}} = \qty{1.72}{J/K}-\qty{2.22}{J/K} = \qty{-0.50}{J/K}. $$

The sum of a real round is below zero. This holds for all of them, because an engine with a sum above zero would beat the best round. It also holds for a round with more than two baths. Small best rounds can feed each of these baths from one common store, and with a sum above zero the whole would make work out of the heat of one bath.

Now go from state 1 to state 2 on the real path, and come back on a slow one. The whole is a real round, so its sum is not above zero. The slow way back gives $-\Delta S$. So the sum of $q/T$ on the real path, minus $\Delta S$, is not above zero. In other words: with the temperature of the bath, the sum of $q/T$ on a real path is *smaller* than $\Delta S$, and only on a slowest path are the two equal. In words, a system gains at least as much entropy as came in with the heat. This is the inequality of Clausius. The rest was made on the way, inside, by friction, by jumps, by heat over a gap.

::: law law:one-second-law (The second law with a number) {lean="none: a law of nature"}
There is a function of state $S$ with $\mathrm{d}S = \mathrm{d}q_\mathrm{rev}/T$. For any change of a system that takes in the heat $\mathrm{d}q$ from a bath with the temperature $T$,
$$ \mathrm{d}S \ge \frac{\mathrm{d}q}{T}. $$ {#eq:one-clausius}
The equals sign holds for a reversible path only. In an isolated system no heat comes in, so $S$ never falls.
:::

The last sentence is the most famous one, and it is the sentence of Clausius and the sentence of Kelvin at once. Heat $q$ that goes from cold to warm and does nothing else would change the total by $q/T_\mathrm{h} - q/T_\mathrm{c}$, which is below zero. Heat from one bath that becomes work and nothing else would change it by $-q/T$, below zero again. Both are out.

::: check chk:one-steam
1. A round is not reversible. After it, how much has the entropy of the *gas* changed?
2. In @fig:one-check-two-paths a gas goes from A to B on two paths. On which path does it take in more heat? On which one does its entropy change more?
3. A gas streams into an empty flask with walls that let no heat through. Where does the reasoning "$q = 0$, so $\Delta S = 0$" go wrong?
4. One litre of water, 4180 J/K, is warmed from 20 °C to 30 °C. What is its $\Delta S$?
:::

::: figure fig:one-check-two-paths {fig=p3-04-check-two-paths width=0.85}
Two reversible paths between the same states in the plane of $T$ and $S$, for the check above.
:::
