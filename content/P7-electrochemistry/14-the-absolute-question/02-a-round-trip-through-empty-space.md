---
title: A round trip through empty space
---

Light gave a metal in empty space its own number. Its second end was an electron at rest, just outside. Let us take the same end for an electrode that stands in water.

## The other end {#sec:abs-the-other-end}

::: definition def:abs-absolute-potential (Absolute electrode potential) {lean="none: a definition"}
The **absolute electrode potential** of an electrode is the work that brings an electron from the electrode to rest just outside the water in which it stands, divided by the elementary charge $e$. For the standard hydrogen electrode we write $E_\mathrm{abs}$.
:::

In electronvolts the work and in volts the potential have the same number. If an electron must pay 4.44 eV to come out, the absolute potential is 4.44 V. This is the meaning that most papers take today [@wikipediaabsoluteelectrode2026].

::: figure fig:abs-empty-space-as-the-other-end {fig=p7-14-empty-space-as-the-other-end width=1}
One definition, three views. Left: the electrode in its water, and the place where the electron waits. Middle: the way of the electron on paper, out of the wire and to a place just outside the water. Right: the two levels, and the work between them.
:::

Read the definition again, slowly. It has *two* ends. One is the electrode. The other is an electron at rest, and not anywhere, but just outside *this* water. So "absolute" does not mean "without a second end". It means that the second end is no electrode.

Nobody pulls the electron through the water in an experiment. In water it would react at once. We only need the difference between two states, and for that any way will do (@def:zer-state-function).

## Three steps and a sum {#sec:abs-three-steps}

At rest the hydrogen electrode does not care on which side its things are:
$$ \ce{1/2 H2(g)} \;\rightleftharpoons\; \ce{H+}(\text{in the water}) + \ce{e-}(\text{in the platinum}). $$ {#eq:abs-at-rest}
The Gibbs energy of the two sides is equal. So the price from the platinum to the outside is the price from $\ce{1/2 H2}$ to a proton in the water and an electron outside. And for this we know a long way round.

::: figure fig:abs-round-trip {fig=p7-14-round-trip width=1}
The round trip for one mole. Split the gas, tear off the electron and let it wait outside, put the proton into the water. What is left over is the work from the platinum to the outside. The third step uses the value with the skin of the water inside it [@jinnouchi2025].
:::

::: derivation der:abs-cycle (The absolute potential from three energies) {lean="none: a sum over a closed way"}
*Start* with half a mole of hydrogen gas at 1 bar and 25 °C.

*Split it.* One mole of atoms has $\Delta_\mathrm{f}G(\ce{H(g)}) = \qty{203.3}{kJ/mol}$ [@wagman1968].

*Tear off the electron.* This costs the ionization energy, 13.5984 eV [@sansonetti2005] or 1312.0 kJ/mol. A small thing comes on top. The electron in the atom can hold its spin in two ways, and the naked proton that is left has no electron. So a mole of atoms loses the entropy $R\ln 2$, and this costs $RT\ln 2 = \qty{1.7}{kJ/mol}$. The sum is $\Delta_\mathrm{ion}G = \qty{1313.8}{kJ/mol}$.

*Let the electron wait.* By our rule it rests just outside the water. A single electron at rest has no energy and no entropy.

*Put the proton into the water.* It goes from just outside through the skin into water with 1 mol/L of acid. Call the change $\alpha$. It is large and negative.

*Close the way.* At rest the electrode has no preference @eq:abs-at-rest, so the electron in the platinum has to pay the whole sum to come out:
$$ E_\mathrm{abs} = \frac{\Delta_\mathrm{f}G(\ce{H(g)}) + \Delta_\mathrm{ion}G + \alpha}{F}. $$ {#eq:abs-cycle}

*Test the units.* J/mol over C/mol is J/C, and this is a volt.
:::

::: figure fig:abs-walk-the-trip {fig=p7-14-walk-the-trip width=1}
The sum after each step, for two values of the last step. It climbs to 1517 kJ/mol, higher than any energy of a chemical bond, and comes back to a rest of about 420. Two results that differ by 0.17 V look almost alike on this scale.
:::

::: example ex:abs-round-trip (Two values for the last step)
*With* $\alpha = \qty{-11.28}{eV}$, or $-1088.4$ kJ/mol [@jinnouchi2025]:
$$ \qty{203.3}{} + \qty{1313.8}{} - \qty{1088.4}{} = \qty{428.7}{kJ/mol}, \qquad \frac{\qty{428700}{}}{\qty{96485}{}} = \qty{4.44}{V}. $$

*With* −1104.5 kJ/mol [@stroh2026]:
$$ \qty{203.3}{} + \qty{1313.8}{} - \qty{1104.5}{} = \qty{412.5}{kJ/mol}, \qquad \frac{\qty{412500}{}}{\qty{96485}{}} = \qty{4.28}{V}. $$

*Look at the size.* The first two terms are the same in both lines, and they are well known. The whole quarrel about 0.17 V sits in the last one, and there it is 1.5 percent.
:::

## One ion into the water {#sec:abs-one-ion-alone}

::: figure fig:abs-hydration-is-the-largest {fig=p7-14-hydration-is-the-largest width=1}
The terms of the sum as bars, and what is left. The two large ones nearly cancel. The tiny mark at the third bar is its uncertainty of 8 kJ/mol [@stroh2026], and it is as large as one fiftieth of the rest.
:::

More than a thousand kilojoules for one mole of protons that fall into water! Even the triple bond of a mole of nitrogen costs less to split. A proton is a charge with almost no size, so the water molecules come close, and they hold it with bonds and not only from afar.

::: figure fig:abs-one-ion-into-water {fig=p7-14-one-ion-into-water width=1}
A proton gets its water. Outside nothing is near it. Inside it holds on to one molecule, and this one holds three more. The numbers are for one mole. A sketch of one moment; the real groups change all the time.
:::

How do you measure this number? You cannot take a flask of protons and pour it into water. A nanomole of protons, without partners, on a ball with a radius of 1 cm would have 87 million volts. Ions come in pairs with opposite charge, always. So you can measure what $\ce{H+}$ *and* $\ce{Cl-}$ gain together. For this pair it is 1409 kJ/mol, and nobody argues about it (@exr:abs-split-a-salt). The split between the two is another matter.

::: figure fig:abs-single-ion-is-an-assumption {fig=p7-14-single-ion-is-an-assumption width=1}
What is measured, and where an assumption comes in. The sum for a salt is safe. To split it into clean shares, somebody must decide on a rule that no experiment on the salt itself can test. A measurement through a real surface needs no rule, but then the skin of the water sits in both shares.
:::

People have found three doors to the last step.

1. *Through mercury.* You need the work function of mercury, the outer difference between mercury and a solution, and the potential of this mercury against hydrogen. Each of the three is a difference that an instrument reaches. Their sum is $E_\mathrm{abs}$ [@wikipediaabsoluteelectrode2026]. This door gives $4.44 \pm 0.02$ V. The value of $\alpha$ in our first line then follows from @eq:abs-cycle. So our first line is no second proof of 4.44 V. It is the same measurement, read from the other side.
2. *Through small groups.* You look at ions in a gas that hold only a few water molecules, positive ones and negative ones, and carry the difference on to much water by an assumption. This gives −1104.5 kJ/mol, with an uncertainty of about 8 kJ/mol [@stroh2026].
3. *Through a computer.* You let a program put a proton into a box of water, slowly, and add up the work. In 2025 one group got $4.42 \pm 0.09$ V [@jinnouchi2025a].

The third door has a story. In the first print stood 4.52 V. Some months later the authors printed a correction. In one small term for the shaking of the proton the logarithm to the base ten had come in where $\ln$ belongs. That was worth 0.1 eV [@jinnouchi2025a]. You have made this slip, and so have we. What counts is the second half of the story: somebody looked again, and the correction is there for everybody to read.

::: example ex:abs-kilojoules (How good must an energy be?)
The value 4.44 V comes with ±0.02 V. How many kilojoules are that? $0.02\times96.485 = \qty{1.9}{kJ/mol}$.

And the other way: ±8 kJ/mol are $8/96.485 = \qty{0.08}{V}$. So the value 4.28 V is $4.28 \pm 0.08$ V. The two numbers are two of these steps apart. That is more than bad luck would usually do.
:::

::: figure fig:abs-check-sign-of-a-step {fig=p7-14-check-sign-of-a-step width=0.9}
For question 2. Five steps and an empty column for the sign.
:::

::: check chk:a-round-trip-through-empty-space
1. Which two ends does the absolute potential of a copper electrode have?
2. Fill in the signs of @fig:abs-check-sign-of-a-step. Does the system pay (+) or gain (−)?
3. In @eq:abs-cycle no word is said about platinum. Why not?
4. Someone forgets the 1.7 kJ/mol for the two ways of the spin. By how much is $E_\mathrm{abs}$ wrong? Would you notice it?
:::
