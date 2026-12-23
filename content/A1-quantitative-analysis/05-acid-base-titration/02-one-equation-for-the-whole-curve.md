---
title: One Equation for the Whole Curve
---

P2 used a different rule for each part of the curve. There was one for the weak acid at the start and one for the buffer. There was one for the weak base at the end, and one for what comes after. These are four rules, and each has borders where it goes wrong. An instrument does not change its mind at a border. Is there one equation for all of it?

## Ask the question the other way round {#sec:abt-turn-round}

Everybody asks: "I have added 20 mL. What is the pH?" This question is hard. For an acid with one proton you have to solve an equation of the third degree in $h$, and for citric acid it is the fifth. You can halve an interval until you have it (@sec:spc-halving), but you have to do it again for each point.

Now ask: "The pH is 5. How much was added?" Suddenly everything in the flask is known. At pH 5 the concentration $h$ of $\ce{H3O+}$ is $10^{-5}$ mol/L. The concentration of $\ce{OH-}$ is $10^{-9}$ mol/L. And the mean charge $\bar{z}$ of the acid is known, because it depends on the pH and on nothing else. Only the volume is left, and it comes out with one division (@fig:abt-turn-question).

::: figure fig:abt-turn-question {fig=a1-05-turn-the-question width=1}
Two directions through the same equation. From the volume to the pH the way goes uphill, by halving. From the pH to the volume it is one division.
:::

You draw the same curve in both cases. Nobody who looks at a finished curve can tell from which side you came.

## The account with sodium in it {#sec:abt-account}

::: derivation der:abt-volume (The volume for a given pH) {lean="none: elementary algebra from the balance of charge"}
A flask has $V_0$ of an acid with the total concentration $c_0$. A volume $V$ of sodium hydroxide with the concentration $c_\mathrm{b}$ is added. Everything is now in the volume $V_0 + V$. (We take the volumes as adding up. For thin solutions this is good enough.)

Which ions are there? Sodium and $\ce{H3O+}$ on the plus side. On the minus side the ions of the acid, which carry $\bar{z}$ charges for each molecule, and $\ce{OH-}$. The two sides are equal:

$$ h + \frac{c_\mathrm{b}V}{V_0+V} = \frac{\bar{z}\,c_0V_0}{V_0+V} + \frac{K_\mathrm{w}}{h} . $$ {#eq:abt-account}

Write $\Delta = h - K_\mathrm{w}/h$ for the surplus of $\ce{H3O+}$ over $\ce{OH-}$, bring it to one side and multiply by $V_0+V$:

$$ \Delta\,(V_0+V) + c_\mathrm{b}V = \bar{z}\,c_0V_0 . $$

Now collect what has $V$ in it, and divide.
:::

::: law law:abt-volume-from-ph (The volume as a function of the pH) {evidence=lab:abt-the-curve-of-1955 lean="none: the law stands on the balance of charge, and its test is the data lab"}
An acid with the concentration $c_0$ and the volume $V_0$ is titrated with a strong base of the concentration $c_\mathrm{b}$. At a given pH, the volume of base is

$$ V = V_0\,\frac{\bar{z}\,c_0 - \Delta}{c_\mathrm{b} + \Delta}, \qquad \Delta = h - \frac{K_\mathrm{w}}{h} . $$ {#eq:abt-volume}
:::

@fig:abt-account shows the same balance as two pairs of columns.

::: figure fig:abt-account {fig=a1-05-account-with-sodium width=1}
The account of the charges at pH 5 and at pH 10, in mmol/L. The titrant enters the book as sodium. At pH 5 the two free ions of the water are too small to be drawn.
:::

Look at what the equation says before you put numbers in. In the middle of the curve, $\Delta$ is tiny. Then $V = V_0\bar{z}c_0/c_\mathrm{b}$, and the volume of base is a direct measure of the mean charge. *A titration curve is the stairs of $\bar{z}$, drawn sideways* (compare @fig:abt-sideways). At the end $\bar{z}$ is 1, and the volume is $V_\mathrm{e} = V_0c_0/c_\mathrm{b}$, the plain sum that you know from P2. Only at the two ends of the curve, where the water itself is strongly acidic or strongly basic, does $\Delta$ have something to say.

::: figure fig:abt-sideways {fig=a1-05-volume-against-ph width=1}
The equation as it is: for each pH one volume. Turn the page by a quarter and look at it in a mirror, and you have the usual curve.
:::

The constant $K_\mathrm{a}$ hides in $\bar{z}$. For one proton $\bar{z} = K_\mathrm{a}/(h + K_\mathrm{a})$. For three protons it has three constants in it, and @eq:abt-volume stays as it is. For a strong acid $\bar{z} = 1$ always. For two acids in one flask, write $\bar{z}_1c_1 + \bar{z}_2c_2$ instead of $\bar{z}c_0$. One equation, and you change only the crowd.

## A curve in ten lines {#sec:abt-ten-lines}

::: example ex:abt-one-row (One row of the table)
At pH 5, how much base is in the flask with 25.00 mL of ethanoic acid (0.100 mol/L, base 0.100 mol/L)?

1. $h = 10^{-5}$ mol/L, and $K_\mathrm{w}/h = 10^{-9}$ mol/L. So $\Delta = 1.0 \times 10^{-5}$ mol/L.
2. $K_\mathrm{a} = 10^{-4.757} = 1.750 \times 10^{-5}$ mol/L. So $\bar{z} = 1.750/(1.000 + 1.750) = 0.6364$.
3. $$ V = \qty{25.00}{mL} \cdot \frac{\qty{0.06364}{} - \qty{0.00001}{}}{\qty{0.10000}{} + \qty{0.00001}{}} = \qty{15.91}{mL}. $$

The machine, with more digits, says 15.904 mL. And @fig:abt-ten-lines shows the same three steps as a path from the left to the right.
:::

::: figure fig:abt-ten-lines {fig=a1-05-curve-in-ten-lines width=1}
One row and its point. The pH gives the crowd, the crowd gives the volume. Ten such rows give the curve.
:::

Do this ten times and you have a curve that no short rule can improve.

| pH | $\bar{z}$ | $\Delta$, in mol/L | $V$, in mL |
| --- | --- | --- | --- |
| 3 | 0.0172 | 0.0010 | 0.18 |
| 4 | 0.1489 | 0.0001 | 3.69 |
| 4.757 | 0.5000 | 0.00002 | 12.49 |
| 5 | 0.6364 | 0.00001 | 15.90 |
| 6 | 0.9459 | 0.000001 | 23.65 |
| 7 | 0.9943 | 0 | 24.86 |
| 8 | 0.9994 | −0.000001 | 24.99 |
| 9 | 0.9999 | −0.00001 | 25.00 |
| 10 | 1.0000 | −0.0001 | 25.05 |
| 11 | 1.0000 | −0.0010 | 25.51 |
| 12 | 1.0000 | −0.0100 | 30.56 |

What does pH 13 give? The numerator is $0.100 + 0.100 = 0.200$, and the denominator is $0.100 - 0.100 = 0$. There is no such volume. The flask cannot become as basic as the solution that runs into it, however long somebody lets it run. The equation knows this, although nobody told it.

And pH 2? You get a negative volume, −2.2 mL. This is not nonsense either. At pH 2 the flask is more acidic than ethanoic acid with 0.100 mol/L can make it. So base would have to be taken *out*. A negative volume in your table means that this pH does not belong to the curve.

## Where the short rules leave the curve {#sec:abt-short-rules}

Were the rules of P2 wrong, then? No. @fig:abt-short-rules has them all on the exact curve. The rule of the buffer, $\mathrm{pH} = \mathrm{p}K_\mathrm{a} + \log_{10}\frac{V}{V_\mathrm{e}-V}$, is so good that you cannot see a difference from 2 mL to 24.9 mL. It breaks at both ends, where one partner is nearly gone and the few ions of the water begin to count.

::: figure fig:abt-short-rules {fig=a1-05-short-rules-on-exact-curve width=1}
The four short rules, each with the part of the curve where it is off by less than 0.02. Computed for the flask of @ex:abt-ethanoic.
:::

So use a short rule when you know in which part of the curve you are. Use the equation when you do not know, when the acid has several protons with constants close together, or when the solution is thin. And use it to check a rule that somebody gives you.

A base that is titrated with an acid needs no new idea. Let $\bar{n}$ be the number of protons that a molecule of the base has taken, on average. The same account, with chloride in place of sodium, gives

$$ V = V_0\,\frac{\bar{n}\,c_0 + \Delta}{c_\mathrm{a} - \Delta} . $$ {#eq:abt-base}

The curve stands on its head: it begins high and falls. @fig:abt-mirror in the next section has one.

::: check chk:abt-one-row
@fig:abt-check-row has an empty place in the curve of methanoic acid, $\mathrm{p}K_\mathrm{a} = 3.745$ [@harveyacpka2026]: 25.00 mL with 0.100 mol/L, and base with 0.100 mol/L.

1. Compute the volume for pH 4. Where does the point belong?
2. Which of the five marked places is right?
3. Without a calculator: at which volume is the pH equal to 3.745, nearly?
:::

::: figure fig:abt-check-row {fig=a1-05-check-one-row width=1}
For the check. One point is missing from the curve, and only one of the five marks is in the right place.
:::
