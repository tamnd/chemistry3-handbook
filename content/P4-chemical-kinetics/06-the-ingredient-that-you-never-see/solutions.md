---
title: Solutions
---

## Check yourself

::: answer chk:small-and-busy
1. Two come in each minute, and each stays for 5 minutes, so 10 are in the shop.
2. The flow through them. The one that stays for a millisecond has a flow that is a thousand times as large.
3. They are equal, 7.7 percent. Only the ratio of the constants counts, and it is 10 in both.
4. The amount of B says nothing about the flow. *All* of the reaction can go through B if a B does not stay for long. To find out, you must measure what goes through.
:::

::: answer chk:the-steady-state
1. The beginning lasts $5/k_2 = 10$ s. After it the short formula gives too little B, by $1/r = 0.04$, so by 4 percent.
2. The left one, where nothing flows. In the balance of B the two flows are equal and not zero, so C forms at the rate $k_2[\mathrm{B}]$.
3. $\frac{\mathrm{d}[\mathrm{B}]}{\mathrm{d}t} = k_1[\mathrm{A}] - k_{-1}[\mathrm{B}][\mathrm{D}] - k_2[\mathrm{B}]$. The step back needs a D, so D is in the second term.
4. In the first, soon after the start, because B is small and follows A. In the second B is as large as a quarter of the start, so never. In the third B is small, but its beginning lasts as long as the picture: the state is not steady yet.
:::

::: answer chk:the-fast-first-balance
1. By the factor $1 + k_2/k_{-1} = 1.01$, so by one percent.
2. It cannot be. No B can form faster than with $k_1$, so the whole constant is below 3 per second. The way back is not fast enough for the short way here.
3. $E_\mathrm{a} = 60 - 75 + 10 = -5$ kJ/mol. The reaction gets a little slower when it gets warmer.
4. Only for the first one. There the way back is 100 times as fast as the way on. In the second they are equal, and in the third the way on is the faster one.
:::

::: answer chk:which-step-controls
1. $X_1 = 2/8 = 0.25$ and $X_2 = 6/8 = 0.75$. The forward constants are equal, and still one step has three times the control of the other.
2. A step has one pass for both directions. If you changed only $k_1$, you would also change the equilibrium constant, and that means the energies of A and B. That is another question.
3. No. Without it the $\ce{NO}$ would pile up, or it would find another partner. The control zero says that nothing gets faster when this step gets faster. It does not say that the step is not needed.
4. In the first the first pass, by 15. In the second the second pass, by 25. In the third the passes have the same height, and each has a half.
:::

::: answer chk:how-to-look-for-it
1. There is a hidden substance, and the catcher takes all of it. The rate is now that of the step that makes it. In the plain reaction about half of it went back.
2. Not by itself. If B were on the way and gone within a microsecond, the product from this flash would be there within a microsecond too. Either the band is a dead end, or a second hidden substance comes after it and lasts a millisecond.
3. The rate counts only what is lost. An opening that closes again changes neither the pressure nor the amount, so no rate shows it. The mark does.
4. The first story, a way back that sets something free: add this product. The second, a hidden substance that has a colour: a flash and light. The third, a molecule that swaps a part without any loss: heavy atoms.
:::

## Problems

::: answer exr:nev-ratio-twenty
4.3 percent, after 5.3 minutes. After an hour the short formula gives 5 percent too little.
:::

::: solution exr:nev-ratio-twenty
$r = 20$. By @eq:nev-most-of-b the most is $20^{-20/19} = 0.0427$. The time is $\ln 20/(k_2 - k_1) = 2.996/0.57 = 5.3$ min. The beginning lasts about $5/0.60 = 8$ min, so an hour is late enough, and the error is $-1/r = -5$ percent.
:::

::: answer exr:nev-guests-and-water
*(a)* 24 minutes. *(b)* 16 days. *(c)* It is a mean, and there are some that stay for much longer.
:::

::: solution exr:nev-guests-and-water
*(a)* The flow is 30 guests per hour and the stock is 12, so the stay is $12/30 = 0.40$ h, or 24 minutes.

*(b)* $40/2.5 = 16$ days.

*(c)* If each molecule has the same chance to leave on each day, the part that is left after $t$ days is $\mathrm{e}^{-t/16}$. After 16 days 37 percent of them are still there. After 48 days it is 5 percent. The mean has no last one in it.
:::

::: answer exr:nev-short-way-or-not
P: 0.00495 and 0.0050 per second, both are good. Q: 0.182 and 2.0, only the steady state is good. R: 1.5 and 6.0, neither is good; the exact constant is 1.27.
:::

::: solution exr:nev-short-way-or-not
P: $1.0/202 = 0.00495$ and $1.0/200 = 0.0050$. Here $q = 0.5/202 = 0.0025$. Q: $6/33 = 0.182$ and $6/3 = 2.0$, with $q = 0.2/33 = 0.006$. The short way gives more than $k_1$, so it must be wrong. R: $6/4 = 1.5$ and $6/1 = 6$, with $q = 2/4 = 0.5$. This is not small, so do not trust the steady state. The program gives 1.27.

*The molecules.* In P one of 100 goes on, and 99 turn back. In Q 91 go on and 9 turn back. In R 75 go on and 25 turn back.

*The curves.* In P and Q you see no B: it would be 0.25 and 0.6 percent of A. In R there is a good deal of B, about half as much as A or more, and a chemist would weigh it.
:::

::: answer exr:nev-lower-the-pass
Step 2, with 0.99. You would measure 81.9 kJ/mol. With the catalyst the reaction is 98 times as fast, and not 425 times.
:::

::: solution exr:nev-lower-the-pass
From the valley it is 15 back and 27 on. So $k_{-1}/k_2 = \mathrm{e}^{12/2.479} = 127$, and $X_2 = 127/128 = 0.992$. The height is $0.008 \times 70 + 0.992 \times 82 = 81.9$ kJ/mol.

With the catalyst the second pass is at 67, below the first one. Now it is 12 on and 15 back, so $k_{-1}/k_2 = \mathrm{e}^{-3/2.479} = 0.30$. Of 13 molecules of B, 10 go on and 3 turn back. The control of step 2 has fallen to 0.23, and step 1 has the rest.

The whole constant is $k_1/(1 + k_{-1}/k_2)$. It rises by $127.6/1.298 = 98$ times. The first pass takes over before the gain of 425 is reached. To lower one pass helps only until another one is the highest.
:::

::: answer exr:nev-nitrogen-and-oxygen
$r = \dfrac{k_1k_2[\ce{NO}]^2[\ce{O2}]}{k_{-1} + k_2[\ce{O2}]}$. Order three for $k_2[\ce{O2}] \ll k_{-1}$. At the other end the order is two in $\ce{NO}$ and zero in oxygen.
:::

::: solution exr:nev-nitrogen-and-oxygen
Let $k_1[\ce{NO}]^2$ be the rate at which pairs form. The balance of the pair is $k_1[\ce{NO}]^2 = k_{-1}[\ce{N2O2}] + k_2[\ce{N2O2}][\ce{O2}]$. So $[\ce{N2O2}] = k_1[\ce{NO}]^2/(k_{-1} + k_2[\ce{O2}])$, and $r = k_2[\ce{N2O2}][\ce{O2}]$ gives the law.

With little oxygen the pair nearly always parts, and $r = (k_1k_2/k_{-1})[\ce{NO}]^2[\ce{O2}]$. This is the law of P2 with $K = k_1/k_{-1}$. With a lot of oxygen each pair is used up, and $r = k_1[\ce{NO}]^2$.

If order three holds at all pressures that were studied, then the other end was never reached. A pair, if there is one, parts much faster than an oxygen finds it: $k_{-1} \gg k_2[\ce{O2}]$ also at the highest pressure. The observation gives a limit for $k_2/k_{-1}$. It does not show that the pair exists, because one meeting of three molecules would give the same law.
:::

::: answer exr:nev-sum-below
$r = \dfrac{k_1k_2[\mathrm{A}][\mathrm{D}]}{k_{-1}[\mathrm{P}] + k_2[\mathrm{D}]}$. The order in D is one with little D and zero with a lot. More P slows the reaction with little D, and does nothing with a lot.
:::

::: solution exr:nev-sum-below
Balance of B: $k_1[\mathrm{A}] = k_{-1}[\mathrm{B}][\mathrm{P}] + k_2[\mathrm{B}][\mathrm{D}]$. Solve for [B] and put it into $r = k_2[\mathrm{B}][\mathrm{D}]$.

With little D, $k_2[\mathrm{D}]$ does not count below the line, and $r = Kk_2[\mathrm{A}][\mathrm{D}]/[\mathrm{P}]$. With a lot of D it cancels, and $r = k_1[\mathrm{A}]$.

To the friend: "You measured where D always wins the race for B. There the rate is that of the opening, and the opening knows no D. D is in the equation of the reaction, so it takes part somewhere. Go to little D, or add P, and you will see it."
:::

::: answer exr:nev-gas-with-no
0.0076 per second, with a half-life of 91 s. This is about 230 times as fast as without $\ce{NO}$. The equation is $\ce{N2O5 + NO -> 3NO2}$.
:::

::: solution exr:nev-gas-with-no
17 percent of the $\ce{NO3}$ are caught, and nearly all the rest closes again. So the loss is $0.17 \times 0.044 = 0.0076$ per second, and the half-life is $0.693/0.0076 = 91$ s. The decay without $\ce{NO}$ has $3.38 \times 10^{-5}$ per second. The quotient is 226. One $\ce{NO}$ for a hundred $\ce{NO2}$ is enough to change the reaction completely.

With a lot of $\ce{NO}$, add $\ce{N2O5 -> NO2 + NO3}$ and $\ce{NO + NO3 -> 2NO2}$. The $\ce{NO3}$ drops out, and $\ce{N2O5 + NO -> 3NO2}$ is left. No oxygen forms any more. That is a second sign of the catcher.
:::

::: answer exr:nev-how-long-to-wait
10 µs, 1.5 s, and more than an hour and a half. The errors are $4 \times 10^{-10}$, $6 \times 10^{-5}$ and about 0.2. In the third reaction B is not hidden.
:::

::: solution exr:nev-how-long-to-wait
The beginning is about five times the stay: 10 µs, 1.5 s, 100 min. The source falls with $k_1 = 0.693/3600 = \qty{1.9e-4}{1/s}$, and $q$ is $k_1$ times the stay: $3.9 \times 10^{-10}$, $5.8 \times 10^{-5}$ and 0.23.

In the third reaction most of A is gone before the state could be steady. At the top there is much B, and anybody can weigh it. Use the exact chain of F1 there.
:::

::: answer exr:nev-table-without-b
$k_1$ = 0.10 per minute. B is 0, 7.6, 6.6, 4.1, 2.5, 1.5 and 0.5. The quotient B/A settles at 0.11. The short formula gives $k_2$ = 0.9 per minute, and the exact late quotient gives 1.0.
:::

::: solution exr:nev-table-without-b
$\ln(100/36.8)/10 = 0.100$ per minute, and the other times agree. What is missing in the sum of A and C is B: $100 - 81.9 - 10.5 = 7.6$, and so on.

B/A is 0.093, 0.109, 0.111, 0.112, 0.111 and 0.10. After five minutes it stands still, although A and B both fall. That is the steady state, seen in a table.

Short formula: $k_2 = 0.10/0.111 = 0.90$. Exact: $k_2 - k_1 = 0.90$, so $k_2 = 1.0$ per minute. The short one is wrong by $1/r$, as foretold.

Each B is a difference of three readings, with an uncertainty of about $0.1 \times \sqrt{2} = 0.14$, because the 100 is given. For the 7.6 this is 2 percent, and for the 0.5 at the end it is nearly 30. Trust the values from 2 to 15 minutes.
:::

::: answer exr:nev-which-is-dead
Look at something that a flow must change, for example the amount of C, or the heat. There are other good answers.
:::

::: solution exr:nev-which-is-dead
*Follow the product, or A.* In the running flask C grows and A falls, and B keeps its colour. In the other flask nothing changes.

*Follow the heat.* A running reaction nearly always gives off or takes in heat. At equilibrium there is none.

*Add a trace of marked A.* In the running flask the mark turns up in C and stays there, and more of it comes with each minute. At equilibrium the mark spreads too, but no amount changes. So the mark by itself does not tell the two apart, and you need the amounts.

The colour by itself is useless here. A stock that stands still looks the same with a flow and without one.
:::

::: answer exr:nev-equal-constants
0.500, too high by 2.6 percent; the warning says 2.5. Each step gives 4.8 percent, and both together give 10.
:::

::: solution exr:nev-equal-constants
$10/20 = 0.500$, and $0.500/0.4875 = 1.026$. The warning is $q = 1/20 = 0.05$, times $10/20$, so 0.025.

Step 1 faster: $1.1 \times 10/(11 + 10) = 0.5238$, which is 4.8 percent more. Step 2 faster: $1 \times 11/(10 + 11) = 0.5238$, the same. Each has the control 0.5, and 0.5 times 10 percent is 5. The small rest is there because 10 percent is not a small change. Both faster: $1.1 \times 11/22 = 0.55$, exactly 10 percent more. When all steps get faster by a factor, the whole does too.
:::

::: hint exr:nev-sum-is-one
Change the clock. If you measure the time in minutes and not in seconds, every rate constant gets 60 times as large. What does the rate do? Then write the small change of $\ln r$ as a sum over the steps.
:::

::: answer exr:nev-sum-is-one
A common factor in all constants is a change of the clock, so the rate gets the same factor. For the colleague, some other step must have a control of −0.2, or several together.
:::

::: solution exr:nev-sum-is-one
Multiply all constants, forward and back, by $1 + \varepsilon$. All equilibrium constants stay. In the balances of the hidden substances each term gets the same factor, so it cancels, and all hidden concentrations stay as they are. Then the rate gets the factor $1 + \varepsilon$, and $\ln r$ changes by $\varepsilon$.

On the other hand the change is the sum of the changes from each step: $\varepsilon = \sum_i X_i\,\varepsilon$. So $\sum_i X_i = 1$.

$0.7 + 0.5 = 1.2$. The others must add up to −0.2. So at least one step makes the whole *slower* when it gets faster. This happens when a step leads a hidden substance away for good, to a side product. The two numbers need not be wrong, but they say that the list has a branch.
:::

::: hint exr:nev-two-hidden
Begin at the end: $k_2[\mathrm{B}] = (k_{-2} + k_3)[\mathrm{D}]$. Put [D] into the balance of B. For the controls, remember that a step changes in both directions.
:::

::: answer exr:nev-two-hidden
$k = \dfrac{k_1k_2k_3}{k_{-1}k_{-2} + k_{-1}k_3 + k_2k_3}$. The controls are $k_2k_3$, $k_{-1}k_3$ and $k_{-1}k_{-2}$, each divided by the sum below the line.
:::

::: solution exr:nev-two-hidden
Balance of D: $k_2[\mathrm{B}] = (k_{-2} + k_3)[\mathrm{D}]$. Balance of B: $k_1[\mathrm{A}] + k_{-2}[\mathrm{D}] = (k_{-1} + k_2)[\mathrm{B}]$. Put $[\mathrm{B}] = (k_{-2} + k_3)[\mathrm{D}]/k_2$ into the second one:
$$ k_1k_2[\mathrm{A}] = \left[(k_{-1} + k_2)(k_{-2} + k_3) - k_2k_{-2}\right][\mathrm{D}]. $$
The bracket is $N = k_{-1}k_{-2} + k_{-1}k_3 + k_2k_3$. With $r = k_3[\mathrm{D}]$ this gives the constant of the answer.

If nobody turns back, $k_{-1} = k_{-2} = 0$, and $k = k_1k_2k_3/k_2k_3 = k_1$.

*Step 1* changes $k_1$ and $k_{-1}$. The line above has $k_1$ once, and two terms of $N$ have $k_{-1}$. So $X_1 = 1 - (k_{-1}k_{-2} + k_{-1}k_3)/N = k_2k_3/N$. *Step 2* changes $k_2$ and $k_{-2}$: $X_2 = 1 - (k_{-1}k_{-2} + k_2k_3)/N = k_{-1}k_3/N$. *Step 3* changes $k_3$: $X_3 = 1 - (k_{-1}k_3 + k_2k_3)/N = k_{-1}k_{-2}/N$. The three upper lines are the three terms of $N$, so the sum is 1.

When both ways back are fast, the term $k_{-1}k_{-2}$ is the largest, and step 3 has the control. The control always sits after the last balance.
:::

::: hint exr:nev-search-failed
All that becomes C goes through B, if the group is right. How large is the flow at the start? Then @eq:nev-stock turns the limit for the stock into a limit for the stay.
:::

::: answer exr:nev-search-failed
"If all of A goes through B, then a B stays for less than 0.09 s." There are many good plans for the two searches.
:::

::: solution exr:nev-search-failed
The constant is $0.693/600 = \qty{1.16e-3}{1/s}$, and the flow at the start is $1.16 \times 10^{-3} \times 0.010 = \qty{1.16e-5}{mol/(L s)}$. The stock is below $\qty{1.0e-6}{mol/L}$. So the stay is below $1.0 \times 10^{-6}/1.16 \times 10^{-5} = 0.087$ s. A B that stays for a millisecond, or for a microsecond, fits as well.

*A catcher.* If B is real, the product changes or the rate rises and then stops rising. If not, nothing happens, or the rate rises without end because the catcher attacks A.

*B from another source, or a flash.* If B is real, it turns into C, and within less than 0.09 s. If B from another source does not turn into C, or takes longer, then B is not on the way.
:::

::: hint exr:nev-order-with-pressure
The balance of $\ce{A^*}$ has M in two places. Turn the law upside down: $1/k$ against $1/\mathrm{M}$.
:::

::: answer exr:nev-order-with-pressure
$k = k_1k_2\mathrm{M}/(k_{-1}\mathrm{M} + k_2)$. The plot of $1/k$ against $1/\mathrm{M}$ is straight, with 20 s at the axis and the slope 0.040 s mol/L. So $k_1$ = 25 L/(mol s) and $k_1k_2/k_{-1}$ = 0.050 per second. At low pressure the hit controls, and at high pressure the last step.
:::

::: solution exr:nev-order-with-pressure
Balance: $k_1[\mathrm{A}]\mathrm{M} = k_{-1}[\ce{A^*}]\mathrm{M} + k_2[\ce{A^*}]$. With $r = k_2[\ce{A^*}]$ the law follows. Upside down it is
$$ \frac{1}{k} = \frac{k_{-1}}{k_1k_2} + \frac{1}{k_1}\,\frac{1}{\mathrm{M}}. $$
From the table, $1/\mathrm{M}$ = 5000, 2000, 1000, 500, 200, 50 and 10 L/mol, and $1/k$ = 220, 100, 60, 40, 28, 22 and 20.4 s. The slope is $(220 - 20.4)/4990 = 0.040$, so $k_1 = 25$ L/(mol s). The line meets the axis at 20 s, so $k_1k_2/k_{-1} = 0.050$ per second.

You get $k_1$ and the quotient $k_2/k_{-1} = 0.0020$ mol/L. You do not get $k_2$ or $k_{-1}$ by itself. For that you would have to see $\ce{A^*}$, or know $k_{-1}$ from somewhere else.

The control of the hit is $k_2/(k_{-1}\mathrm{M} + k_2)$. It is 0.91 at 0.20 mmol/L and 0.02 at 100 mmol/L. At 2.0 mmol/L the two steps share it, and there $k$ is half of its last value. Chapter 9 goes on from here.
:::

::: hint exr:nev-what-next
The catcher tells you about the share of B that turns back. The product P does not slow the reaction, so what does the way back not need, or what else could P do? Whose is the band: a B on the way, or a dead end?
:::

::: answer exr:nev-what-next
One good pair: $\ce{A <=> B}$, $\mathrm{B} \longrightarrow \mathrm{C} + \mathrm{P}$ with the band from B, and the same mechanism with the band from a dead end E. The time at which the product grows after the flash tells them apart. Other pairs are right too.
:::

::: solution exr:nev-what-next
From the catcher: in the plain reaction half of the B turn back, $k_{-1} = k_2$, and the caught reaction shows $k_1$. From P: the way back needs no P, so P is made in the second step or later.

*Mechanism 1.* $\ce{A <=> B}$, $\mathrm{B} \longrightarrow \mathrm{C} + \mathrm{P}$, and the band belongs to B.

*Mechanism 2.* The same steps, and beside them $\mathrm{B} \rightleftharpoons \mathrm{E}$. The band belongs to E, which can only go back.

*The measurement.* Follow the band and the product C after one flash, in the same record. In mechanism 1 the product must grow with the same time constant with which the band falls. In mechanism 2 the band can last long after most of the product has formed, or it can grow in while C grows. A second record with the catcher would help: in mechanism 1 the band must get shorter.

Other pairs are possible, for example a direct step beside the way through B. What counts is that you foretold two different results *before* you measured.
:::
