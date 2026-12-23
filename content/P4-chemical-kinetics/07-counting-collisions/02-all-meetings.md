---
title: All meetings
---

A rate law has concentrations in it, and it counts for the whole vessel. So you need all meetings in a volume, and not those of one molecule. The step is short, and it holds the reason for a law that you have used since P2: why is the rate of a step with two partners proportional to *both* concentrations?

## Count pairs {#sec:hit-pairs}

Put four molecules of gas 1 and three of gas 2 into a box. A meeting needs one of each. How many different pairs are there? Each of the four can meet each of the three, so there are twelve. Add a fourth molecule of gas 2, and there are sixteen.

::: figure fig:hit-square {fig=p4-07-square-of-pairs width=0.85}
Four of gas 1 and three of gas 2. Each field of the table is one possible pair. If you double one gas, you double the table. If you double both, you get four times as many fields.
:::

This is all that stands behind $r = k[\ce{A}][\ce{B}]$ for a step in which A meets B. The rate goes with the number of pairs, and the number of pairs is a product.

::: law law:hit-all (All meetings in a volume) {lean="none: a count of pairs in the model of hard balls"}
A volume $V$ holds $N_1$ molecules of gas 1 and $N_2$ of gas 2, with the cross section $\sigma$ between them. In each unit of volume there are
$$ Z_{12} = \sigma\,\bar v_\mathrm{r}\,\frac{N_1}{V}\,\frac{N_2}{V} $$ {#eq:hit-all-unlike}
meetings of the two gases per second, with the mean relative speed $\bar v_\mathrm{r}$ of @eq:hit-relative-speed. In a gas of one kind there are
$$ Z_{11} = \tfrac12\,\sqrt2\,\sigma\,\bar v\left(\frac{N}{V}\right)^2. $$ {#eq:hit-all-like}
:::

Both lines come from the tube. One molecule of gas 1 meets $\sigma\bar v_\mathrm{r}N_2/V$ molecules of gas 2 in a second. Multiply by the number of molecules of gas 1 in the unit of volume. In a gas of one kind you would then count each meeting two times, one time for each partner. This is where the $\tfrac12$ comes from. It has a small use: if each meeting of two equal molecules uses up *both*, a meeting takes away two, and the $\tfrac12$ drops out again.

::: example ex:hit-one-ml (All meetings in a thimble)
How many meetings are there each second in one millilitre of nitrogen, at 25 °C and $\const[4]{p_std}$?

One molecule has $7.1 \times 10^9$ of them (@ex:hit-one-molecule), and in $\qty{1}{mL}$ there are $2.46 \times 10^{19}$ molecules. So
$$ Z_{11} = \tfrac12 \times 7.1 \times 10^{9}\ \mathrm{s}^{-1} \times 2.46 \times 10^{19}\ \mathrm{mL}^{-1} = 8.7 \times 10^{28}\ \mathrm{mL}^{-1}\,\mathrm{s}^{-1}. $$
This is the first number of @fig:hit-opening. If you counted a billion of them in each second, you would be busy for 200 times the age of the universe, and only one second of air would be done.
:::

::: figure fig:hit-dial {fig=p4-07-all-meetings-dial width=0.85}
All meetings in one millilitre of nitrogen at 25 °C against the pressure. Both axes go in powers of ten. A tenth of the pressure means a hundredth of the meetings.
:::

At a millionth of the pressure there are still $10^{17}$ meetings per second in each millilitre. "Hardly any" is a strange word in a gas.

## From an area to a rate constant {#sec:hit-constant}

Suppose now that *each* meeting of the two gases is a reaction. Then the rate is $Z_{12}$. Compare this with $r = k[\ce{A}][\ce{B}]$. A rate law counts in moles and in litres, so divide by the Avogadro constant and write $N_1/V = N_\mathrm{A}[\ce{A}]$. One of the three $N_\mathrm{A}$ stays:
$$ k_\text{all} = \sigma\,\bar v_\mathrm{r}\,N_\mathrm{A}. $$ {#eq:hit-k-all}

::: figure fig:hit-area-to-constant {fig=p4-07-from-area-to-constant width=1}
From an area to a rate constant. An area times a speed is a volume per second: the space that one molecule sweeps. Times the Avogadro constant, it is a volume per mole and second, the unit of a rate constant of order two.
:::

Read the units as a sentence. An area times a speed is a volume per second. It is the space that one molecule searches in a second. This volume has the unit of a rate constant for *one* pair, and people who study the air use it in this form, in $\mathrm{cm^3}$ per molecule and second. To change into $\mathrm{L/(mol\,s)}$, multiply by $6.022 \times 10^{23}$ and divide by 1000.

::: example ex:hit-if-all-count (If each meeting counted)
Two gases with molecules as large and as heavy as nitrogen meet at 25 °C. How large is the rate constant if each meeting is a reaction? How long would a molecule live in the pure partner at $\const[4]{p_std}$?

$$ k_\text{all} = 0.43 \times 10^{-18}\ \mathrm{m}^2 \times 1.414 \times 475\ \mathrm{m/s} \times N_\mathrm{A} = 1.7 \times 10^{8}\ \mathrm{m^3/(mol\,s)} = 1.7 \times 10^{11}\ \mathrm{L/(mol\,s)}. $$
In the other unit it is $2.9 \times 10^{-10}\ \mathrm{cm^3}$ per molecule and second. The pressure of the partner gives 0.041 mol/L, so the rate constant for one molecule is $1.7 \times 10^{11} \times 0.041 = 7.1 \times 10^{9}\ \mathrm{s}^{-1}$. This is $z$ again, as it must be. The molecule lives for 0.14 nanoseconds.
:::

Keep this number: $10^{11}$ L/(mol s), or $10^{-10}\ \mathrm{cm^3}$ per molecule and second. It is the speed limit for two gas molecules that have to touch. If a table gives you a constant far above it, one of the two units is not what you think, or the partners reach out for each other. @sec:hit-pull has such a pair.

::: figure fig:hit-life {fig=p4-07-if-every-meeting-counted width=0.85}
The life of a molecule against the amount of its partner in the air. The lower line is the limit, if each meeting counts. The upper one is measured, for nitrogen monoxide in air with ozone. The gap is a factor of eleven thousand.
:::

And how large are measured constants? Ozone and nitrogen monoxide have $1.8 \times 10^{-14}\ \mathrm{cm^3}$ per molecule and second at 25 °C [@atkinson2004, page 1574]. With their masses and a cross section of 0.35 nm², the limit is $2.0 \times 10^{-10}$. So one meeting in 11,000 counts. For nitrogen *dioxide* and ozone it is one in five million. These two are among the reactions that people call fast.

::: check chk:all-meetings
1. In a box you double the amount of gas 1 and halve the amount of gas 2. What happens to the number of meetings of the two?
2. You press a mixture of two gases into half of its volume, at one temperature. What happens to the number of meetings *per litre*, and what to the number in the whole vessel?
3. A table gives $\qty{3e14}{L/(mol.s)}$ for two small molecules in a gas. What do you think?
4. In @fig:hit-check-pairs one gas is halved. Which of the three tables of pairs belongs to the new box?
:::

::: figure fig:hit-check-pairs {fig=p4-07-check-pairs width=1}
For the check question 4. The box on the left had six molecules of gas 1 and four of gas 2. Then half of gas 2 was taken away.
:::

So the meetings are far too many. Something sorts them, and it is strict. What does it look at?
