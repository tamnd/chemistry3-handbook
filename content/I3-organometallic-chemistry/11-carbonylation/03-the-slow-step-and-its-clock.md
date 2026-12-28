---
title: The Slow Step and Its Clock
---

You have a wheel. Now ask it the question of this chapter: who waits for whom?

## Four orders {#sec:cbn-four-orders}

::: law law:cbn-rate (The speed of the rhodium wheel) {evidence=lab:cbn-who-is-slow lean="none: a law found by measurement"}
Over a wide range the speed of the reaction with rhodium is

$$\text{rate} = k\,[\mathrm{Rh}]\,[\ce{CH3I}].$$ {#eq:cbn-rate}

Here $[\mathrm{Rh}]$ is all the rhodium in the liquid. Methanol, acetic acid and carbon monoxide do not stand in the law.

*Where it stops.* There must be enough carbon monoxide to keep the wheel going, and enough methanol to make iodomethane again.
:::

The law was found in the 1970s by Denis Forster and by others [@griffinthesis1997]. Look at who is in it. The rhodium comes back after each turn, and iodomethane comes back after each turn. *Only what is not used up stands in the law.* What is used up does not.

::: figure fig:cbn-orders {fig=i3-11-four-orders width=1}
The four orders, and what each of them says.
:::

Now use the sentence of Chapter 10. An order of one means that one of it has to come to the waiting species, before the highest pass is behind you. So something waits, and iodomethane comes to it. Which station can that be? Only the square. After the other three no iodomethane is needed.

So the square waits. This is what the word *slow step* means here: the metal goes through the other steps so quickly that nearly all of it is standing at this one door.

::: figure fig:cbn-queue {fig=i3-11-queue-at-one-door width=1}
A hundred rhodium atoms and four doors. The first door opens rarely, and the other three stand open. The numbers are chosen for the picture.
:::

::: definition def:cbn-resting-state (Resting state) {lean="none: a definition"}
The *resting state* of a catalyst is the species that holds most of the metal while the reaction runs.
:::

A resting state can be a station of the wheel, as here. It can also stand beside the wheel, as the red complex does (@def:hyg-off-cycle-species). The word says where the metal is. It does not say whether it does any work there.

## Order zero does not mean "not needed" {#sec:cbn-order-zero}

::: proposition prop:cbn-zero-order (Two reasons for an order of zero) {lean="none: a reading of @eq:cbn-rate, with its reason in the text"}
A partner has the order zero when the resting state has it already, or when it comes only after the highest pass. In both cases the wheel needs it.
:::

Carbon monoxide has both reasons at once. The square holds two of them already. And the third one comes in step 3, long after the pass.

Now take out your three predictions.

1. *Can carbon monoxide be a partner in the slow step?* No. If it were, twice as much of it would mean twice the speed.
2. *Can the resting state be one that waits for a carbon monoxide?* No again. More of it would help such a species.
3. *What happens when all of it is taken away?* The wheel turns on for a moment, and then it stops. Each rhodium atom comes as far as the acetyl complex with its empty place, and there it stays. Nobody comes.

The third one is not a thought only. In a paper of 2022 somebody took the square ion, bound to tiny beads of plastic, and gave it iodomethane and no carbon monoxide. The two bands of the square went away. One band of a carbon monoxide on the metal was left, and a broad one near 1700 cm⁻¹ from the acetyl group. It stayed like this. Then carbon monoxide came in, and the square was back [@ivko2022]. Under nitrogen nothing changed.

So here is a flask in which the "partner of order zero" makes all the difference between a wheel and a dead end.

::: figure fig:cbn-slide {fig=i3-11-turn-up-the-iodomethane width=1 interactive=turn-up-the-iodomethane}
Four sliders and one speed. Each amount is a multiple of what it was at the start. Computed from @eq:cbn-rate, with a small addition: when carbon monoxide gets scarce, the speed goes to zero.
:::

## Two stories, one law {#sec:cbn-two-stories}

Be careful now. We said: iodomethane has the order one, so the addition is the slow step. Is that the only possible story?

::: derivation der:cbn-two-stories (Fast out, or fast back) {lean="none: the steady state of one species, with the lines given in full"}
Call the square A, and the methyl complex B. A takes iodomethane and becomes B with the constant $k_1$. B can lose iodomethane again with $k_{-1}$, or its methyl can move over with $k_2$. B is rare, so what is made must leave (@def:nev-steady-state):

$$k_1[\mathrm{A}][\ce{CH3I}] = (k_{-1} + k_2)[\mathrm{B}].$$

The speed is $k_2[\mathrm{B}]$, so

$$\text{rate} = k_1\,\frac{k_2}{k_{-1}+k_2}\,[\mathrm{A}][\ce{CH3I}].$$ {#eq:cbn-two-stories}

*Story one:* $k_2$ is much larger than $k_{-1}$. The fraction is 1, and the speed is that of the addition.

*Story two:* $k_{-1}$ is much larger than $k_2$. Then the addition is a fast step to and fro, and the move of methyl is the pass that counts. The fraction is the small number $k_2/k_{-1}$.

Both stories have order one in rhodium, order one in iodomethane and order zero in carbon monoxide.
:::

So four orders cannot tell the two apart. The orders say *what has come together* at the highest pass: one rhodium, one iodomethane, and no third carbon monoxide. Whether they have come together a moment ago or some time ago, the orders do not say.

This is why Anthony Haynes and others went to look for B itself. In *pure* iodomethane, where the addition is as fast as it can be, they found its weak bands. About one in a hundred rhodium atoms was in this form. From the way in which its amount followed the other bands they could separate the two ways out, and they found that the move of methyl is fast and the way back hardly counts [@griffinthesis1997]. That is story one.

::: example ex:cbn-one-in-a-hundred (What one in a hundred tells)
*The question.* In pure iodomethane one rhodium in a hundred is B, and nearly all the others are A. How much faster does B leave than A?

*Work it out.* What goes in goes out: $k_\text{in}[\mathrm{A}] = k_\text{out}[\mathrm{B}]$. So $k_\text{out}/k_\text{in} = [\mathrm{A}]/[\mathrm{B}] \approx 100$. One litre of iodomethane weighs 2.28 kg, and this is 16 mol [@pubchemiodomethane2026]. With 1 mol/L the way in is 16 times slower, and the factor is 1,600.

*In energy.* A factor of 100 is $2 \times 5.7 = 11.4$ kJ/mol at 25 °C.

*Look back.* You see now why nobody finds B in the plant. It is there, and with an ordinary amount of iodomethane there is less than one in a thousand. An instrument that looks at the plant sees the square and nothing else. This time the thing that one sees *is* a station of the wheel.
:::

## A clock for one atom {#sec:cbn-clock}

::: example ex:cbn-constant-from-a-barrier (How long does one rhodium wait?)
*The question.* The barrier of the addition is $\Delta H^\ddagger = 50$ kJ/mol and $\Delta S^\ddagger = -165$ J/(K mol). There is 1 mol/L of iodomethane at 185 °C. How long does one rhodium atom stand in the square, on the average?

*The constant.* You have it from Chapter 7: $k = 0.046$ L/(mol s) (@ex:oxa-how-long-one-rhodium-waits).

*The time.* With 1 mol/L the chance is 0.046 in each second. The mean waiting time is one divided by it, $1/0.046 = 22$ s. The half-life is $22 \times \ln 2 = 15$ s. Both numbers describe the same clock. In the first one the few atoms that wait long pull the mean up.

*Turns in a day.* A day has 86,400 s, so one atom makes $86\,400/22 = 4.0 \times 10^3$ turns.

*Look back.* If the other three steps took as long, a turn would need 88 s. They take almost nothing. The whole time of a turn is the time at one door.
:::

But is this the clock of the plant? A chemist can check it. Measure the barrier of the *one* step in a small flask. Measure the barrier of the *whole* reaction in the big vessel. If the step is the slow one, the two must agree.

::: example ex:cbn-step-and-whole (One step against the whole)
Here are five pairs, collected from papers of several groups [@griffinthesis1997]. The last two columns are computed at 185 °C, with @law:pas-eyring.

| What was measured | $\Delta H^\ddagger$ in kJ/mol | $\Delta S^\ddagger$ in J/(K mol) | $\Delta G^\ddagger$ in kJ/mol | $k$ in L/(mol s) |
| --- | ---: | ---: | ---: | ---: |
| the whole reaction, first group | 63.6 | −116 | 116.7 | 0.47 |
| the whole reaction, second group | 56.8 | −135 | 118.7 | 0.28 |
| the addition, in methanol | 60 | −120 | 115.0 | 0.74 |
| the addition, in dichloromethane | 53 | −150 | 121.7 | 0.13 |
| the addition, in pure iodomethane | 50 | −165 | 125.6 | 0.046 |

*What you see.* The heights of the whole reaction lie between those of the step. In methanol, the liquid that is most like the one in the plant, the step and the whole differ by 2 to 4 kJ/mol.

*What you must not say.* The five values of $k$ spread over a factor of 16. So "22 s" belongs to pure iodomethane. With the numbers for the whole reaction it is 2 to 4 s. The order of size is right, and the digits are not.

*Look back.* If the slow step were another one, with a wall of its own, there would be no reason for this agreement. It is one more point for the wheel. Liquids with more charge in them make the step faster, as they do for each reaction in which a charge comes free.
:::

::: figure fig:cbn-clock {fig=i3-11-speed-from-a-barrier width=1}
The mean time that one rhodium waits with 1 mol/L of iodomethane, for the step in three liquids and for the whole reaction. Computed from the barriers of @ex:cbn-step-and-whole. All of these lines were measured at much lower temperatures than the right end of the graph, except the two of the whole reaction.
:::

## The shape of the hill {#sec:cbn-hill}

::: figure fig:cbn-hill {fig=i3-11-hill-of-the-wheel width=1}
The way of one turn at 185 °C with 1 mol/L of iodomethane. Only the first pass has a known height. The others are drawn as grey bands: we know that they lie lower, and we do not know how much.
:::

Why is the first pass the highest? At this door the metal must give a pair of electrons to carbon while iodide leaves. That costs heat, 50 kJ/mol. And two free particles must become one, in one line, with the liquid lined up round the new charge. That costs disorder.

::: figure fig:cbn-disorder {fig=i3-11-lost-disorder width=1}
The two parts of the barrier at 185 °C for the five rows of @ex:cbn-step-and-whole. In pure iodomethane more than half is lost disorder.
:::

In pure iodomethane 60 % of the barrier at 185 °C is lost disorder (@ex:oxa-share-of-the-entropy). In methanol it is 48 %. The other steps have no such price. In step 2 nothing comes from outside, and the methyl group has its partner beside it. In step 4 one particle becomes two, and disorder pays for a part of the way.

And if you want a faster plant? You have three things to turn. More rhodium: it is one of the dearest metals, and some of it gets lost. More iodomethane: it is a poison, and it has to be separated from the acid. Or a metal that gives its pair away more easily. For the third way Chapter 7 has an example. A rhodium with a neighbour that pushes electrons was nine times as fast by its constant, and in the reactor it was six to nine times as fast (@ex:oxa-richer-metal). *The step got faster, and the whole got faster by the same factor.* That is a strong witness for the slow step.

::: check chk:cbn-zero-order
@fig:cbn-check-zero has four sentences about an imagined wheel. Three of them can be true at the same time, and one cannot.

1. Which one?
2. The order in B is zero. Give the two possible reasons again, for this wheel.
3. Which single experiment would you do to find out if B is needed at all?

::: figure fig:cbn-check-zero {fig=i3-11-check-zero-order width=1}
Four sentences about one wheel.
:::
:::
