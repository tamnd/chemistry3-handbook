---
title: The steady state solves it
---

Five steps, and two particles that nobody has seen: hydrogen atoms and bromine atoms. You cannot put $[\mathrm{H}]$ into a law, because nobody can weigh it. The law of 1907 has only things in it that you can put on a scale. So the two hidden ones must go.

The tool is the steady state. Each hidden particle is made and used up so fast that its concentration settles, like water in a bath with an open tap and an open drain. In @fig:whl-pipes each of the two atoms has its own bath.

::: figure fig:whl-pipes {fig=p4-10-two-hidden-two-equations width=1}
The balance of the two hidden atoms. On the left what makes them, on the right what uses them up. The turn takes a bromine atom out of the lower bath and puts it back, so it does not change the level there. Only the start and the end do.
:::

## Seven lines {#sec:whl-seven-lines}

::: derivation der:whl-1907 (The law of 1907 from five steps) {lean="none: a steady state is an approximation, and the algebra stands in seven lines"}
Let $r$ be the rate of $\ce{H2 + Br2 -> 2HBr}$. Bromine molecules go away in step 3. (The start and the end give and take the same number, so they drop out.) So
$$ r = k_3[\mathrm{H}][\mathrm{Br_2}]. $$ {#eq:whl-r3}

*Line 1. The balance of the hydrogen atoms.* One step makes them, two use them up:
$$ k_2[\mathrm{Br}][\mathrm{H_2}] = k_3[\mathrm{H}][\mathrm{Br_2}] + k_{-2}[\mathrm{H}][\mathrm{HBr}]. $$

*Line 2. Solve it for* $[\mathrm{H}]$:
$$ [\mathrm{H}] = \frac{k_2[\mathrm{Br}][\mathrm{H_2}]}{k_3[\mathrm{Br_2}] + k_{-2}[\mathrm{HBr}]}. $$

*Line 3. The balance of the bromine atoms.* Steps 2, 3 and −2 use up and make bromine atoms. By line 1 these three cancel. The start makes two atoms, and the end uses two:
$$ 2k_1[\mathrm{Br_2}][\mathrm{M}] = 2k_{-1}[\mathrm{Br}]^2[\mathrm{M}]. $$

*Line 4. Solve it for* $[\mathrm{Br}]$. The third partner M cancels, because it helps both ways:
$$ [\mathrm{Br}] = \left(\frac{k_1}{k_{-1}}\right)^{1/2}[\mathrm{Br_2}]^{1/2}. $$

*Line 5. Put line 2 into* @eq:whl-r3:
$$ r = \frac{k_3[\mathrm{Br_2}]\;k_2[\mathrm{Br}][\mathrm{H_2}]}{k_3[\mathrm{Br_2}] + k_{-2}[\mathrm{HBr}]}. $$

*Line 6. Divide above and under the line by* $k_3[\mathrm{Br_2}]$:
$$ r = \frac{k_2[\mathrm{Br}][\mathrm{H_2}]}{1 + \dfrac{k_{-2}[\mathrm{HBr}]}{k_3[\mathrm{Br_2}]}}. $$

*Line 7. Put line 4 in:*
$$ r = \frac{k_2\,(k_1/k_{-1})^{1/2}\,[\mathrm{H_2}][\mathrm{Br_2}]^{1/2}}{1 + \dfrac{k_{-2}}{k_3}\,\dfrac{[\mathrm{HBr}]}{[\mathrm{Br_2}]}}. $$ {#eq:whl-derived}
:::

Lay @eq:whl-derived beside the law of 1907 (@eq:whl-1907). Every part has its place: the hydrogen to the power one, the root of the bromine, the sum under the line, and the bromide over the bromine. *All of it comes out of five steps.* @fig:whl-lines has the way on one page. Cover the right side and try to do it again.

::: figure fig:whl-lines {fig=p4-10-seven-lines-to-the-law width=1}
The derivation as a map. Two balances give the two hidden atoms, and each goes into the rate at its place.
:::

Now you can see what the constants are:
$$ k = k_2\left(\frac{k_1}{k_{-1}}\right)^{1/2} = k_2K^{1/2} \qquad\text{and}\qquad 10 = \frac{k_3}{k_{-2}}. $$ {#eq:whl-constants}

Here $K$ is the equilibrium constant of $\ce{Br2 <=> 2Br}$. And this is a small surprise. The bromine atoms stand at their *equilibrium*, although a reaction runs through them all the time. The turn takes them and gives them back, and it does not disturb the balance.

## What the ten says {#sec:whl-ten}

Ten is not a fudge factor any more. It compares two meetings of one hydrogen atom. If there is as much bromine as hydrogen bromide in its way, it reacts with the bromine ten times as often. Christiansen says it in nearly these words [@christiansen1919]. @fig:whl-ten shows how the choice shifts.

::: figure fig:whl-ten {fig=p4-10-ten-means-what width=0.8}
Which part of the hydrogen atoms goes on with bromine, against the bromide for each bromine. At ten to one it is a half. At the end of the first series, with 16 to one, it is 38 percent.
:::

The part of the hydrogen atoms that goes on is
$$ \frac{k_3[\mathrm{Br_2}]}{k_3[\mathrm{Br_2}] + k_{-2}[\mathrm{HBr}]} = \frac{1}{1 + [\mathrm{HBr}]/(10[\mathrm{Br_2}])}. $$
This is the whole brake. Look back at @eq:whl-1907: the lower line of the law is nothing else than the choice of one atom. In @fig:whl-law-and-points you see what it costs.

::: figure fig:whl-law-and-points {fig=p4-10-law-and-points width=1}
The rate in the first series, against the time. Points: the slope between two readings. Full line: the law. Dashed: the same without the brake, for the same amounts of hydrogen and bromine. The distance between the two lines is the work of the backward steps. Points computed from [@bodenstein1907], Table 4.
:::

The paper used the same ten at four temperatures from 225 to 301 °C, and it fits everywhere. So steps 3 and −2 grow with the temperature by nearly the same factor. Both are easy for a hydrogen atom.

## What the 175 says {#sec:whl-175}

The paper has four temperatures, and four constants. Their line gives an activation energy of 175 kJ/mol. Chapter 5 met such numbers as slopes. Here you can take one apart.

::: example ex:whl-the-constant-175 (The 175 has two parts)
The constants of the paper are 0.0856, 0.0159, 0.00260 and 0.000324 at 301.3, 277.5, 251.4 and 225.7 °C. The slope of $\ln k$ against $1/T$ gives $E_\mathrm{a}$ = 174.7 ± 2.3 kJ/mol.

By @eq:whl-constants $k = k_2K^{1/2}$. A product in $k$ is a sum in $\ln k$, so
$$ E_\mathrm{a} = E_2 + \tfrac{1}{2}E_\mathrm{bond}. $$

*The bond.* To open one mole of $\ce{Br2}$ takes $2 \times 111.87 - 30.91 = 192.8$ kJ. Half of it is 96.4.

*The rest.* $E_2 = 174.7 - 96.4 = 78.3$ kJ/mol, or 78. This is the barrier of the first half of the turn.

*Is it possible?* This step climbs by 69.8 kJ/mol, and a barrier cannot be lower than the climb. The 78 passes the test, with 8 or 9 left for the way back. So a hydrogen atom that meets a hydrogen bromide needs to climb only 8 or 9. No wonder that the brake works.
:::

(The heats are for 25 °C, and the gas was at 225 to 301 °C. That changes them by about one kilojoule.)

One number was measured with a thermometer and a clock. The other two come from heats that have nothing to do with a rate. And they fit. A mechanism that can do this has earned some trust.

## How few they are {#sec:whl-how-few}

With $K$ you can now do what nobody in 1907 could do: count the hidden atoms. The tables of heats and entropies give $K$ = $\qty{1.8e-14}{mol/L}$ at 301 °C. (F1 and P2 show how to come from a table to a constant.) In the first series the bromine at the start is 0.0131 mol/L. So
$$ [\mathrm{Br}] = \sqrt{\qty{1.8e-14}{} \times \qty{0.0131}{}} = \qty{1.5e-8}{mol/L}, $$
about one atom for 860,000 molecules of bromine. And $k_2 = k/K^{1/2}$ is about $\qty{1.0e4}{L/(mol.s)}$. With the hydrogen of the run, 0.0251 mol/L, a bromine atom waits $1/(k_2[\mathrm{H_2}])$ = 4 milliseconds until a meeting succeeds. For its small world this is a long time, with some tens of millions of meetings.

The hydrogen atom that it leaves behind lives about a nanosecond. The same time ratio is the ratio of their numbers, and that is @fig:whl-which-end. All this was hidden in 1907, and @fig:whl-thirteen shows how long it took.

::: figure fig:whl-thirteen {fig=p4-10-thirteen-years width=1}
From a table to a wheel. The law of 1907 waited twelve years for its reason. Sources: [@bodenstein1907], [@christiansen1919], [@hinshelwood1929], [@nobelchemistry1956].
:::

## Is it proved? {#sec:whl-proved}

No. The five steps are *consistent with* the law. Other steps may give the same law, and kinetics cannot see the difference. In fact there was a doubt for the start: the numbers of 1907 say only that bromine atoms stand at equilibrium. They do not say how they came there.

What can you do then? You ask a question to which the mechanism has an answer, and the old numbers do not. The wheel says: if the atoms come from somewhere else, for example from light, the upper half of the law must change, and *the ten must stay*. The next section does this test.

::: check chk:the-steady-state-solves-it
1. Which step makes the root in the law, and which step makes the sum under the line?
2. Someone finds that a dose of argon does not change the rate. Does this speak against the M in the start and in the end?
3. Why may you say that a barrier of 60 kJ/mol for step 2 would be impossible?
4. In @fig:whl-check-derive a chain has the same start and end, but its product is no brake. Which of the seven lines change, and what is the law?
:::

::: figure fig:whl-check-derive {fig=p4-10-check-derive-the-other width=1}
For check question 4. An invented chain. A second carrier R takes up only $\ce{X2}$, and it never goes back.
:::
