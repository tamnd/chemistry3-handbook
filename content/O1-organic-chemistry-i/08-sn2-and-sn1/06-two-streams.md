---
title: Two Streams at the Same Time
---

You have a prediction from the first page of this chapter: four bromides in warm, watery alcohol with a base, from the least crowded one to the most crowded one. How do the rates run? By now you can think it through. Branches slow the SN2 way and speed up the SN1 way. So one way goes down along the row and the other one goes up. But a flask does not ask which of the two you had in mind. What does a bromide in the middle of the row do?

## Two pipes from one tank {#sec:sub-streams}

Take 2-bromopropane in ethanol with 20 % water at 55 °C. The base in this flask makes hydroxide ions. Some molecules of the bromide meet such an ion and react with it. Others react without it. Think of a tank with two pipes, as in @fig:sub-two-streams.

::: figure fig:sub-two-streams {fig=o1-08-two-streams width=1}
2-Bromopropane with three amounts of base. The width of each pipe is its part of the rate, computed from the constants of 1940 [@bateman1940]. Only the pipe with the base becomes wider when there is more base.
:::

Each molecule leaves through one pipe or the other. No pipe takes anything from the other one, so the two rates add up. The left pipe needs only the bromide, and its rate is $k\,c_\mathrm{RX}$. The right pipe needs both partners, and its rate is $k_2\,c_\mathrm{Nu}\,c_\mathrm{RX}$.

::: law law:sub-rate-sum (The rates of two streams add up) {evidence=lab:sub-line-with-intercept lean="none: each molecule leaves by one of the two streams, so the two rates are added"}
When a substance RX reacts at the same time without and with the nucleophile, its rate is
$$ r = (k + k_2\,c_\mathrm{Nu})\,c_\mathrm{RX}. $$ {#eq:sub-rate-sum}
Here $k$ is the constant of the stream without the nucleophile, in 1/s, and $k_2$ is that of the stream with it, in L/(mol s).
:::

How do you find the two constants in a real flask? Read the bracket in @eq:sub-rate-sum again. It is a straight line: a fixed part, and a part that grows with the amount of base. So chemists measure the rate with several amounts of base and draw the line, as in @fig:sub-line.

::: figure fig:sub-line {fig=o1-08-line-with-an-intercept width=1}
The bracket for 2-bromopropane against the amount of base, drawn from the two printed constants [@bateman1940]. The line does not start at zero.
:::

At zero base the line stands at 0.237, and this is the stream without the base. The slope is the constant of the stream with it. A line through zero would mean one stream only. So would a level line, but then it is the other stream.

::: example ex:sub-equal-streams
**When are the streams equal?** *For 2-bromopropane, $k = 0.237 \times 10^{-5}$ 1/s and $k_2 = 4.75 \times 10^{-5}$ L/(mol s). At which amount of base do both streams carry the same? And how much goes with the base at 1 mol/L?*

*Solution.* The streams are equal when $k = k_2\,c_\mathrm{Nu}$. So $c_\mathrm{Nu} = k/k_2 = 0.237/4.75 = \qty{0.050}{mol/L}$.

At 1 mol/L the stream with the base is 4.75, and the whole is $4.75 + 0.237 = 4.99$, both in $10^{-5}$ 1/s. The share is $4.75/4.99 = 95\,\%$.

*Check.* At 1 mol/L there is 20 times as much base as at the equal point. So the streams are as 20 to 1, and $20/21$ is 95 %.
:::

So the same bromide, in the same solvent and at the same temperature, goes mostly one way or mostly the other. The amount of base decides. @fig:sub-share has this share for all four bromides.

::: figure fig:sub-share {fig=o1-08-share-slider width=1 interactive=share-slider}
The share of the stream with the base, for the four bromides in ethanol with 20 % water at 55 °C, computed from the constants of 1940 [@bateman1940]. The dots are the places of equal streams. The scale below goes in powers of ten.
:::

The curves have the same form, but they stand at different places. For bromomethane, a trace of base is enough to take over. For 2-bromo-2-methylpropane the four authors could not measure any stream with hydroxide, and so its line stays at zero.

One warning about the names. The stream *without the base* is not the same as SN1. Without base there is still water and ethanol in the flask, and they can come from behind too. For bromomethane the authors took it that nearly all of this stream is SN2 with the solvent. For 2-bromopropane it is so in part, and this is the second reading of the 83 % of 2-bromooctane in @sec:sub-sn1-hand. For 2-bromo-2-methylpropane nearly the whole stream is SN1 [@bateman1940]. A line like @fig:sub-line cannot see the difference, for the solvent is there in the same huge amount in every flask.

## Down and up again {#sec:sub-down-up}

Now the answer to your prediction. @fig:sub-down-up has both streams for all four bromides, with 1 mol/L of base.

::: figure fig:sub-down-up {fig=o1-08-down-and-up-again width=1}
Four bromides in ethanol with 20 % water and 1 mol/L of base at 55 °C, from the constants of 1940 [@bateman1940]. Each line upward is a factor of ten. The half-life at the top belongs to both streams together.
:::

The rate goes down, and then up again. The stream with the base falls by a factor of 12.5 from the first bromide to the second one and by 36 to the third one. The stream without the base stays small for three of them, and then it jumps up by a factor of more than 4000. The bromide in the middle is slow, because it is too crowded for one way and has too few branches for the other.

::: example ex:sub-down-and-up
**The half-lives.** *How long does it take until half of each bromide is used up by these two streams, with 1 mol/L of base?*

*Solution.* The base is held at 1 mol/L, so the bracket of @eq:sub-rate-sum is one fixed number. Then the reaction has a half-life of $0.693/(k + k_2 c_\mathrm{Nu})$. For bromomethane this is $0.693/0.0214 = \qty{32}{s}$. For bromoethane it is $0.693/0.00171 = \qty{405}{s}$, or 6.8 minutes. For 2-bromopropane it is $0.693/(4.99 \times 10^{-5})$, which is $\qty{13900}{s}$, or 3.9 hours. For 2-bromo-2-methylpropane it is $0.693/0.0101 = \qty{69}{s}$.

*Check.* 2-Bromopropane has the smallest bracket and the longest half-life. From the second bracket to the third one is a factor of 34, and $6.8 \times 34$ minutes are 231 minutes, or 3.9 hours.
:::

These numbers count only substitution. In the real flask a part of the last two bromides becomes an alkene at the same time, and so they are used up faster than this. Chapter 9 adds these streams.

If you had measured only bromomethane and 2-bromo-2-methylpropane, you would have found 32 s and 69 s. That looks like one reaction with a small effect of the branches. The two in the middle show that the road has changed.

## How do you find out which way? {#sec:sub-evidence}

You have a new bromide and a flask. You cannot watch a single molecule in it. But the two ways leave different traces, and you have met them all in this chapter. @fig:sub-evidence has them in one table.

::: figure fig:sub-evidence {fig=o1-08-evidence-table width=1}
Five questions to a flask, and what the two ways answer.
:::

No single line of the table is enough. A flat line against the amount of base says that the base is not in the slow step, but the solvent could still be there. A turned hand says that the partner came from behind, but in water about 70 % did so on the SN1 way too. So use at least two questions that do not depend on each other. If they agree, you can trust the answer. The London group put rates, hands and solvents side by side in this way.

::: misconception mis:sub-either-or
"Each substance has its own mechanism." A table with one box for each substance makes you think so. @fig:sub-either-or shows what is wrong with the box. 2-Bromopropane goes both ways in the same flask, and the amount of base moves the share of the stream with the base from 17 to 95 %. The other stream is not one drawer either, for with the solvent it is SN2 in part. So ask "how much of each, in this flask?" and answer it with @eq:sub-rate-sum, as in @sec:sub-streams.
:::

::: figure fig:sub-either-or {fig=o1-08-error-either-or width=1}
Left, the wrong idea: a chest with two drawers. Right: the streams of the same bromide with four amounts of base, computed from the constants of 1940.
:::

::: check chk:sub-which-way
1. @fig:sub-check-way has three made-up substances that begin with one hand. Say for each one which way it goes, and use both the line and the hand.
2. In flask C the partner is at 0.3 mol/L. Which share goes with the partner? Does the count of turned molecules fit to this share?
3. Which share of 2-bromopropane goes with the base at 0.02 mol/L?
4. Why is 2-bromopropane the slowest of the four bromides in @fig:sub-down-up?
5. You would like all molecules of a secondary bromide to turn. What do you ask of the nucleophile, of its amount and of the solvent?
:::

::: figure fig:sub-check-way {fig=o1-08-check-which-way width=1}
Three made-up substances, for the check questions. Each point is a rate divided by the amount of the substance, in a unit of its own. The hands were counted at 0.3 mol/L.
:::
