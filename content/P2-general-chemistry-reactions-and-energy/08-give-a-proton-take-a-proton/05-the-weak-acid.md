---
title: The weak acid
---

Think of a cup of vinegar that somebody pours into nine cups of water. Hydrochloric acid would go up by one step of the scale, as @sec:pro-factor says. Vinegar starts at pH 2.42. Where does it end?

It ends at 2.92, only half a step up. The water took nine tenths of the acid out of each cup, and still the oxonium did not fall to a tenth. New ions must have come from somewhere. This section computes how many. Two numbers go in, 0.83 for the concentration and 4.76 for the $\mathrm{p}K_\mathrm{a}$, and the pH has to come out.

## Four unknowns, four facts {#sec:pro-four-facts}

What is in the glass? @fig:pro-weak-acid-bars shows it for a more dilute vinegar, with \qty{0.10}{mol/L}.

::: figure fig:pro-weak-acid-bars {fig=p2-08-weak-acid-bars width=0.9}
Ethanoic acid with 0.10 mol/L, on a scale of powers of ten. For each ion that carries a proton away, 75 molecules are still whole. There are some hydroxide ions too, from the water, ten thousand million times fewer than whole molecules. Computed in @ex:pro-ethanoic.
:::

Leave the water aside, because there is always plenty of it. Then four concentrations are unknown, and four facts tie them together. Two of them are equilibria, and two are bookkeeping.

::: derivation der:pro-cubic (The equation of a weak acid)
Write $c$ for all the acid that was put in and $h$ for $[\ce{H3O+}]$, both as pure numbers of mol/L. The solution is dilute, so the constants hold for the concentrations as they are.

1. *No acid is lost.* A molecule is whole or split: $[\ce{HA}] + [\ce{A-}] = c$.
2. *The solution has no charge.* For each plus there is a minus: $h = [\ce{A-}] + [\ce{OH-}]$.
3. *The acid is at equilibrium:* $K_\mathrm{a} = h\,[\ce{A-}]/[\ce{HA}]$.
4. *The water is at equilibrium:* $K_\mathrm{w} = h\,[\ce{OH-}]$.

Put fact 1 into fact 3. This gives $K_\mathrm{a}\,(c - [\ce{A-}]) = h\,[\ce{A-}]$, and so
$$ [\ce{A-}] = \frac{K_\mathrm{a}\,c}{h + K_\mathrm{a}}. $$ {#eq:pro-split}
Fact 4 gives $[\ce{OH-}] = K_\mathrm{w}/h$. Now fact 2 has only one unknown left:
$$ h = \frac{K_\mathrm{a}\,c}{h + K_\mathrm{a}} + \frac{K_\mathrm{w}}{h}. $$ {#eq:pro-balance}
Multiply by $h\,(h + K_\mathrm{a})$ and bring all to one side:
$$ h^3 + K_\mathrm{a} h^2 - (K_\mathrm{w} + K_\mathrm{a} c)\,h - K_\mathrm{a} K_\mathrm{w} = 0. $$ {#eq:pro-cubic}
:::

## Only one answer {#sec:pro-one-root}

A cubic equation can have three solutions. Which of them would the pH meter show?

Do not look at the cubic. Look at @eq:pro-balance, where it came from. The left side is the plus charge in the solution. The right side is the minus charge. Now let $h$ grow from almost nothing. The left side grows with it. On the right $h$ stands below the line in both fractions, so the right side falls. Something that rises and something that falls can be equal once, and not again. And they do meet: at a tiny $h$ the minus side is larger, and at a huge $h$ the plus side is.

So there is one positive answer, for every weak acid and every concentration. The other solutions of the cubic are negative, and no concentration is. @fig:pro-cubic-root draws the two sides.

::: figure fig:pro-cubic-root {fig=p2-08-cubic-root width=1 interactive=cubic-root}
The two sides of the balance, against the pH. The plus charge falls, the minus charge rises, and they cross once. (a) Vinegar. (b) An acid that is so dilute that most of it is split. The flat step in each blue curve is the acid when all of it is split. At the right end of (b) the hydroxide of the water takes over.
:::

::: lean der:pro-cubic
**A computer checked this.** Take any $K_\mathrm{a}$ and $K_\mathrm{w}$ above zero, and any concentration $c$ of the acid. Lean checked that the cubic equation has exactly one positive solution, and that a positive $h$ solves it exactly when it fits all four facts. It also checked the two bounds of @der:pro-short-formula, further down. The four facts themselves went in as they are. That the constants hold for plain concentrations is right only in a dilute solution.
:::

The picture is also a way to compute. Guess a pH and compare the two sides. Too much minus? Then the pH is lower than your guess. Too much plus? Then it is higher. For vinegar, start with the whole range from 0 to 7 and halve it each time:

| Try pH | plus, mol/L | minus, mol/L | so the pH is |
| --- | --- | --- | --- |
| 3.50 | 0.00032 | 0.043 | lower |
| 1.75 | 0.018 | 0.00081 | higher |
| 2.63 | 0.0023 | 0.0061 | lower |
| 2.19 | 0.0065 | 0.0022 | higher |
| 2.41 | 0.0039 | 0.0037 | higher |

Five guesses, and you know the pH to a tenth. Each further guess halves the doubt again. This way of solving does not mind if there are three acids in the glass, or an acid and a base. The balance of the charges still has two sides and one crossing.

## By hand {#sec:pro-by-hand}

With paper and a calculator you can avoid the cubic. In vinegar the hydroxide is less than a billionth of the plus charge. Drop it, and @eq:pro-balance becomes $h\,(h + K_\mathrm{a}) = K_\mathrm{a} c$. This is a quadratic equation.

::: example ex:pro-ethanoic (The pH of vinegar)
Take $c = 0.83$ and $K_\mathrm{a} = 1.74\times10^{-5}$. The positive solution of $h^2 + K_\mathrm{a} h - K_\mathrm{a} c = 0$ is
$$ h = \frac{-K_\mathrm{a} + \sqrt{K_\mathrm{a}^2 + 4K_\mathrm{a}c}}{2} = \frac{-\qty{1.74e-5}{} + \sqrt{\qty{5.78e-5}{}}}{2} = \qty{3.79e-3}{}. $$
The pH is 2.42, and this is what the strip says. The part that is split is $3.79\times10^{-3}/0.83 = 0.0046$, or 0.46 percent. Was it right to drop the hydroxide? It is $K_\mathrm{w}/h = 2.6\times10^{-12}$, a billion times less than $h$. Yes.

The same steps for other concentrations give this table, and @fig:pro-split-in-a-thousand draws its last column.

| $c$ in mol/L | $h$ in mol/L | pH | split |
| --- | --- | --- | --- |
| 0.83 | 0.00379 | 2.42 | 0.46 % |
| 0.10 | 0.00131 | 2.88 | 1.3 % |
| 0.0010 | 0.000123 | 3.91 | 12 % |
:::

::: figure fig:pro-split-in-a-thousand {fig=p2-08-split-in-a-thousand width=1}
A thousand molecules of ethanoic acid at each of three concentrations. The coloured ones are split. Which molecules they are is left to chance, with a fixed seed, and it changes all the time in a real solution.
:::

## The short formula, and when it lies {#sec:pro-short}

Most people who do this for a living write something shorter. If only one molecule in a hundred is split, then the whole ones are still about $c$. Put $c$ in place of $[\ce{HA}]$, and the quadratic is gone:
$$ h \approx \sqrt{K_\mathrm{a}\,c}, \qquad \mathrm{pH} \approx \tfrac{1}{2}\,(\mathrm{p}K_\mathrm{a} - \log_{10} c). $$ {#eq:pro-short}
For vinegar you can do this in your head: $\tfrac{1}{2}(4.76 + 0.08) = 2.42$. But "about" is not a promise. How wrong can it be?

::: derivation der:pro-short-formula (The error of the short formula)
Leave the hydroxide out, and let $s = \sqrt{K_\mathrm{a} c}$ be the short answer. The exact one is $h = \sqrt{s^2 + K_\mathrm{a}^2/4} - K_\mathrm{a}/2$. The quadratic says $s^2 = h\,(h + K_\mathrm{a})$, so
$$ \frac{s^2}{h} = h + K_\mathrm{a} = \sqrt{s^2 + \frac{K_\mathrm{a}^2}{4}} + \frac{K_\mathrm{a}}{2}. $$
Divide by $s$ and use the short name $\varepsilon = K_\mathrm{a}/(2s) = \tfrac{1}{2}\sqrt{K_\mathrm{a}/c}$:
$$ \frac{s}{h} = \sqrt{1 + \varepsilon^2} + \varepsilon. $$
The root is at least 1. It is at most $1 + \varepsilon^2/2$, because the square of this is $1 + \varepsilon^2 + \varepsilon^4/4$, a little more than $1 + \varepsilon^2$. So the relative error of the short formula lies between two bounds:
$$ \varepsilon \;\le\; \frac{s - h}{h} \;\le\; \varepsilon + \frac{\varepsilon^2}{2}, \qquad \varepsilon = \frac{1}{2}\sqrt{\frac{K_\mathrm{a}}{c}}. $$ {#eq:pro-short-bound}
:::

The short answer for $h$ is always too high. What counts is the size of $c$ against $K_\mathrm{a}$. With $c = 100\,K_\mathrm{a}$ the bound is $\varepsilon = 0.05$, and the error is about 5 percent. @fig:pro-short-formula-error shows the whole curve.

::: figure fig:pro-short-formula-error {fig=p2-08-short-formula-error width=0.85}
How much too high the short formula is, for ethanoic acid. Computed from @eq:pro-cubic.
:::

::: example ex:pro-short-fails (Where the short formula fails)
For ethanoic acid with \qty{0.0010}{mol/L} the short formula gives $h = \sqrt{1.74\times10^{-5} \times 0.0010} = 1.32\times10^{-4}$ and pH 3.88. The quadratic gives $1.23\times10^{-4}$ and pH 3.91. Here $c$ is only 58 times $K_\mathrm{a}$. The bound says
$$ \varepsilon = \frac{1}{2}\sqrt{\frac{\qty{1.74e-5}{}}{\qty{0.0010}{}}} = \qty{0.066}{}, $$
and the error is 7 percent.
:::

Is a miss of 0.03 in the pH a failure? For a strip of pH paper it is nothing. For a good pH meter it is plain to see. And if you want the number of ions or the part that is split, 7 percent is 7 percent. A formula is good or bad only for a purpose, so say the purpose first.

There is a second way to fail, and the bound does not cover it. Go down to $10^{-7}$ mol/L, and a good part of the oxonium comes from the water. Then even the quadratic is wrong, and you need @eq:pro-cubic.

And there is a limit that the cubic itself has. It takes the constants as they are, and that is right when there are few ions. Dissolve \qty{0.025}{mol} of $\ce{KH2PO4}$ and as much $\ce{Na2HPO4}$ in a litre. The acid $\ce{H2PO4-}$ and its base are equally many, so fact 3 says $h = K_\mathrm{a}$ and the pH is its $\mathrm{p}K_\mathrm{a}$, 7.21. The National Bureau of Standards of the United States found 6.86 [@bates1945, Table 8]. No arithmetic is wrong. In this glass every ion lives in a crowd of ions of the other sign, and that shifts the equilibrium. In vinegar the ions are few, and the pH stays right to a hundredth. Expect less of the second decimal when a solution is full of salt.

## More water, more split {#sec:pro-more-water}

Back to the ten cups. Look at the last column of the table in @ex:pro-ethanoic. The more water you add, the larger is the part that splits. @fig:pro-split-against-dilution follows it down to one millionth of a mole in a litre.

::: figure fig:pro-split-against-dilution {fig=p2-08-split-against-dilution width=0.85}
The part of ethanoic acid that is split, computed from @eq:pro-cubic. The concentration falls to the right.
:::

Why? A molecule needs only the water around it to split. To become whole again, an ethanoate ion must *meet* an oxonium ion. Add nine cups of water to one, and each ion meets a partner ten times less often. The splitting goes on as before. So the split part grows, until as many ions meet as molecules split. The reaction quotient of Chapter 5 says the same in one line: right after the dilution $Q_\mathrm{r}$ is a tenth of $K_\mathrm{a}$, and the reaction runs forward.

This is where the half step comes from. The acid is diluted ten times, but a larger part of it is split, about $\sqrt{10}$ times larger. The oxonium falls only by the factor $\sqrt{10} = 3.2$, and $\log_{10}\sqrt{10}$ is one half. @eq:pro-short has the same half in front of $\log_{10} c$.

@fig:pro-ph-against-log-c holds a small surprise. Near $10^{-6}$ mol/L the weak acid runs along the line of a strong one. There $c$ is much smaller than $K_\mathrm{a}$, and 95 of 100 molecules are split. Has it become a strong acid? No. $K_\mathrm{a}$ has not moved. But the words "all of it is split" fit it now, and they fit it because of the water. A strong acid is one that is all split even in a concentrated solution.

::: figure fig:pro-ph-against-log-c {fig=p2-08-ph-against-log-c width=0.85}
Ethanoic acid from undiluted vinegar to clean water. The curve follows three lines, one after the other. The short formula climbs half a step for each factor of ten. The strong acid climbs a whole step. Pure water does not climb at all.
:::

## The same for a base {#sec:pro-weak-base}

A weak base needs no new work. Turn the mirror: the unknown is the hydroxide, and $K_\mathrm{b}$ stands where $K_\mathrm{a}$ stood.

::: example ex:pro-ammonia (Ammonia in water)
What is the pH of ammonia with \qty{0.10}{mol/L}? From @sec:pro-bases we have $\mathrm{p}K_\mathrm{b} = 14.00 - 9.25 = 4.75$ and $K_\mathrm{b} = 1.78\times10^{-5}$. With $x = [\ce{OH-}]$ the balance is $x^2 + K_\mathrm{b}x - K_\mathrm{b}c = 0$, and
$$ x = \frac{-\qty{1.78e-5}{} + \sqrt{(\qty{1.78e-5}{})^2 + 4 \times \qty{1.78e-5}{} \times \qty{0.10}{}}}{2} = \qty{1.33e-3}{}. $$
The pOH is 2.88 and the pH is $14.00 - 2.88 = 11.12$. Did you see 2.88 before? It is the pH of ethanoic acid with the same concentration (@fig:pro-ammonia-mirror). The two constants are nearly the same number. This is an accident, and a handy one in the next chapter.
:::

::: figure fig:pro-ammonia-mirror {fig=p2-08-ammonia-mirror width=1}
Ethanoic acid and ammonia, both with 0.10 mol/L. They stand at the same distance from 7, one on each side.
:::

::: simulation sim:pro-ph-solver (Any mixture of acids and bases) {sim=ph-solver}
You tell the program what you put into the water, and it finds the pH from the balances of this section, with nothing left out. You give a family as its name, its concentration, the charge of the form that has all its protons, and its $\mathrm{p}K_\mathrm{a}$. For vinegar that is `-acid ethanoic:0.83:0:4.76`.

- Go down to $10^{-7}$ mol/L with `-acid ethanoic:1e-7:0:4.76`. What does the short formula say, and what does the program say? Where does the rest of the oxonium come from?
- Let the program mix as much ammonia as ethanoic acid, with `-acid ethanoic:0.10:0:4.76 -acid ammonia:0.10:1:9.25`. Guess the pH before you look. How much of the acid is still whole?
- Take the phosphate glass from above, with `-acid phosphate:0.050:0:2.15,7.198,12.34 -strong 0.075`. The last number is the charge of the potassium and sodium ions. Then add `-activity`, which counts the crowd of ions. Which of the two answers is nearer to the measured 6.86?
:::

::: check chk:the-weak-acid
1. The pH of a weak acid with 0.10 mol/L is 3.0. How large is the part that is split, and how large is $K_\mathrm{a}$, about?
2. You dilute vinegar 100 times. By how much does the pH go up, about? And hydrochloric acid?
3. A friend solves the cubic and finds three numbers, $1.31\times10^{-3}$, $-1.0\times10^{-13}$ and $-1.33\times10^{-3}$. Which is the answer, and how do you know?
4. For which of these is the short formula good to 5 percent: hydrogen fluoride ($\mathrm{p}K_\mathrm{a}$ 3.16) or the ammonium ion ($\mathrm{p}K_\mathrm{a}$ 9.25), each with 0.010 mol/L?
:::

All of this came out of one number for each acid, 4.76 or 9.25. The number itself came out of a table. But look at the molecule of ethanoic acid. It has four hydrogen atoms, and in water three of them stay for ever. Why does this one leave?
